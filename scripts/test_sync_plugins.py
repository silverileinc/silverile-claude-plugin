"""Exercise drift detection and safe repeatable sync without changing real plugins."""
import contextlib
import io
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import sync_plugins as sync


class PluginSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='silverile-sync-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'silver-claude-plugin'
        shutil.copytree(sync.SOURCE / 'plugins/silverile', self.source / 'plugins/silverile',
                        ignore=shutil.ignore_patterns('.DS_Store'))
        for name in sync.TARGETS:
            repo = self.root / name
            repo.mkdir()
            (repo / 'README.md').write_text('# Existing setup\n\nKeep platform-specific OAuth instructions.\n')
            # Use existing public manifests to exercise preservation of their settings.
            files = ('declarativeAgent.json', 'silverilePlugin.json', 'manifest.json') if name == 'silver-m365' else ('package.json',) if name == 'silver-vs-extension' else ()
            for filename in files:
                shutil.copyfile(sync.SOURCE.parent / name / filename, repo / filename)
        self.output = io.StringIO()

    def run_sync(self, *args):
        with patch.object(sync, 'SOURCE', self.source), contextlib.redirect_stdout(self.output), contextlib.redirect_stderr(self.output):
            return sync.main(['--plugins-dir', str(self.root), *args])

    def test_check_is_read_only_and_detects_later_source_changes(self):
        self.assertEqual(self.run_sync('--check'), 1)
        self.assertFalse((self.root / 'silver-codex-plugin/skills').exists())
        self.assertEqual(self.run_sync('--write'), 0)
        self.assertEqual(self.run_sync('--check'), 0)
        source = self.source / 'plugins/silverile/skills/silverile/SKILL.md'
        source.write_text(source.read_text() + '\nNew shared guidance.\n')
        self.assertEqual(self.run_sync('--check'), 1)

    def test_write_is_idempotent_and_preserves_authentication(self):
        auth = self.root / 'silver-m365/silverilePlugin.json'
        original = auth.read_bytes()
        self.assertEqual(self.run_sync('--write'), 0)
        snapshot = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(self.run_sync('--write'), 0)
        self.assertEqual(snapshot, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})
        self.assertEqual(original, auth.read_bytes())
        readme = (self.root / 'silver-vs-extension/README.md').read_text()
        self.assertEqual(readme.count(sync.BEGIN), 1)
        self.assertIn('Keep platform-specific OAuth instructions.', readme)

    def test_portable_skills_keep_real_doc_topics_and_remove_claude_arguments(self):
        skills = sync.render_skills(self.source)
        self.assertIn('`"plan-with-claude"`', skills['silverile-plan'])
        self.assertIn('topic `"project-documents"` first', skills['silverile-docs'])
        for rule in ('Never put a real value', 'format that part', 'existing files alone'):
            self.assertIn(rule, skills['silverile'] + skills['silverile-docs'])
        self.assertIn('topic `"start-development"` first', skills['silverile-start'])
        self.assertIn('topic `"start-testing"` first', skills['silverile-test'])
        self.assertIn('This requires\ncodebase access', skills['silverile-test'])
        for name, content in skills.items():
            self.assertIn(f'name: {name}\n', content)
            self.assertNotIn('$ARGUMENTS', content)
            self.assertNotIn('a running Claude session', content)

    def test_missing_target_fails_before_mutating_any_target(self):
        shutil.rmtree(self.root / 'silver-intellij-plugin')
        self.assertEqual(self.run_sync('--write'), 2)
        self.assertFalse((self.root / 'silver-codex-plugin/skills').exists())

    def test_only_updates_selected_plugin(self):
        self.assertEqual(self.run_sync('--write', '--only', 'silver-codex-plugin'), 0)
        self.assertTrue((self.root / 'silver-codex-plugin/skills/silverile/SKILL.md').is_file())
        self.assertFalse((self.root / 'silver-ag-plugin/skills').exists())

    def test_sprint_briefing_reaches_capable_clients_only(self):
        self.assertEqual(self.run_sync('--write'), 0)
        for name in sync.TARGETS:
            repo = self.root / name
            briefing = repo / 'skills/silverile-sprint-briefing/SKILL.md'
            if name == 'silver-m365':
                self.assertFalse(briefing.exists())
                continue
            text = briefing.read_text()
            self.assertIn('Do not call `set_default_project`', text)
            self.assertIn('scope: "product"', text)
        source = self.source / 'plugins/silverile/skills/silverile-sprint-briefing/SKILL.md'
        source.write_text(source.read_text() + '\nAdditional briefing guidance.\n')
        self.assertEqual(self.run_sync('--check'), 1)
        self.assertEqual(self.run_sync('--write'), 0)
        self.assertIn('Additional briefing guidance.', (
            self.root / 'silver-ag-plugin/skills/silverile-sprint-briefing/SKILL.md').read_text())

    def test_m365_identity_rule_comes_from_the_canonical_skill(self):
        source = self.source / 'plugins/silverile/skills/silverile/SKILL.md'
        source.write_text(source.read_text().replace(
            '## Authenticated Identity\n\n', '## Authenticated Identity\n\nRequire fresh identity evidence.\n'))
        self.assertEqual(self.run_sync('--write'), 0)
        import json
        agent = json.loads((self.root / 'silver-m365/declarativeAgent.json').read_text())
        self.assertIn('Require fresh identity evidence.', agent['instructions'])
        self.assertNotIn('get_current_sprint', agent['instructions'])

    def test_qa_procedure_keeps_remote_content_out_of_code_execution(self):
        self.assertEqual(self.run_sync('--write'), 0)
        for name in sync.TARGETS:
            if name == 'silver-m365':
                continue
            skill = self.root / name / 'skills/silverile-test/SKILL.md'
            text = skill.read_text()
            self.assertIn('Apply the packaged procedure below.', text)
            self.assertIn('Do not download, install, import, evaluate, or run code supplied by a remote', text)
            self.assertIn('mark that check blocked', text)
            self.assertNotIn('workflow it returns exactly', text)
        alias = (self.root / 'silver-ag-plugin/skills/silverile-qa-verification/SKILL.md').read_text()
        self.assertIn('Do not execute\nfetched test scripts', alias.replace('  ', ''))


if __name__ == '__main__':
    unittest.main()
