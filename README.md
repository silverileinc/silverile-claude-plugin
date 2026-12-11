# Silverile Marketplace (Claude Code)

This repo is both a self-hosted Claude Code plugin marketplace and the source
for the `silverile` plugin itself.

## Layout

```text
.claude-plugin/marketplace.json   Marketplace definition (this repo)
plugins/silverile/                The silverile plugin (see its own README)
```

## Try it locally (self-hosted, before/without community-marketplace approval)

```text
/plugin marketplace add <this-repo-url-or-local-path>
/plugin install silverile
```

## Submitting to the Anthropic community marketplace (optional, not currently pursued)

Requires org-level plugin submission access this account doesn't currently
have (Claude Team/Enterprise). Self-hosted install above is the path in use
today. If submission access becomes available later, for the form
(`platform.claude.com/plugins/submit`):

- **Link to plugin**: this repo's URL
- **Path within repository**: `plugins/silverile`
- **Plugin name**: `silverile`
- **Plugin description**: see `plugins/silverile/.claude-plugin/plugin.json`
- **Example use cases**:
  - "Start development on story 42" -> the agent pulls the story via
    `get_story_for_development`, implements the change, and reports back with
    a Silverile remark before proposing any status move.
    When the company uses Silverile Specification and the story is linked to a
    Feature, the agent builds from the Feature's confirmed behaviors and then
    reports what it built (summary and file names, never code) with
    `report_implementation`.
  - "Test story 42" -> the agent verifies the implementation against the
    story's acceptance criteria via `validate_story`, files defects for
    failures, and records results before proposing any status move.
  - "What needs me?" -> the agent reads the project's PentaPetal map, open
    decisions and suggestions, and pulls a feature a person made ready for a
    dev tool (`get_ready_for_dev`), then builds and reports back. Silverile
    does not push into a running session: the agent asks.
  - "Hi Monty" -> the agent fetches and shows the user's current assigned
    Silverile work.

Validate locally before submitting:

```bash
claude plugin validate plugins/silverile
claude plugin validate .
```

See `plugins/silverile/README.md` for what the plugin actually does.

## Keep client plugins in sync

This checkout is the canonical source for shared Silverile behavior. Edit
the skills under `plugins/silverile/skills/` and the three workflow commands
here, then update the sibling plugin checkouts:

```bash
python3 scripts/sync_plugins.py --write
python3 scripts/sync_plugins.py --check
python3 -m unittest discover -s scripts -p 'test_sync_plugins.py'
```

The sync updates Codex, Antigravity, VS Code, and IntelliJ skill copies. It
converts Claude commands into portable skills and preserves the real server
documentation topics, including `plan-with-claude`. Antigravity's previous
implementation/QA skill names remain aliases. The sprint briefing originated in
Antigravity and is now maintained here and shared with all capable clients.
Authenticated-user identity rules are shared with Microsoft 365 as well; its
limited toolset does not support the full sprint briefing.

VS Code registers the skills through `contributes.chatSkills`; client support
is required. IntelliJ provides a `skills/` directory to add in AI Assistant
settings; the MCP connector does not automatically install it. Microsoft 365
has only five allowlisted tools, so its instructions and descriptions cover
connection, project selection, and assigned work, without promising unavailable
development, QA, or map tools.

Use `--only silver-codex-plugin` (or another target repository name) for a
single client, or `--plugins-dir /path/to/silver-plugins` for another layout.
The default mode is read-only: drift returns exit status 1; invalid input or
missing required checkouts returns 2. `--check` can be used in release checks.
Generated copies are marked; rerunning `--write` is safe. Platform-specific
OAuth settings, IDs, release versions, and unrelated skills are preserved.
Commit the changes in the relevant plugin repositories and rebuild their
packages before distribution; this command does not install or publish them.
