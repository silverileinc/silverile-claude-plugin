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

## Submitting to the Anthropic community marketplace

For the submission form (`platform.claude.com/plugins/submit`):

- **Link to plugin**: this repo's GitHub URL
- **Path within repository**: `plugins/silverile`
- **Plugin name**: `silverile`
- **Plugin description**: see `plugins/silverile/.claude-plugin/plugin.json`
- **Example use cases**:
  - "Start development on story 42" -> the agent pulls the story via
    `get_story_for_development`, implements the change, and reports back with
    a Silverile remark before proposing any status move.
  - "Hi Monty" -> the agent fetches and shows the user's current assigned
    Silverile work.

Validate locally before submitting:

```bash
claude plugin validate plugins/silverile
claude plugin validate .
```

See `plugins/silverile/README.md` for what the plugin actually does.
