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
skills/silverile-sprint-briefing/SKILL.md  Read-only sprint and project briefing
commands/silverile-start.md    /silverile-start slash command
commands/silverile-test.md     /silverile-test slash command
commands/silverile-plan.md     /silverile-plan slash command
commands/silverile-docs.md     /silverile-docs slash command
```

## What This Plugin Does

- Adds a Silverile skill for story-aware implementation and review.
- Adds a read-only sprint briefing skill for sprint health, stalled work,
  defects, velocity, and commitment reliability.
- Resolves the signed-in user's identity from authenticated tool responses;
  never infers identity from story/defect assignees or a prior client session.
- Teaches Claude Code that "Monty" means the Silverile assistant context.
- Bundles MCP configuration for the Silverile streamable HTTP MCP server.
- Adds a `/silverile-start [story or defect number]` shortcut that triggers
  the same "start development" workflow served by the MCP server's
  `get_documentation` tool -- the workflow instructions themselves live
  server-side (single source of truth), this plugin just makes them easy to
  invoke.
- Adds a `/silverile-test [story or defect number]` shortcut with a packaged
  QA procedure. Server documentation is reference information; verification
  uses the existing checkout and reviewed test tools, with missing prerequisites
  reported as blocked. It does not install dependencies or execute fetched scripts.
  Codebase access is required to compare implementation with acceptance criteria.
- Adds a `/silverile-plan [what you want to do]` shortcut that triggers the
  "plan with Claude" workflow the same way: ask what needs the person, read the
  PentaPetal map, decisions and suggestions, propose changes, and pull a feature
  made ready for a dev tool. Silverile cannot push into a running session, so
  Claude asks "what needs me" at the start and when the person asks.
- Adds a `/silverile-docs [which document]` shortcut: Claude reads PentaPetal's
  documents brief and writes the project's documents (how to run, architecture,
  decision records, example settings files) itself. Never real values; existing
  files are left alone unless asked.
- Keeps Silverile write actions preview-first and human-approved.

## Starter Prompts

- `Hi Monty.`
- `Monty, show my Silverile work.`
- `Monty, summarize sprint health and stalled work.`
- `/silverile-start 42`
- `/silverile-test 42`
- `/silverile-plan what needs me?`
- `/silverile-docs`

## What This Plugin Does Not Do

- It does not run its own agent loop.
- It does not call Silverile REST APIs directly.
- Silverile tool definitions and reference documentation stay in `silver-mcp`.
  The plugin packages the QA execution boundaries and verification procedure;
  the sync command distributes that guidance to the other capable clients.

## MCP Server

The plugin declares the Silverile MCP server in `.mcp.json`:

```json
{
  "mcpServers": {
    "silverile": {
      "type": "http",
      "url": "https://mcp.silverile.com/mcp",
      "oauth": {
        "clientId": "silverile-mcp"
      }
    }
  }
}
```

The `oauth.clientId` is the public OAuth client name Silverile's Keycloak knows, not a secret.
There is no client secret, header or token in this file.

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
