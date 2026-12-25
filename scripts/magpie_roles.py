"""Generate plain Markdown folders for Magpie's repository importer."""
if __package__:
    from .claude_roles import ROOT, build
else:
    from claude_roles import ROOT, build


def catalog(language):
    host = '当前宿主' if language == 'cn' else 'the host'
    return {key.split('/')[-1]: content.replace('the Claude ', 'the ').replace('Claude', host)
            for key, content in build(language).items() if key.startswith('agents/')}


if __name__ == '__main__':
    for language in ('cn', 'en'):
        directory = ROOT / 'magpie' / language
        directory.mkdir(parents=True, exist_ok=True)
        for filename, content in catalog(language).items():
            (directory / filename).write_bytes(content.encode('utf-8'))
