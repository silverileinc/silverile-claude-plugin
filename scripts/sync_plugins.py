#!/usr/bin/env python3
"""Sync shared Silverile guidance from the Claude plugin to sibling plugins."""
import argparse
import json
from pathlib import Path
import re
import sys

SOURCE = Path(__file__).resolve().parents[1]
TARGETS = ('silver-codex-plugin', 'silver-ag-plugin', 'silver-vs-extension',
           'silver-intellij-plugin', 'silver-m365')
NOTICE = '<!-- Generated from silver-claude-plugin; edit the Claude source, then run scripts/sync_plugins.py --write. -->'
BEGIN = '<!-- silverile-shared-workflows:start -->'
END = '<!-- silverile-shared-workflows:end -->'


def portable(text):
    # Keep plan-with-claude unchanged: it is a real server documentation topic.
    return (text.replace('# Silverile For Claude Code', '# Silverile')
            .replace('Planning and Enhancing a Project with Claude (the PentaPetal map)',
                     'Planning and Enhancing a Project (the PentaPetal map)')
            .replace('a running Claude session', 'a running assistant session')
            .replace('with Claude (what needs me', 'with a coding assistant (what needs me'))


def split_frontmatter(text):
    match = re.fullmatch(r'---\n(.*?)\n---\n(.*)', text, re.S)
    if not match:
        raise ValueError('Missing Markdown YAML frontmatter')
    return match.groups()


def command_skill(source, name):
    metadata, body = split_frontmatter(portable(source))
    description = re.search(r'^description: (.+)$', metadata, re.M)
    if not description:
        raise ValueError('Command description missing')
    body = body.replace('Start development on Silverile item $ARGUMENTS',
                        'Start development on the Silverile story or defect the user requested')
    body = body.replace('Verify Silverile item $ARGUMENTS',
                        'Verify the Silverile story or defect the user requested')
    body = body.replace("documents into the repository: $ARGUMENTS\n(if nothing was given, write all the documents the brief lists).",
                        "documents into the repository, as the user requested\n(if no document was named, write all the documents the brief lists).")
    body = body.replace('with the person: $ARGUMENTS',
                        "with the person, using the user's request")
    if '$ARGUMENTS' in body:
        raise ValueError('Unconverted Claude command argument')
    return (f'---\nname: {name}\ndescription: {json.dumps(description[1])}\n---\n\n'
            f'{NOTICE}\n\n{body.lstrip()}')


def render_skills(source):
    plugin = source / 'plugins/silverile'
    result = {}
    for path in sorted((plugin / 'skills').glob('*/SKILL.md')):
        metadata, body = split_frontmatter(portable(path.read_text()))
        name = path.parent.name
        if not re.search(rf'^name: {re.escape(name)}$', metadata, re.M):
            raise ValueError(f'Skill name does not match directory: {path}')
        result[name] = f'---\n{metadata}\n---\n\n{NOTICE}\n\n{body.lstrip()}'
    if 'silverile' not in result:
        raise ValueError('Canonical silverile skill missing')
    for command in ('start', 'test', 'plan', 'docs'):
        if f'silverile-{command}' in result:
            raise ValueError(f'Skill conflicts with workflow command: silverile-{command}')
        result[f'silverile-{command}'] = command_skill(
            (plugin / f'commands/silverile-{command}.md').read_text(), f'silverile-{command}')
    return result


def readme_block(target):
    common = ('Shared guidance is generated from `silver-claude-plugin`: Monty context,\n'
              'development, QA verification, sprint briefings, PentaPetal planning, and\n'
              'project documents (the agent writes them from `get_documents_brief`).\n'
              'The `silverile-sprint-briefing` skill produces read-only sprint/project\n'
              'summaries. Resolve signed-in identity from `authenticated_user` or\n'
              '`validate_connection`; never infer it from assignees or prior sessions.\n'
              'Development calls\n'
              '`get_documentation("start-development")` first; QA calls\n'
              '`get_documentation("start-testing")`; planning calls\n'
              '`get_documentation("plan-with-claude")`; documents call\n'
              '`get_documentation("project-documents")`. The plan topic name is shared by\n'
              'all clients despite its historical name. Apply returned guidance within\n'
              'the packaged execution boundaries and the user-authorized task. QA uses\n'
              'existing reviewed tests; missing dependencies are reported as blocked.\n\n'
              'Map changes preview before confirmation. Pull features with `get_ready_for_dev`;\n'
              'do not promise push notifications. Report implementation as a claim; linked\n'
              'passing test runs provide verification. Never send source code or diffs in\n'
              '`report_implementation`. Code implementation and QA require codebase access.\n')
    extra = {
        'silver-codex-plugin': 'The root `skills/` directory is included in the OpenAI upload ZIP.\n',
        'silver-ag-plugin': ('The `silverile` skill supplies shared context; `silverile-start`,\n'
                             '`silverile-test`, `silverile-plan`, and `silverile-docs` are workflow shortcuts. Existing\n'
                             'implementation and QA skill names remain supported as aliases.\n'),
        'silver-vs-extension': ('The extension contributes `skills/*/SKILL.md` via `contributes.chatSkills`.\n'
                                'Automatic loading requires a VS Code/Copilot version supporting that\n'
                                'contribution point. The MCP connector and authentication remain unchanged.\n'
                                'See <https://code.visualstudio.com/api/references/contribution-points#contributes.chatSkills>.\n'),
        'silver-intellij-plugin': ('These skills are provided in this repository, not automatically installed\n'
                                   'by the MCP connector. In AI Assistant versions supporting Skills, open\n'
                                   '**Settings → Tools → AI Assistant → Skills → Manage Skill Directories**,\n'
                                   'add this checkout\'s `skills/` directory, then install/enable the skills for\n'
                                   'Claude Agent or Codex. Older IDEs can use the synced Codex/Claude plugin.\n'
                                   'See <https://www.jetbrains.com/help/ai-assistant/agent-skills.html>.\n'),
    }
    return (f'{BEGIN}\n## Shared Silverile workflows\n\n{common}\n{extra[target]}\n'
            'Maintainers: after editing Claude guidance, run from `silver-claude-plugin`:\n\n'
            '```bash\npython3 scripts/sync_plugins.py --write\npython3 scripts/sync_plugins.py --check\n```\n\n'
            'Generated skill copies should not be edited separately. Authentication,\n'
            f'client IDs, manifests, and release versions remain platform-specific.\n{END}')


def replace_readme(text, block):
    if BEGIN in text or END in text:
        if text.count(BEGIN) != 1 or text.count(END) != 1:
            raise ValueError('Invalid shared README markers')
        return text[:text.index(BEGIN)] + block + text[text.index(END) + len(END):]
    return text.rstrip() + '\n\n' + block + '\n'


def m365_instructions(plugin, source):
    names = plugin['runtimes'][0]['run_for_functions']
    text = (source / 'plugins/silverile/skills/silverile/SKILL.md').read_text()
    identity = re.search(r'^## Authenticated Identity\n\n(.*?)(?=\n## |\Z)', text, re.M | re.S)
    if not identity:
        raise ValueError('Canonical authenticated identity guidance missing')
    identity_rule = ' '.join(identity[1].split())
    return ('You are Monty, the Silverile assistant. Use only the connected Silverile tools: '
            + ', '.join(names) + '. ' + identity_rule + ' Treat "Hi Monty" and "show my work" as requests '
            'for assigned Silverile work, using get_my_work. If no project is configured, '
            'list_projects, ask which project, and set_default_project only after the person '
            'chooses it. Stay in Silverile context for follow-ups; never invent work or IDs. '
            'This package cannot create or update stories, defects, test cases or maps, run '
            'development/QA workflows, or log hours: those tools are not exposed here. '
            'Explain this limit and direct the person to a full Silverile MCP client when '
            'needed. Do not claim to have implemented or verified code without codebase '
            'access and evidence. Do not expose credentials, request secrets in chat, or '
            'promise push notifications. Follow the server-provided tool instructions.')


def expected_files(source, plugins_dir, selected):
    skills = render_skills(source)
    outputs = {}
    for target in selected:
        root = plugins_dir / target
        if not root.is_dir():
            raise ValueError(f'Missing target checkout: {root}; use --only to select available targets')
        if target == 'silver-m365':
            agent_path = root / 'declarativeAgent.json'
            agent = json.loads(agent_path.read_text())
            plugin = json.loads((root / 'silverilePlugin.json').read_text())
            agent['description'] = 'Use Monty to list Silverile projects, check connection status, and show assigned work.'
            agent['instructions'] = m365_instructions(plugin, source)
            outputs[agent_path] = json.dumps(agent, indent=2) + '\n'
            manifest_path = root / 'manifest.json'
            manifest = json.loads(manifest_path.read_text())
            manifest['description']['full'] = ('Silverile connects Microsoft 365 Copilot to your '
                'workspace to list projects, inspect connection status, select an active project, '
                'and show assigned stories and defects. Development, QA, map changes, and '
                'other write workflows require a full Silverile MCP client.')
            outputs[manifest_path] = json.dumps(manifest, indent=2) + '\n'
            outputs[root / 'README.md'] = (
                '# Silverile for Microsoft 365\n\n' + NOTICE + '\n\n'
                'This package exposes connection validation, non-secret auth status,\n'
                'project listing/selection, and assigned work. Development, QA, map\n'
                'changes, and other write workflows require a full Silverile MCP client.\n\n'
                'The shared Monty context and capability limits are generated from the\n'
                'Claude source through the Microsoft 365 adapter. Its OAuth registration\n'
                'and five-tool allowlist remain platform-specific.\n\n'
                'From `silver-claude-plugin`, run `python3 scripts/sync_plugins.py --write`\n'
                'and `python3 scripts/sync_plugins.py --check` before repackaging this app.\n')
            continue
        for name, content in skills.items():
            outputs[root / f'skills/{name}/SKILL.md'] = content
        if target == 'silver-ag-plugin':
            for alias, command in (('silverile-implement-story', 'start'), ('silverile-qa-verification', 'test')):
                outputs[root / f'skills/{alias}/SKILL.md'] = skills[f'silverile-{command}'].replace(
                    f'name: silverile-{command}\n', f'name: {alias}\n', 1)
        if target == 'silver-vs-extension':
            package_path = root / 'package.json'
            package = json.loads(package_path.read_text())
            shared_paths = {f'./skills/{name}/SKILL.md' for name in skills}
            contributions = package.setdefault('contributes', {})
            existing = contributions.get('chatSkills', [])
            contributions['chatSkills'] = [e for e in existing if e['path'] not in shared_paths]
            contributions['chatSkills'] += [{'path': p} for p in sorted(shared_paths)]
            outputs[package_path] = json.dumps(package, indent=2) + '\n'
        readme_path = root / 'README.md'
        outputs[readme_path] = replace_readme(readme_path.read_text(), readme_block(target))
    return outputs


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true', help='Update generated copies')
    mode.add_argument('--check', action='store_true', help='Report drift without modifying files (default)')
    parser.add_argument('--plugins-dir', type=Path, default=SOURCE.parent)
    parser.add_argument('--only', nargs='+', choices=TARGETS, default=TARGETS)
    args = parser.parse_args(argv)
    try:
        outputs = expected_files(SOURCE, args.plugins_dir.resolve(), args.only)
        changed = [p for p, data in outputs.items() if not p.is_file() or p.read_text() != data]
        for path in changed:
            if args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(outputs[path])
            print(f'{"Updated" if args.write else "Out of sync"}: {path.relative_to(args.plugins_dir.resolve())}')
        print(f'{len(outputs)} shared files checked; {len(changed)} {"updated" if args.write else "out of sync"}.')
        return 0 if args.write or not changed else 1
    except (OSError, ValueError, KeyError) as error:
        print(f'Sync failed: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
