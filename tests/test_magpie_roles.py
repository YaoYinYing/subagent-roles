import unittest

from scripts.magpie_roles import ROOT, catalog


class MagpieRoles(unittest.TestCase):
    def test_import_folders_match_templates(self):
        for lang in ('cn', 'en'):
            expected = catalog(lang)
            actual = {p.name: p.read_text(encoding='utf-8')
                      for p in (ROOT / 'magpie' / lang).glob('*.md')}
            self.assertEqual(set(actual), set(expected))
            for filename, text in actual.items():
                self.assertEqual(text, expected[filename], filename)
                header, body = text[4:].split('\n---\n', 1)
                self.assertEqual(header.splitlines()[0], 'name: ' + filename[:-3])
                self.assertEqual(len(header.splitlines()), 2)
                self.assertTrue(header.splitlines()[1].startswith('description: "'))
                self.assertTrue(body.strip())
                self.assertNotRegex(text, 'Claude|Levin|modelConfigId|the the host')
