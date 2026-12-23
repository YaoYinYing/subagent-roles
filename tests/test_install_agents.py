"""Check bilingual role catalogs and installations in temporary Levin profiles."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile


SPEC = importlib.util.spec_from_file_location(
    'install_agents', Path(__file__).resolve().parents[1] / 'scripts' / 'install_agents.py')
INSTALLER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INSTALLER)
GUIDES = {'cn': 'main-agent-orchestration_cn.md', 'en': 'main-agent-orchestration.md'}


def document(fields='', body='new role body', newline='\n'):
    return ('---\nname: test-role\n' + fields + 'skills: true\n---\n\n' + body + '\n').replace(
        '\n', newline).encode()


def create_rule_store(profile):
    db = profile / 'rules-memory' / 'store.sqlite'
    db.parent.mkdir(parents=True)
    with contextlib.closing(sqlite3.connect(db)) as connection:
        connection.executescript('''
            CREATE TABLE rule_memory_entries (
              id TEXT PRIMARY KEY,scope TEXT,kind TEXT,title TEXT,content TEXT,
              category TEXT,status TEXT,revision INTEGER,createdAt INTEGER,
              updatedAt INTEGER,origin TEXT,sources TEXT,fingerprint TEXT);
            CREATE TABLE memory_settings (scope TEXT PRIMARY KEY,mode TEXT,generation INTEGER);
            CREATE TABLE memory_preferences (id INTEGER PRIMARY KEY,mode TEXT);
            INSERT INTO memory_settings VALUES ('personal','automatic',1);
        ''')
    return db


class RoleCatalog(unittest.TestCase):
    SKILLS = {
        'en': 'skills/levin-agent-orchestration/SKILL.md',
        'cn': 'skills_cn/levin-agent-orchestration/SKILL.md',
    }

    def test_readmes_link_all_roles_in_name_order(self):
        for language, readme in [('en', 'README.md'), ('cn', 'README_CN.md')]:
            paths = [Path(role['path']) for role in INSTALLER.load_roles(language)]
            expected = sorted((p.stem.split('-')[0].capitalize(),
                               p.relative_to(INSTALLER.ROOT).as_posix()) for p in paths)
            text = (INSTALLER.ROOT / readme).read_text(encoding='utf-8')
            links = re.findall(r'^\| \[([^\]]+)\]\((role(?:_cn)?/[^)]+)\)', text, re.M)
            self.assertEqual(links, expected, readme)

    def test_readmes_link_both_skills(self):
        for readme in ('README.md', 'README_CN.md'):
            text = (INSTALLER.ROOT / readme).read_text(encoding='utf-8')
            links = re.findall(r'\[[^\]]+\]\((?:\./)?([^)#]+)(?:#[^)]*)?\)', text)
            for path in self.SKILLS.values():
                self.assertIn(path, links, readme)

    def test_bilingual_skill_frontmatter(self):
        for language, path in self.SKILLS.items():
            with self.subTest(path=path):
                header = INSTALLER.frontmatter_parts((INSTALLER.ROOT / path).read_bytes())[1]
                fields = {key: value.strip().strip("\"'") for key, value in
                          re.findall(r'^(name|description):(.*)$', ''.join(header), re.M)}
                self.assertEqual(fields['name'], Path(path).parent.name)
                description = fields['description']
                self.assertNotEqual(description.lower(), 'null')
                if language == 'cn':
                    self.assertRegex(description, r'[\u4e00-\u9fff]')
                else:
                    self.assertRegex(description, r'[A-Za-z]')
                    self.assertNotRegex(description, r'[\u4e00-\u9fff]')

    def test_bilingual_guides_link_to_each_other(self):
        for stem in ('main-agent-orchestration', 'docs/levin-native-capabilities'):
            for suffix, other in [('', '_cn'), ('_cn', '')]:
                path = INSTALLER.ROOT / f'{stem}{suffix}.md'
                target = re.escape(f'{Path(stem).name}{other}.md')
                self.assertRegex(path.read_text(encoding='utf-8'),
                                 rf'\[[^\]]+\]\((?:\./)?{target}\)', path)

    def test_main_guides_and_skills_route_to_installed_roles(self):
        expected = [(Path(r['path']).stem.split('-')[0].capitalize(), r['name'])
                    for r in INSTALLER.load_roles()]
        for path in GUIDES.values():
            guide = (INSTALLER.ROOT / path).read_text(encoding='utf-8')
            self.assertCountEqual(re.findall(r'^- (\w+) / `([\w-]+)` ', guide, re.M), expected, path)
        for path in self.SKILLS.values():
            skill = (INSTALLER.ROOT / path).read_text(encoding='utf-8')
            routes = re.findall(r'^\| *(\w+) */ *[^|\n]+\| *`([\w-]+)` *\|', skill, re.M)
            self.assertCountEqual(routes, expected, path)

    def test_rules_reproduce_selected_guide_without_navigation(self):
        self.assertEqual(INSTALLER.build_rules(), INSTALLER.build_rules('cn'))
        for language, prefix, scope in [('cn', 'Levin 多角色调度', '适用范围'),
                                        ('en', 'Levin agent orchestration', 'Scope')]:
            with self.subTest(language=language):
                guide = (INSTALLER.ROOT / GUIDES[language]).read_text(encoding='utf-8')
                body = guide.split('<!-- role-language:end -->', 1)[1].strip()
                rules = INSTALLER.build_rules(language)
                self.assertLessEqual(sum(INSTALLER.rule_length(r['title'] + r['content']) for r in rules),
                                     12000)
                chunks = []
                for index, rule in enumerate(rules, 1):
                    self.assertEqual(rule['title'], f'{prefix} {index}/{len(rules)}')
                    self.assertLessEqual(INSTALLER.rule_length(rule['content']), 2000)
                    notice, chunk = rule['content'].split('\n\n', 1)
                    self.assertTrue(notice.startswith(scope), notice)
                    self.assertIn('subagent', notice.lower())
                    if language == 'en':
                        self.assertNotRegex(rule['content'], r'[\u4e00-\u9fff]')
                    chunks.append(chunk)
                self.assertEqual('\n\n'.join(chunks), body)


class PreserveModelSettings(unittest.TestCase):
    def setUp(self):
        self.source = document('model:\nmodelConfigId:\n')

    def test_linux_prefers_native_profile_name(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            with patch.object(sys, 'platform', 'linux'), patch.dict(
                    os.environ, {'XDG_CONFIG_HOME': str(base)}, clear=True):
                native = base / 'levin-harness'
                legacy = base / 'Levin Harness'
                self.assertEqual(INSTALLER.default_app_data(), native)
                legacy.mkdir()
                self.assertEqual(INSTALLER.default_app_data(), legacy)
                native.mkdir()
                self.assertEqual(INSTALLER.default_app_data(), native)

    def test_configured_values_survive_and_role_body_updates(self):
        existing = document('model: "provider/model" # chosen locally\nmodelConfigId: profile-id\n', 'old body')
        merged = INSTALLER.merge_preserving_model_settings(self.source, existing)
        self.assertEqual(INSTALLER.model_field_blocks(merged), INSTALLER.model_field_blocks(existing))
        self.assertIn(b'new role body', merged)
        self.assertNotIn(b'old body', merged)

    def test_absent_keys_stay_absent(self):
        merged = INSTALLER.merge_preserving_model_settings(self.source, document())
        self.assertEqual(INSTALLER.model_field_blocks(merged), {})

    def test_one_configured_key_does_not_create_the_other(self):
        existing = document('modelConfigId: "profile-id"\n')
        merged = INSTALLER.merge_preserving_model_settings(self.source, existing)
        self.assertEqual(INSTALLER.model_field_blocks(merged), INSTALLER.model_field_blocks(existing))

    def test_explicit_empty_and_null_values_are_preserved(self):
        existing = document("model: ''\nmodelConfigId: null\n")
        merged = INSTALLER.merge_preserving_model_settings(self.source, existing)
        self.assertEqual(INSTALLER.model_field_blocks(merged), INSTALLER.model_field_blocks(existing))

    def test_multiline_value_and_crlf_are_preserved(self):
        existing = document('model: >-\n  provider/model\nmodelConfigId: profile-id\n', newline='\r\n')
        merged = INSTALLER.merge_preserving_model_settings(self.source, existing)
        self.assertEqual(INSTALLER.model_field_blocks(merged), INSTALLER.model_field_blocks(existing))

    def test_new_agent_retains_blank_template_fields(self):
        self.assertEqual(INSTALLER.merge_preserving_model_settings(self.source, None), self.source)

    def test_preservation_is_idempotent(self):
        existing = document('model: provider/model\nmodelConfigId: profile-id\n')
        first = INSTALLER.merge_preserving_model_settings(self.source, existing)
        self.assertEqual(INSTALLER.merge_preserving_model_settings(self.source, first), first)

    def test_ambiguous_duplicate_keys_are_rejected(self):
        existing = document('model: provider/one\nmodel: provider/two\n')
        with self.assertRaisesRegex(ValueError, 'Duplicate protected field'):
            INSTALLER.merge_preserving_model_settings(self.source, existing)

    def test_missing_frontmatter_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'frontmatter'):
            INSTALLER.merge_preserving_model_settings(self.source, b'not a role file')

    def test_full_install_keeps_existing_models_and_records_merged_hash(self):
        self.check_full_install('cn')

    def test_explicit_english_install_keeps_models_and_selects_english(self):
        self.check_full_install('en')

    def test_first_full_install_creates_agents_directory(self):
        self.check_full_install('cn', first_install=True)

    def check_full_install(self, language, first_install=False):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / 'repo'
            root.mkdir()
            for directory in INSTALLER.ROLE_DIRECTORIES.values():
                (root / directory).mkdir()
                for source in (INSTALLER.ROOT / directory).glob('*.md'):
                    shutil.copy2(source, root / directory / source.name)
            for guide in GUIDES.values():
                shutil.copy2(INSTALLER.ROOT / guide, root / guide)
            profile = Path(temporary) / 'Levin Profile #1'
            dest = profile / 'agents'
            existing = document('model: provider/local-model\nmodelConfigId: chosen-profile\n', 'old body')
            if not first_install:
                dest.mkdir(parents=True)
                (dest / 'researcher.md').write_bytes(existing)
                (dest / 'project-auditor.md').write_bytes(document(body='previous auditor'))
            db = create_rule_store(profile)
            with patch.multiple(INSTALLER, ROOT=root, APP_DATA=profile):
                with contextlib.redirect_stdout(io.StringIO()):
                    if language == 'cn' and not first_install:
                        INSTALLER.main()
                    else:
                        INSTALLER.main(language=language, app_data=profile)
            installed = (dest / 'researcher.md').read_bytes()
            if not first_install:
                self.assertEqual(INSTALLER.model_field_blocks(installed), INSTALLER.model_field_blocks(existing))
                self.assertEqual(INSTALLER.model_field_blocks((dest / 'project-auditor.md').read_bytes()), {})
            self.assertIn(b'Dimitri', installed)
            self.assertNotIn(b'old body', installed)
            manifest = json.loads((root / 'installation-latest.json').read_text())
            directory = INSTALLER.ROLE_DIRECTORIES[language]
            self.assertEqual(manifest['rules_status'], 'installed')
            self.assertEqual(manifest['rules_database'], str(db))
            self.assertEqual(manifest['rules_language'], language)
            self.assertEqual(manifest['rules_source'], GUIDES[language])
            expected_rules = INSTALLER.build_rules(language)
            self.assertEqual(manifest['rules_count'], len(expected_rules))
            with contextlib.closing(sqlite3.connect(db)) as connection:
                rows = connection.execute('SELECT id,title,content FROM rule_memory_entries').fetchall()
                self.assertCountEqual(rows, [(r['id'], r['title'], r['content']) for r in expected_rules])
            self.assertEqual(manifest['role_language'], language)
            self.assertEqual(manifest['role_source_directory'], directory)
            self.assertTrue(all(Path(row['source']).parent.name == directory
                                for row in manifest['roles']))
            self.assertIn('你的名字是 Dimitri' if language == 'cn' else 'You are Dimitri',
                          installed.decode())
            self.assertNotIn('role-language:', installed.decode())
            entry = next(row for row in manifest['roles'] if Path(row['destination']).name == 'researcher.md')
            self.assertEqual(entry['after_sha256'], INSTALLER.digest(installed))
            self.assertNotEqual(entry['source_sha256'], entry['after_sha256'])
            for row in manifest['roles']:
                before = (Path(manifest['backup_directory']) / 'agents' / Path(row['destination']).name)
                expected = INSTALLER.merge_preserving_model_settings(
                    Path(row['source']).read_bytes(), before.read_bytes() if before.exists() else None)
                self.assertEqual(Path(row['destination']).read_bytes(), expected)

    def test_missing_or_uninitialized_rule_store_has_no_side_effects(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            profile = root / 'Levin Profile'
            profile.mkdir()
            db = profile / 'rules-memory' / 'store.sqlite'
            with patch.object(INSTALLER, 'ROOT', root):
                with self.assertRaisesRegex(FileNotFoundError, 'store.sqlite.*--agents-only'):
                    INSTALLER.main(app_data=profile)
                self.assertFalse(db.exists())
                db.parent.mkdir()
                db.touch()
                with self.assertRaisesRegex(ValueError, 'compatible Levin rule store.*store.sqlite'):
                    INSTALLER.main(app_data=profile)
                self.assertEqual(db.stat().st_size, 0)
            self.assertFalse((profile / 'agents').exists())
            self.assertFalse((root / 'backups').exists())
            self.assertFalse((root / 'installation-latest.json').exists())

    def test_agents_only_cli_uses_explicit_profile_without_creating_database(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script = root / 'scripts' / 'install_agents.py'
            script.parent.mkdir()
            shutil.copy2(INSTALLER.__file__, script)
            shutil.copytree(INSTALLER.ROOT / 'role_cn', root / 'role_cn')
            profile = root / 'Levin Profile #1'
            profile.mkdir()
            args = [sys.executable, str(script), '--app-data', str(profile)]
            full_install = subprocess.run(args, capture_output=True, text=True, check=False)
            self.assertNotEqual(full_install.returncode, 0)
            self.assertIn('store.sqlite', full_install.stderr)
            self.assertIn('--agents-only', full_install.stderr)
            self.assertNotIn('Traceback', full_install.stderr)
            result = subprocess.run([*args, '--agents-only'], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)['rules_status'], 'skipped')
            manifest = json.loads((root / 'installation-latest.json').read_text())
            self.assertEqual(manifest['rules_count'], 0)
            self.assertIsNone(manifest['rules_database'])
            self.assertIsNone(manifest['rules_language'])
            self.assertIsNone(manifest['rules_source'])
            self.assertEqual(len(list((profile / 'agents').glob('*.md'))), len(manifest['roles']))
            self.assertFalse((profile / 'rules-memory').exists())

    def test_agent_destination_file_is_reported_before_install(self):
        with tempfile.TemporaryDirectory() as temporary:
            profile = Path(temporary)
            dest = profile / 'agents'
            dest.write_text('existing file')
            with self.assertRaisesRegex(NotADirectoryError, 'agent destination.*agents'):
                INSTALLER.main(app_data=profile, agents_only=True)
            self.assertEqual(dest.read_text(), 'existing file')

    def test_bilingual_templates_share_identities_and_configuration(self):
        chinese = {row['name']: Path(row['path']) for row in INSTALLER.load_roles()}
        english = {row['name']: Path(row['path']) for row in INSTALLER.load_roles('en')}
        self.assertEqual(chinese.keys(), english.keys())
        for name, cn_path in chinese.items():
            cn = cn_path.read_bytes()
            en = english[name].read_bytes()
            self.assertEqual(cn_path.name, english[name].name)
            cn_header = INSTALLER.frontmatter_parts(cn)[1]
            en_header = INSTALLER.frontmatter_parts(en)[1]
            self.assertEqual([line for line in cn_header if not line.startswith('description:')],
                             [line for line in en_header if not line.startswith('description:')])
            self.assertIn(f'../role/{cn_path.name})'.encode(), cn)
            self.assertIn(f'../role_cn/{cn_path.name})'.encode(), en)

    def test_navigation_is_removed_while_model_settings_are_preserved(self):
        marker = ('<!-- role-language:start -->\n'
                  '**English** | [Chinese](../role_cn/test.md)\n'
                  '<!-- role-language:end -->\n\n').encode()
        source = self.source.replace(b'new role body', marker + b'new role body')
        existing = document('model: local/model\nmodelConfigId: local-profile\n')
        merged = INSTALLER.merge_preserving_model_settings(source, existing)
        self.assertNotIn(b'role-language:', merged)
        self.assertNotIn(b'../role_cn/', merged)
        self.assertEqual(INSTALLER.model_field_blocks(merged), INSTALLER.model_field_blocks(existing))
        self.assertEqual(INSTALLER.merge_preserving_model_settings(source, None), self.source)

    def test_unknown_language_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unsupported role language'):
            INSTALLER.load_roles('unknown')
        with self.assertRaisesRegex(ValueError, 'Unsupported rule language'):
            INSTALLER.build_rules('unknown')


class DownloadInstall(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.profile = Path(temporary.name)
        self.db = create_rule_store(self.profile)
        self.state = self.profile / 'subagent-roles'
        self.agent = self.profile / 'agents' / 'researcher.md'

    def download(self, language, guides=('cn', 'en'), agents_only=False):
        archive = io.BytesIO()
        with ZipFile(archive, 'w') as bundle:
            files = [f'{directory}/dimitri-researcher.md' for directory in INSTALLER.ROLE_DIRECTORIES.values()]
            for name in files + [GUIDES[key] for key in guides]:
                bundle.write(INSTALLER.ROOT / name, f'subagent-roles-main/{name}')
        archive.seek(0)
        with patch.object(INSTALLER, 'urlopen', return_value=archive):
            INSTALLER.install_download(language, self.profile, agents_only)

    def test_switch_languages_preserves_user_rule_models_and_backups(self):
        user = ('other-id', 'Levin 多角色调度 99/99', 'Keep my rule')
        with contextlib.closing(sqlite3.connect(self.db)) as connection:
            connection.execute('''INSERT INTO rule_memory_entries (id,title,content,scope,kind,status)
                                  VALUES (?,?,?,'personal','rule','active')''', user)
            connection.commit()
        before = document('model: local/model\nmodelConfigId: my-profile\n')
        self.agent.parent.mkdir()
        self.agent.write_bytes(before)
        previous = []
        for language in ('cn', 'en', 'cn'):
            with self.subTest(language=language), contextlib.redirect_stdout(io.StringIO()):
                if not previous:
                    INSTALLER.main(app_data=self.profile, state_dir=self.state)
                else:
                    self.download(language)
                manifest = json.loads((self.state / 'installation-latest.json').read_bytes())
                self.assertEqual(manifest['rules_language'], language)
                self.assertEqual(manifest['rules_source'], GUIDES[language])
                backup = Path(manifest['backup_directory'])
                self.assertEqual((backup / 'agents' / self.agent.name).read_bytes(), before)
                installed = self.agent.read_bytes()
                self.assertEqual(INSTALLER.model_field_blocks(installed), INSTALLER.model_field_blocks(before))
                self.assertIn('你的名字是 Dimitri' if language == 'cn' else 'You are Dimitri', installed.decode())
                saved = json.loads((backup / 'rule-state-before.json').read_bytes())
                self.assertCountEqual([(r['id'], r['title'], r['content']) for r in saved['previous_rules']
                                       if r['status'] == 'active'], previous)
                rules = INSTALLER.build_rules(language)
                self.assertEqual(json.loads((backup / 'rules-after.json').read_bytes()), rules)
                expected = [(r['id'], r['title'], r['content']) for r in rules]
                with contextlib.closing(sqlite3.connect(self.db)) as connection:
                    active = connection.execute(
                        "SELECT id,title,content FROM rule_memory_entries WHERE status='active'").fetchall()
                self.assertCountEqual(active, [user, *expected])
                before, previous = installed, expected

    def test_missing_selected_guide_fails_before_writes_unless_agents_only(self):
        original = self.db.read_bytes()
        with self.assertRaisesRegex((FileNotFoundError, ValueError), re.escape(GUIDES['cn'])):
            self.download('cn', guides=('en',))
        self.assertFalse(self.agent.parent.exists())
        self.assertFalse(self.state.exists())
        self.assertEqual(self.db.read_bytes(), original)
        with patch.object(sqlite3, 'connect', side_effect=AssertionError), contextlib.redirect_stdout(io.StringIO()):
            self.download('cn', guides=(), agents_only=True)
        manifest = json.loads((self.state / 'installation-latest.json').read_bytes())
        self.assertEqual(manifest['rules_status'], 'skipped')
        self.assertIsNone(manifest['rules_language'])
        self.assertIsNone(manifest['rules_source'])
        self.assertTrue(self.agent.is_file())
        self.assertEqual(self.db.read_bytes(), original)


if __name__ == '__main__':
    unittest.main()
