#!/usr/bin/env python3
"""Install this reviewed role set and its user-authored orchestration rules.

Does not restart Levin, modify its application package, or rewrite config.json.
Uses atomic file replacement and one SQLite transaction; backs up affected rows
and existing role files before mutation.
Existing agents retain their exact model/modelConfigId fields, including absence.
"""
import datetime
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import sys
import tempfile
import unicodedata
import uuid
from contextlib import closing
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile
from io import BytesIO


ROOT = Path(__file__).resolve().parents[1]
def default_app_data():
    override = os.environ.get('LEVIN_HARNESS_USER_DATA_DIR')
    if override:
        return Path(override)
    home = Path.home()
    if sys.platform == 'darwin':
        base = home / 'Library/Application Support'
    elif sys.platform == 'win32':
        base = Path(os.environ.get('APPDATA') or home / 'AppData/Roaming')
    else:
        base = Path(os.environ.get('XDG_CONFIG_HOME') or home / '.config')
        native = base / 'levin-harness'
        legacy = base / 'Levin Harness'
        return legacy if not native.exists() and legacy.is_dir() else native
    return base / 'Levin Harness'


APP_DATA = default_app_data()
REPO_ARCHIVE = 'https://codeload.github.com/YaoYinYing/subagent-roles/zip/refs/heads/main'
MODEL_FIELDS = ('model', 'modelConfigId')
ROLE_DIRECTORIES = {'cn': 'role_cn', 'en': 'role'}
RULE_GUIDES = {'cn': 'main-agent-orchestration_cn.md', 'en': 'main-agent-orchestration.md'}
RULE_PREFIXES = {'cn': 'Levin 多角色调度', 'en': 'Levin agent orchestration'}
SCOPE_NOTICES = {
    'cn': '适用范围：以下仅约束作为主 agent 的调度行为。若你是被委派的 '
          'subagent，执行自己的角色与当前任务，不据此派生其他 agent。\n\n',
    'en': 'Scope: Main agent only. Subagents follow their own role and assignment without delegating.\n\n',
}
RULE_BUDGET = 12000


def digest(data):
    return hashlib.sha256(data).hexdigest()


def frontmatter_parts(data):
    lines = data.decode('utf-8').splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        raise ValueError('Cannot preserve model settings without YAML frontmatter')
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
    if end is None:
        raise ValueError('Unclosed YAML frontmatter')
    return lines[:1], lines[1:end], lines[end:]


def model_field_spans(header):
    """Retain raw scalar blocks rather than reserializing configured values."""
    keys = [(i, match.group(1)) for i, line in enumerate(header)
            if (match := re.match(r'^([A-Za-z_][A-Za-z0-9_-]*):(?:[ \t\r\n]|$)', line))]
    spans = {}
    for pos, (start, key) in enumerate(keys):
        if key not in MODEL_FIELDS:
            continue
        if key in spans:
            raise ValueError(f'Duplicate protected field: {key}')
        end = keys[pos + 1][0] if pos + 1 < len(keys) else len(header)
        spans[key] = (start, end)
    return spans


def model_field_blocks(data):
    _, header, _ = frontmatter_parts(data)
    return {key: ''.join(header[start:end])
            for key, (start, end) in model_field_spans(header).items()}


def strip_language_links(source):
    """Remove repository navigation from role prompts and personal rules."""
    return re.sub(
        rb'^<!-- role-language:start -->\r?\n.*?^<!-- role-language:end -->\r?\n(?:\r?\n)?',
        b'', source, flags=re.MULTILINE | re.DOTALL)


def merge_preserving_model_settings(source, existing):
    """An empty template value never clears an existing model selection.

    Preserve both values and missing-key state. Brand-new agents use the template.
    This function also supports targeted restoration into an unchanged role body.
    """
    source = strip_language_links(source)
    if existing is None:
        return source
    opening, header, remainder = frontmatter_parts(source)
    old_blocks = model_field_blocks(existing)
    spans = model_field_spans(header)
    for key, (start, end) in sorted(spans.items(), key=lambda item: item[1][0], reverse=True):
        header[start:end] = [old_blocks[key]] if key in old_blocks else []
    for key in MODEL_FIELDS:
        if key in old_blocks and key not in spans:
            header.append(old_blocks[key])
    merged = ''.join(opening + header + remainder).encode('utf-8')
    if model_field_blocks(merged) != old_blocks:
        raise ValueError('Model settings were not preserved exactly')
    return merged


def atomic_write(path, data, mode=0o600):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix='.' + path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.chmod(temp, mode)
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def load_roles(language='cn'):
    if language not in ROLE_DIRECTORIES:
        raise ValueError(f'Unsupported role language: {language}')
    roles = []
    names = set()
    for path in sorted((ROOT / ROLE_DIRECTORIES[language]).glob('*.md')):
        _, header, remainder = frontmatter_parts(path.read_bytes())
        fields = {}
        for line in header:
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            match = re.fullmatch(r'([A-Za-z][A-Za-z0-9]*):[ \t]*(.*?)\s*', line)
            if not match or match[1] in fields:
                raise ValueError(f'Unsupported or duplicate template field in {path}: {line.strip()}')
            fields[match[1]] = match[2]
        name = fields.get('name', '')
        description = fields.get('description', 'null')
        if not re.fullmatch(r'[a-z][a-z0-9-]+', name) or name in names:
            raise ValueError(f'Invalid or duplicate role name in {path}')
        description = json.loads(description)
        if not isinstance(description, str) or not description.strip():
            raise ValueError(f'Missing description in {path}')
        if any(fields.get(key) not in ('', 'null', '~') for key in MODEL_FIELDS):
            raise ValueError(f'Expected blank model fields in {path}')
        if fields.get('enabled') == 'false' or not ''.join(remainder[1:]).strip():
            raise ValueError(f'Disabled or empty role in {path}')
        names.add(name)
        roles.append({'name': name, 'path': str(path)})
    if not roles:
        raise ValueError(f'No role templates found in {ROOT / ROLE_DIRECTORIES[language]}')
    return roles


def rule_id(index):
    # Slots are shared across languages, including pre-localization installs.
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'levin-user-agent-orchestration:v1:{index}'))


def rule_length(text):
    """Levin counts UTF-16 code units when enforcing its rule limits."""
    return len(text.encode('utf-16-le')) // 2


def build_rules(language='cn'):
    if language not in RULE_GUIDES:
        raise ValueError(f'Unsupported rule language: {language}')
    path = ROOT / RULE_GUIDES[language]
    text = strip_language_links(path.read_bytes()).decode('utf-8').replace('\r\n', '\n').strip()
    if not text:
        raise ValueError(f'Empty orchestration guide: {path.name}')
    chunks, current = [], ''
    for paragraph in text.split('\n\n'):
        if rule_length(paragraph) > 1700:
            raise ValueError(f'Paragraph exceeds 1700 characters in {path.name}')
        addition = paragraph if not current else current + '\n\n' + paragraph
        if rule_length(addition) > 1700:
            chunks.append(current)
            current = paragraph
        else:
            current = addition
    if current:
        chunks.append(current)
    rules = []
    for i, chunk in enumerate(chunks, 1):
        title = f'{RULE_PREFIXES[language]} {i}/{len(chunks)}'
        content = SCOPE_NOTICES[language] + chunk
        if rule_length(content) > 2000:
            raise ValueError(f'Rule exceeds 2000 characters: {title}')
        normalized = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', content).lower()).strip()
        rules.append({
            'id': rule_id(i),
            'scope': 'personal', 'kind': 'rule', 'title': title,
            'content': content, 'category': 'convention', 'status': 'active',
            'origin': 'user', 'sources': '[]',
            'fingerprint': digest(normalized.encode()),
        })
    return rules


def check_rule_store(db):
    guidance = (
        'Open Levin with the intended profile to initialize its rule store, '
        'or pass --app-data for a different profile. Use --agents-only to install just the roles.'
    )
    if not db.is_file():
        raise FileNotFoundError(f'Levin rule database not found at {db}. {guidance}')
    try:
        with closing(sqlite3.connect(db.as_uri() + '?mode=ro', uri=True, timeout=10)) as connection:
            connection.execute('''
                SELECT id, scope, kind, title, content, category, status, revision,
                       createdAt, updatedAt, origin, sources, fingerprint
                FROM rule_memory_entries LIMIT 0
            ''')
            connection.execute('SELECT scope, mode, generation FROM memory_settings LIMIT 0')
            connection.execute('SELECT id, mode FROM memory_preferences LIMIT 0')
    except sqlite3.Error as error:
        raise ValueError(f'Cannot read a compatible Levin rule store at {db}. {guidance} SQLite reported {error}.') from error


def is_managed_rule(row):
    """Match both the generated title and the stable ID for that slot."""
    match = re.fullmatch(r'(.+) ([1-9][0-9]*)/[1-9][0-9]*', row['title'])
    return (row['scope'] == 'personal' and row['kind'] == 'rule'
            and match is not None and match[1] in RULE_PREFIXES.values()
            and row['id'] == rule_id(match[2]))


def stage_rules(connection, backup, rules):
    connection.execute('BEGIN IMMEDIATE')
    managed_ids = [rule['id'] for rule in rules]
    placeholders = ','.join('?' for _ in managed_ids)
    previous, surplus = [], []
    existing_size = 0
    for row in connection.execute(
            f"SELECT * FROM rule_memory_entries WHERE id IN ({placeholders}) "
            "OR (scope='personal' AND kind='rule' AND status='active')", managed_ids):
        if is_managed_rule(row):
            previous.append(dict(row))
            if row['id'] not in managed_ids:
                surplus.append(row['id'])
        elif row['id'] in managed_ids:
            raise ValueError(f'Cannot replace an unrecognized rule in slot {row["id"]}.')
        else:
            existing_size += rule_length(row['title'] + row['content'])
    required = sum(rule_length(r['title'] + r['content']) for r in rules)
    if existing_size + required > RULE_BUDGET:
        raise ValueError(f'Orchestration needs {required} characters, but only '
                         f'{RULE_BUDGET - existing_size} remain for active personal rules. '
                         'Use --agents-only to leave rules unchanged.')
    settings = connection.execute(
        "SELECT * FROM memory_settings WHERE scope='personal'").fetchone()
    state = {'managed_rule_ids': managed_ids + surplus, 'previous_rules': previous,
             'previous_settings': dict(settings) if settings else None}
    atomic_write(backup / 'rule-state-before.json',
                 (json.dumps(state, ensure_ascii=False, indent=2) + '\n').encode())
    atomic_write(backup / 'rules-after.json',
                 (json.dumps(rules, ensure_ascii=False, indent=2) + '\n').encode())
    now = int(datetime.datetime.now(datetime.timezone.utc).timestamp() * 1000)
    # A shorter edition must not leave the tail of the old guide active.
    connection.executemany("""
        UPDATE rule_memory_entries SET status='disabled',revision=revision+1,updatedAt=?
        WHERE id=?""", [(now, entry_id) for entry_id in surplus])
    old_by_id = {row['id']: row for row in previous}
    for index, rule in enumerate(rules, 1):
        old = old_by_id.get(rule['id'])
        # The host displays rules by createdAt, then UUID. Keep new slots in reading order.
        values = {**rule, 'revision': old['revision'] + 1 if old else 1,
                  'createdAt': old['createdAt'] if old else now - len(rules) + index,
                  'updatedAt': now}
        connection.execute('''
            INSERT INTO rule_memory_entries
            (id,scope,kind,title,content,category,status,revision,createdAt,updatedAt,origin,sources,fingerprint)
            VALUES (:id,:scope,:kind,:title,:content,:category,:status,:revision,:createdAt,:updatedAt,:origin,:sources,:fingerprint)
            ON CONFLICT(id) DO UPDATE SET title=excluded.title,content=excluded.content,
            category=excluded.category,status=excluded.status,revision=excluded.revision,
            updatedAt=excluded.updatedAt,fingerprint=excluded.fingerprint
        ''', values)
    preference = connection.execute('SELECT mode FROM memory_preferences WHERE id=1').fetchone()
    mode = settings['mode'] if settings else preference['mode'] if preference else 'automatic'
    connection.execute('''INSERT INTO memory_settings (scope,mode,generation) VALUES ('personal',?,1)
        ON CONFLICT(scope) DO UPDATE SET generation=generation+1''', (mode,))


def main(language='cn', app_data=None, agents_only=False, state_dir=None):
    profile = Path(app_data if app_data is not None else APP_DATA).expanduser().absolute()
    agents_dir = profile / 'agents'
    db = profile / 'rules-memory/store.sqlite'
    if not profile.is_dir():
        raise FileNotFoundError(
            f'Levin user data directory not found at {profile}. '
            'Open Levin to initialize its profile, or pass --app-data with the actual directory.')
    if (agents_dir.exists() or agents_dir.is_symlink()) and not agents_dir.is_dir():
        raise NotADirectoryError(f'Levin agent destination is not a directory at {agents_dir}.')
    if not agents_only:
        check_rule_store(db)
    roles = load_roles(language)
    rules = [] if agents_only else build_rules(language)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    state_dir = ROOT if state_dir is None else state_dir
    backup = state_dir / 'backups' / stamp
    (backup / 'agents').mkdir(parents=True)
    os.chmod(backup, 0o700)
    manifest = {
        'created_at_utc': stamp, 'status': 'prepared',
        'destination': str(agents_dir), 'rules_database': None if agents_only else str(db),
        'rules_status': 'skipped' if agents_only else 'pending',
        'backup_directory': str(backup), 'roles': [],
        'runtime_reload_verified': False,
        'preserved_destination_fields': list(MODEL_FIELDS),
        'role_language': language,
        'role_source_directory': ROLE_DIRECTORIES[language],
        'rules_language': None if agents_only else language,
        'rules_source': None if agents_only else RULE_GUIDES[language],
    }
    prepared_files = {}
    for role in roles:
        source = Path(role['path'])
        dest = agents_dir / (role['name'] + '.md')
        original = dest.read_bytes() if dest.exists() else None
        if original is not None:
            shutil.copy2(dest, backup / 'agents' / dest.name)
        source_data = source.read_bytes()
        merged = merge_preserving_model_settings(source_data, original)
        prepared_files[str(dest)] = merged
        manifest['roles'].append({
            'source': str(source), 'destination': str(dest),
            'before_sha256': digest(original) if original is not None else None,
            'source_sha256': digest(source_data),
            'after_sha256': digest(merged),
            'preserved_fields': list(MODEL_FIELDS) if original is not None else [],
        })

    connection = None
    changed_files = []
    try:
        if not agents_only:
            connection = sqlite3.connect(db.as_uri() + '?mode=rw', uri=True, timeout=10)
            connection.row_factory = sqlite3.Row
            stage_rules(connection, backup, rules)
        atomic_write(backup / 'installation.json',
                     (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode())
        for entry in manifest['roles']:
            dest, source = Path(entry['destination']), Path(entry['source'])
            actual = digest(dest.read_bytes()) if dest.exists() else None
            assert actual == entry['before_sha256'], f'Concurrent edit: {dest}'
            assert digest(source.read_bytes()) == entry['source_sha256'], f'Concurrent source edit: {source}'
            data = prepared_files[str(dest)]
            atomic_write(dest, data, dest.stat().st_mode & 0o777 if dest.exists() else 0o600)
            changed_files.append(entry)
        if connection is not None:
            connection.commit()
    except BaseException:
        if connection is not None:
            connection.rollback()
        for entry in reversed(changed_files):
            dest = Path(entry['destination'])
            if digest(dest.read_bytes()) != entry['after_sha256']:
                continue  # Preserve any subsequent external edit.
            if entry['before_sha256'] is None:
                dest.unlink()
            else:
                atomic_write(dest, (backup / 'agents' / dest.name).read_bytes(),
                             dest.stat().st_mode & 0o777)
        raise
    finally:
        if connection is not None:
            connection.close()

    manifest.update(status='installed', rule_ids=[rule['id'] for rule in rules],
                    rules_status='skipped' if agents_only else 'installed',
                    rules_count=len(rules),
                    rules_characters=sum(rule_length(rule['title'] + rule['content']) for rule in rules))
    payload = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode()
    atomic_write(backup / 'installation.json', payload)
    atomic_write(state_dir / 'installation-latest.json', payload)
    print(json.dumps({'status': 'installed', 'roles': len(roles), 'rules': len(rules),
                      'role_language': language, 'rules_language': manifest['rules_language'],
                      'rules_source': manifest['rules_source'], 'rules_status': manifest['rules_status'],
                      'backup': str(backup), 'runtime_reload_verified': False}, ensure_ascii=False))


def install_download(language, app_data, agents_only):
    """Stage only the reviewed layout of role templates and rules from GitHub."""
    global ROOT
    profile = app_data.expanduser().absolute()
    with urlopen(REPO_ARCHIVE, timeout=30) as response:
        archive_data = response.read(4 * 1024 * 1024 + 1)
    if len(archive_data) > 4 * 1024 * 1024:
        raise ValueError('Role archive is unexpectedly large.')
    folder = ROLE_DIRECTORIES[language]
    previous_root = ROOT
    with tempfile.TemporaryDirectory(prefix='levin-roles-') as temporary, ZipFile(BytesIO(archive_data)) as archive:
        ROOT = Path(temporary)
        try:
            for member in archive.infolist():
                relative = member.filename[len('subagent-roles-main/'):] if member.filename.startswith('subagent-roles-main/') else ''
                if ((not agents_only and relative == RULE_GUIDES[language])
                        or re.fullmatch(folder + r'/[a-z0-9-]+\.md', relative)):
                    if member.file_size > 256 * 1024:
                        raise ValueError(f'Oversized template in archive: {relative}')
                    atomic_write(ROOT / relative, archive.read(member))
            main(language, profile, agents_only, state_dir=profile / 'subagent-roles')
        finally:
            ROOT = previous_root


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=tuple(ROLE_DIRECTORIES), default='cn',
                        help='Language for both roles and main-agent orchestration rules '
                             '(cn for Chinese by default, en for English).')
    parser.add_argument('--app-data', type=Path, default=APP_DATA,
                        help='Path to the existing Levin user data directory.')
    parser.add_argument('--agents-only', action='store_true',
                        help='Install role files without opening or updating the rule database.')
    parser.add_argument('--download', action='store_true',
                        help='Fetch templates from GitHub and keep backups in the Levin profile.')
    args = parser.parse_args()
    try:
        install = install_download if args.download else main
        install(args.language, args.app_data, args.agents_only)
    except (OSError, ValueError, sqlite3.Error, BadZipFile) as error:
        parser.exit(1, f'Levin installation failed: {error}\n')
