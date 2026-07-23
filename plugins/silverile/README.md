# Silverile Claude Code Plugin

Monty for Silverile is a Claude Code plugin. It gives Claude Code Silverile-specific
workflow guidance and connects it to the hosted Silverile MCP server.

This plugin is intentionally lightweight. Silverile tools, authentication, and API
calls live in `silver-mcp`; this plugin packages the Claude Code-facing experience.

Monty is the friendly assistant/mascot name users can invoke in prompts. Silverile
remains the technical plugin and MCP server identity in settings, logs, and
authentication flows.

## Architecture

```text
Claude Code (CLI / desktop)
  -> Silverile Claude Code plugin
  -> Silverile MCP server at https://mcp.silverile.com/mcp
  -> Silverile APIs
```

## Contents

```text
.claude-plugin/plugin.json     Plugin manifest
.mcp.json                      Bundled Silverile MCP server config
skills/silverile/SKILL.md      Silverile workflow instructions for Claude Code
commands/silverile-start.md    /silverile-start slash command
commands/silverile-test.md     /silverile-test slash command
```

## What This Plugin Does

- Adds a Silverile skill for story-aware implementation and review.
- Teaches Claude Code that "Monty" means the Silverile assistant context.
- Bundles MCP configuration for the Silverile streamable HTTP MCP server.
- Adds a `/silverile-start [story or defect number]` shortcut that triggers
  the same "start development" workflow served by the MCP server's
  `get_documentation` tool -- the workflow instructions themselves live
  server-side (single source of truth), this plugin just makes them easy to
  invoke.
- Adds a `/silverile-test [story or defect number]` shortcut that triggers
  the "start testing" (QA verification) workflow the same way -- requires
  codebase access, since it checks the implementation against the item, not
  just Silverile data.
- Keeps Silverile write actions preview-first and human-approved.

## Starter Prompts

- `Hi Monty.`
- `Monty, show my Silverile work.`
- `/silverile-start 42`
- `/silverile-test 42`

## What This Plugin Does Not Do

- It does not run its own agent loop.
- It does not call Silverile REST APIs directly.
- It does not duplicate `silver-mcp` tool definitions or the workflow
  instructions served by `get_documentation` -- both stay server-side so
  every MCP client (this plugin, Codex, bare MCP connections) gets the same
  behavior without drifting out of sync.

## MCP Server

The plugin declares the Silverile MCP server in `.mcp.json`:

```json
{
  "mcpServers": {
    "silverile": {
      "type": "http",
      "url": "https://mcp.silverile.com/mcp"
    }
  }
}
```

The MCP server is responsible for auth, tool schemas, tool execution, Silverile
API calls, and per-user product context.

## Changing Credentials

Silverile API key IDs, secrets, bearer tokens, and OAuth credentials are never
stored in this plugin. They are handled by the Silverile MCP server and the
MCP client (Claude Code).

To change credentials, clear only the stored Silverile MCP credential in Claude
Code and reconnect -- do not uninstall/reinstall the plugin as the normal
credential reset path.

The Silverile MCP server exposes read-only helpers for this flow:

- `auth_status`: reports non-secret authentication status, active project,
  credential source, and a masked key ID hint.
- `change_credentials`: explains the client-side credential reset flow
  without exposing or changing secrets.
