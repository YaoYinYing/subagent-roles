#!/usr/bin/env python3
"""Install this reviewed role set and its user-authored orchestration rules.

Does not restart Levin, modify its application package, or rewrite config.json.
Uses atomic file replacement and one SQLite transaction; backs up affected rows
and existing role files before mutation. Requires Ruby's standard YAML library.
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
import subprocess
import tempfile
import unicodedata
import uuid


ROOT = Path(__file__).resolve().parents[1]
APP_DATA = Path.home() / 'Library/Application Support/Levin Harness'
DEST = APP_DATA / 'agents'
DB = APP_DATA / 'rules-memory/store.sqlite'
PREFIX = 'Levin 多角色调度'
MODEL_FIELDS = ('model', 'modelConfigId')
ROLE_DIRECTORIES = {'cn': 'role_cn', 'en': 'role'}
SCOPE_NOTICE = (
    '适用范围：以下仅约束作为主 agent 的调度行为。若你是被委派的 '
    'subagent，执行自己的角色与当前任务，不据此派生其他 agent。\n\n'
)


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


def merge_preserving_model_settings(source, existing):
    """An empty template value never clears an existing model selection.

    Preserve both values and missing-key state. Brand-new agents use the template.
    This function also supports targeted restoration into an unchanged role body.
    """
    # Repository navigation is documentation, not part of the installed prompt.
    source = re.sub(
        rb'^<!-- role-language:start -->\r?\n.*?^<!-- role-language:end -->\r?\n(?:\r?\n)?',
        b'', source, flags=re.MULTILINE | re.DOTALL)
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
    script = r'''
require 'yaml'
require 'json'
puts JSON.generate(ARGV.map do |p|
  text = File.read(p)
  parts = text.split(/^---\s*$\n?/, 3)
  raise "Missing frontmatter: #{p}" unless parts.length == 3
  h = YAML.safe_load(parts[1])
  raise "Missing description: #{p}" unless h['description'].is_a?(String) && !h['description'].strip.empty?
  %w[model modelConfigId].each { |key| raise "Expected blank #{key}: #{p}" unless h.key?(key) && h[key].nil? }
  raise "Disabled role: #{p}" if h['enabled'] == false
  raise "Empty body: #{p}" if parts[2].strip.empty?
  {'path' => p, 'name' => h.fetch('name')}
end)
'''
    directory = ROOT / ROLE_DIRECTORIES[language]
    paths = sorted(directory.glob('*.md'))
    roles = json.loads(subprocess.check_output(
        ['ruby', '-e', script, *map(str, paths)], text=True))
    assert roles, f'No agent templates found in {directory.name}/'
    assert len({role['name'] for role in roles}) == len(roles), 'Duplicate agent names'
    for role in roles:
        assert re.fullmatch(r'[a-z][a-z0-9-]+', role['name'])
    return roles


def build_rules():
    text = (ROOT / 'main-agent-orchestration.md').read_text()
    chunks, current = [], ''
    for paragraph in text.strip().split('\n\n'):
        assert len(paragraph) < 1700, 'Oversized indivisible rule paragraph'
        addition = paragraph if not current else current + '\n\n' + paragraph
        if len(addition) > 1700:
            chunks.append(current)
            current = paragraph
        else:
            current = addition
    if current:
        chunks.append(current)
    rules = []
    for i, chunk in enumerate(chunks, 1):
        title = f'{PREFIX} {i}/{len(chunks)}'
        content = SCOPE_NOTICE + chunk
        assert len(content) <= 2000
        normalized = re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', content).lower()).strip()
        rules.append({
            'id': str(uuid.uuid5(uuid.NAMESPACE_URL, f'levin-user-agent-orchestration:v1:{i}')),
            'scope': 'personal', 'kind': 'rule', 'title': title,
            'content': content, 'category': 'convention', 'status': 'active',
            'origin': 'user', 'sources': '[]',
            'fingerprint': digest(normalized.encode()),
        })
    return rules


def main(language='cn'):
    roles, rules = load_roles(language), build_rules()
    assert DEST.is_dir() and DB.is_file()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    backup = ROOT / 'backups' / stamp
    (backup / 'agents').mkdir(parents=True)
    os.chmod(backup, 0o700)
    manifest = {
        'created_at_utc': stamp, 'status': 'prepared',
        'destination': str(DEST), 'rules_database': str(DB),
        'backup_directory': str(backup), 'roles': [],
        'runtime_reload_verified': False,
        'preserved_destination_fields': list(MODEL_FIELDS),
        'role_language': language,
        'role_source_directory': ROLE_DIRECTORIES[language],
    }
    prepared_files = {}
    for role in roles:
        source = Path(role['path'])
        dest = DEST / (role['name'] + '.md')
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

    connection = sqlite3.connect(DB, timeout=10)
    connection.row_factory = sqlite3.Row
    changed_files = []
    try:
        connection.execute('BEGIN IMMEDIATE')
        managed_ids = [rule['id'] for rule in rules]
        placeholders = ','.join('?' for _ in managed_ids)
        previous = [dict(row) for row in connection.execute(
            f'SELECT * FROM rule_memory_entries WHERE id IN ({placeholders})', managed_ids)]
        assert all(row['scope'] == 'personal' and row['kind'] == 'rule'
                   and row['title'].startswith(PREFIX) for row in previous)
        existing_size = connection.execute(
            f"SELECT coalesce(sum(length(title)+length(content)),0) FROM rule_memory_entries "
            f"WHERE scope='personal' AND kind='rule' AND status='active' AND id NOT IN ({placeholders})",
            managed_ids).fetchone()[0]
        assert existing_size + sum(len(r['title']) + len(r['content']) for r in rules) <= 12000
        settings = connection.execute(
            "SELECT * FROM memory_settings WHERE scope='personal'").fetchone()
        state = {'managed_rule_ids': managed_ids, 'previous_rules': previous,
                 'previous_settings': dict(settings) if settings else None}
        atomic_write(backup / 'rule-state-before.json',
                     (json.dumps(state, ensure_ascii=False, indent=2) + '\n').encode())
        atomic_write(backup / 'installation.json',
                     (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode())
        atomic_write(backup / 'rules-after.json',
                     (json.dumps(rules, ensure_ascii=False, indent=2) + '\n').encode())
        for entry in manifest['roles']:
            dest, source = Path(entry['destination']), Path(entry['source'])
            actual = digest(dest.read_bytes()) if dest.exists() else None
            assert actual == entry['before_sha256'], f'Concurrent edit: {dest}'
            assert digest(source.read_bytes()) == entry['source_sha256'], f'Concurrent source edit: {source}'
            data = prepared_files[str(dest)]
            atomic_write(dest, data, dest.stat().st_mode & 0o777 if dest.exists() else 0o600)
            changed_files.append(entry)
        now = int(datetime.datetime.now(datetime.timezone.utc).timestamp() * 1000)
        old_by_id = {row['id']: row for row in previous}
        for rule in rules:
            old = old_by_id.get(rule['id'])
            values = {**rule, 'revision': old['revision'] + 1 if old else 1,
                      'createdAt': old['createdAt'] if old else now, 'updatedAt': now}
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
        connection.execute('''INSERT INTO memory_settings VALUES ('personal',?,1)
            ON CONFLICT(scope) DO UPDATE SET generation=generation+1''', (mode,))
        connection.commit()
    except BaseException:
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
        connection.close()

    manifest.update(status='installed', rule_ids=[rule['id'] for rule in rules],
                    rules_count=len(rules),
                    rules_characters=sum(len(rule['title']) + len(rule['content']) for rule in rules))
    payload = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode()
    atomic_write(backup / 'installation.json', payload)
    atomic_write(ROOT / 'installation-latest.json', payload)
    print(json.dumps({'status': 'installed', 'roles': len(roles), 'rules': len(rules),
                      'backup': str(backup), 'runtime_reload_verified': False}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=tuple(ROLE_DIRECTORIES), default='cn',
                        help='Role language to install; defaults to Chinese (role_cn/). '
                             'The shared orchestration rules remain Chinese.')
    main(language=parser.parse_args().language)
