"""Build Claude plugins or install Claude Code user roles from public templates."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zipfile import ZipFile, ZIP_DEFLATED

if __package__:
    from .install_agents import ROOT, load_roles
else:
    from install_agents import ROOT, load_roles

PLUGIN = 'subagent-roles'
SKILL = 'skills/role-team'
HOST = re.compile(r'Levin|load_tool_packs|tool_search|list_plugin_deployments|skills:true|extensions:true', re.I)


def adapt(source, cn):
    body = source.split('<!-- role-language:end -->', 1)[1].strip()
    body = re.split(r'^## (?:Native Levin capabilities|Levin 原生能力协作)\s*$', body, flags=re.M)[0]
    body = body.replace('Levin Harness', 'Claude').replace('Levin 能力集成', 'Claude 能力集成')
    body = body.replace('Levin capability integration', 'Claude capability integration')
    lines = []
    for line in body.splitlines():
        if line.startswith('##'):
            line = line.replace('Levin', 'Claude')
        if line.startswith('- **') and 'Levin' in line:
            continue
        parts = re.split(r'(?<=。)|(?<=\. )', line)
        lines.append(''.join(part for part in parts if not HOST.search(part)).rstrip())
    text = re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()
    for term, translation in {
        'Knowledge': '可用知识来源' if cn else 'available knowledge sources',
        'Lessons': '既往经验记录' if cn else 'existing lessons',
        '宿主内置的': '获准使用的', '原生 可用知识来源': '可用知识来源',
        '随包 `pdf`': '可用的 PDF', 'the bundled `pdf` skill': 'available PDF tools',
        'native available knowledge sources': 'available knowledge sources',
        'available available knowledge sources': 'available knowledge sources',
    }.items():
        text = text.replace(term, translation)
    scope = ('仅使用本次会话实际提供且已获授权的能力，按真实接口操作。知识库、项目历史、技能和 MCP 均按可用性选用。缺少权限或工具时说明验证缺口。不得自行安装、发布、保存长期记忆或再委派。'
             if cn else 'Use only available, authorized capabilities and their actual schemas. Knowledge sources, history, skills and MCP are optional. Report missing access and verification gaps. Do not independently install, publish, persist memories or delegate.')
    return text + '\n\n' + scope + '\n'


def markdown(name, description, body):
    return f'---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n\n{body}'


def build(language):
    cn = language == 'cn'
    desc = ('按名字或任务选择专业角色，明确分工，避免重复委派。' if cn else
            'Choose a specialist by name or task and coordinate work without duplicate delegation.')
    files = {'.claude-plugin/plugin.json': json.dumps(
        {'name': PLUGIN, 'description': desc, 'version': '1.0.0',
         'author': {'name': 'subagent-roles contributors'}}, ensure_ascii=False, indent=2) + '\n'}
    guide = ("""用户点名时优先采用指定角色。简单任务直接完成。需要专业判断时，从实际可用的子代理列表选一位匹配的角色，优先使用本地同名角色，否则使用插件带前缀的名称。说明目标、输入、权限、交付物和停止条件。同一成果仅一位写入者。
Ben 设计交互，Leonardo 定义图形与配色，Florence 维护 dashboard，Fred 决定跨模块契约，Tim 实现生产前端，Marie 处理上游逻辑。已有控件够用时不追加 Tim。
里程碑或停滞时才考虑 Albert 复盘。Alan 的独立审计和 Rosalind 的独立检查需要新上下文，只传原始要求、快照与证据，不传预期结论。无法确认隔离时披露限制。
若无法派生子代理，读取下方对应的角色文件，在当前对话中应用其方法，明确说明没有启动独立代理。无法读取文件时如实说明。""" if cn else
             """Honor explicit role requests. Handle simple work directly. When expertise helps, choose one available subagent by name, preferring a local match over a plugin-prefixed duplicate. Specify goal, inputs, permissions, deliverable and stopping conditions. Assign one writer per artifact.
Ben designs interactions, Leonardo visual encodings, Florence dashboards, Fred cross-module contracts, Tim production UI and Marie upstream logic. Skip Tim when existing widgets suffice.
Consider Albert at milestones or stalls. Start Alan's audit or Rosalind's inspection in fresh context with requirements, snapshots and evidence only. Omit expected verdicts. Disclose uncertain isolation.
Without subagents, read the matching file below and use its method in the current chat. State that no independent agent ran. Report inaccessible files.""")
    entries = []
    for item in load_roles(language):
        path = Path(item['path'])
        name = path.stem.split('-')[0]
        source = path.read_text(encoding='utf-8')
        description = json.loads(re.search(r'^description: (.+)$', source, re.M)[1])
        if name == 'ada':
            description = ('设计和评测角色、技能、工作流与工具集成。' if cn else
                           'Design and evaluate roles, skills, workflows and tool integrations.')
        body = adapt(source, cn)
        if name in ('alan', 'rosalind'):
            body += ('\n只读检查。披露已有上下文对独立性的影响。\n' if cn else
                     '\nInspect read-only. Disclose context that could compromise independence.\n')
        agent = f'agents/{name}.md'
        if agent in files or not re.fullmatch('[a-z]+', name):
            raise ValueError(name)
        files[agent] = markdown(name, description, body)
        files[f'{SKILL}/references/{name}.md'] = body
        entries.append(f'- [{name}](references/{name}.md) — {item["name"]}')
    files[f'{SKILL}/SKILL.md'] = markdown('role-team', desc, guide + '\n\n' + '\n'.join(entries) + '\n')
    return files


def digest(data):
    return hashlib.sha256(data).hexdigest()


def install(files, home):
    record = home / '.subagent-roles.json'
    owned = json.loads(record.read_text(encoding='utf-8')) if record.exists() else {}
    updates = {}
    for key, content in files.items():
        if key.startswith('.claude-plugin/'):
            continue
        path = home / key
        data = content.encode()
        if path.is_symlink() or not path.resolve().is_relative_to(home.resolve()):
            raise ValueError(f'Unsafe target: {path}')
        if path.exists():
            old = path.read_bytes()
            if old == data:
                continue
            if digest(old) != owned.get(key):
                raise ValueError(f'Existing or edited file, leaving installation unchanged: {path}')
        updates[path] = data
        owned[key] = digest(data)
    home.mkdir(parents=True, exist_ok=True)
    if record.is_symlink():
        raise ValueError(record)
    updates[record] = json.dumps(owned, indent=2).encode()
    for path, data in updates.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            stream.write(data)
        os.replace(stream.name, path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=['cn', 'en'], default='cn')
    parser.add_argument('--install', action='store_true', help='Also install user agents and role-team skill')
    args = parser.parse_args()
    files = build(args.language)
    archive = ROOT / 'dist' / f'{PLUGIN}-{args.language}.zip'
    archive.parent.mkdir(exist_ok=True)
    with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as package:
        for key, content in files.items():
            package.writestr(key, content.encode())
    print(archive)
    if args.install:
        home = Path(os.environ.get('CLAUDE_CONFIG_DIR') or Path.home() / '.claude')
        install(files, home)
        print(f'Installed {args.language} roles and role-team in {home}')
