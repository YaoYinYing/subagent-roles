"""Model settings belong to the installed agent, not the blank role template."""
import importlib.util
import contextlib
import io
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location(
    'install_agents', Path(__file__).resolve().parents[1] / 'scripts' / 'install_agents.py')
INSTALLER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INSTALLER)


def document(fields='', body='new role body', newline='\n'):
    return ('---\nname: test-role\n' + fields + 'skills: true\n---\n\n' + body + '\n').replace(
        '\n', newline).encode()


class PreserveModelSettings(unittest.TestCase):
    def setUp(self):
        self.source = document('model:\nmodelConfigId:\n')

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
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / 'repo'
            root.mkdir()
            (root / 'roles').mkdir()
            for source in (INSTALLER.ROOT / 'roles').glob('*.md'):
                shutil.copy2(source, root / 'roles' / source.name)
            shutil.copy2(INSTALLER.ROOT / 'main-agent-orchestration.md', root / 'main-agent-orchestration.md')
            dest = Path(temporary) / 'installed'
            dest.mkdir()
            existing = document('model: provider/local-model\nmodelConfigId: chosen-profile\n', 'old body')
            (dest / 'researcher.md').write_bytes(existing)
            (dest / 'project-auditor.md').write_bytes(document(body='previous auditor'))
            db = Path(temporary) / 'rules.sqlite'
            with sqlite3.connect(db) as connection:
                connection.executescript('''
                    CREATE TABLE rule_memory_entries (
                      id TEXT PRIMARY KEY,scope TEXT,kind TEXT,title TEXT,content TEXT,
                      category TEXT,status TEXT,revision INTEGER,createdAt INTEGER,
                      updatedAt INTEGER,origin TEXT,sources TEXT,fingerprint TEXT);
                    CREATE TABLE memory_settings (scope TEXT PRIMARY KEY,mode TEXT,generation INTEGER);
                    CREATE TABLE memory_preferences (id INTEGER PRIMARY KEY,mode TEXT);
                    INSERT INTO memory_settings VALUES ('personal','automatic',1);
                ''')
            with patch.multiple(INSTALLER, ROOT=root, DEST=dest, DB=db):
                with contextlib.redirect_stdout(io.StringIO()):
                    INSTALLER.main()
            installed = (dest / 'researcher.md').read_bytes()
            self.assertEqual(INSTALLER.model_field_blocks(installed), INSTALLER.model_field_blocks(existing))
            self.assertEqual(INSTALLER.model_field_blocks((dest / 'project-auditor.md').read_bytes()), {})
            self.assertIn(b'Dimitri', installed)
            self.assertNotIn(b'old body', installed)
            manifest = json.loads((root / 'installation-latest.json').read_text())
            entry = next(row for row in manifest['roles'] if Path(row['destination']).name == 'researcher.md')
            self.assertEqual(entry['after_sha256'], INSTALLER.digest(installed))
            self.assertNotEqual(entry['source_sha256'], entry['after_sha256'])
            for row in manifest['roles']:
                before = (Path(manifest['backup_directory']) / 'agents' / Path(row['destination']).name)
                expected = INSTALLER.merge_preserving_model_settings(
                    Path(row['source']).read_bytes(), before.read_bytes() if before.exists() else None)
                self.assertEqual(Path(row['destination']).read_bytes(), expected)


if __name__ == '__main__':
    unittest.main()
