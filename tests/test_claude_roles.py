import tempfile
import unittest
from pathlib import Path

from scripts.claude_roles import build, install, SKILL


class ClaudeRoles(unittest.TestCase):
    def test_catalog(self):
        cn, en = build('cn'), build('en')
        self.assertEqual(cn.keys(), en.keys())
        for files in (cn, en):
            agents = [key for key in files if key.startswith('agents/')]
            self.assertGreaterEqual(len(agents), 36)
            for key in agents:
                name = Path(key).stem
                self.assertIn(f'name: {name}\n', files[key])
                self.assertIn(f'references/{name}.md', files[f'{SKILL}/SKILL.md'])
                self.assertIn(files[f'{SKILL}/references/{name}.md'], files[key])
                self.assertNotRegex(files[key], r'(?i)levin|modelConfigId|inherit_context|reuse_strategy|role-language|load_tool_packs')
            self.assertIn('Tim', files['agents/tim.md'])

    def test_switch_and_protect_edits(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            cn, en = build('cn'), build('en')
            tim = home / 'agents/tim.md'
            tim.parent.mkdir()
            tim.write_bytes(b'personal')
            with self.assertRaises(ValueError):
                install(cn, home)
            self.assertFalse((home / 'agents/ada.md').exists())
            tim.unlink()
            for files in (cn, cn, en):
                install(files, home)
                self.assertEqual(tim.read_bytes(), files['agents/tim.md'].encode())
            tim.write_bytes(b'edited')
            with self.assertRaises(ValueError):
                install(cn, home)
            self.assertEqual(tim.read_bytes(), b'edited')
            self.assertEqual((home / 'agents/ada.md').read_bytes(), en['agents/ada.md'].encode())
