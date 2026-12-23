# Maintaining Silverile for Claude

The repository root is the plugin root. Claude requires the manifest at
`.claude-plugin/plugin.json`; the repository marketplace at
`.claude-plugin/marketplace.json` points to it with `source: "./"`.
The bundled connection is `.mcp.json`, with workflows under `skills/` and
`commands/`. Keep the README focused on end-user installation and use.

The source repository is https://github.com/silverileinc/silverile-claude-plugin.
Release versions belong in `.claude-plugin/plugin.json`.

## Shared maintainer tools

Sync, export, packaging scripts, and tests live outside this repository in
`../plugin-tools/` under the `silver-plugins` workspace. The Claude checkout
contains the canonical shared skill and command content. Run these commands
from this checkout:

```bash
python3 -B ../plugin-tools/sync_plugins.py --check
python3 -B ../plugin-tools/package_plugin.py
python3 -B -m unittest discover -s ../plugin-tools -p 'test_*.py'
```

After changing shared guidance, use `--write` to regenerate selected sibling
plugin copies. Review existing drift before overwriting any client-specific
changes. Authentication, manifests, and release versions stay platform-specific.
See `../plugin-tools/README.md` for the workspace layout and tool options.

## Validate and release

```bash
claude plugin validate --strict .claude-plugin/plugin.json
claude plugin validate --strict .claude-plugin/marketplace.json
```

The packaging tool writes `dist/silverile.plugin`. It includes only the manifest,
bundled connection, user README, skills, and commands. The marketplace catalog,
maintainer documentation, caches, and shared tools are excluded. Build outputs
are ignored by Git. Rebuild after release edits and test repository installation,
browser sign-in, user/project identity, and the intended workflows before publishing.

The declared license remains `UNLICENSED`. Credentials and private authentication
information do not belong in this repository. Service implementation stays in
`silver-mcp`; the plugin supplies workflow guidance and the hosted connection.
# Contributing to Silverile for Claude

## Repository and plugin layout

The distribution repository is https://github.com/silverileinc/silverile-claude-plugin.
This checkout is both one plugin and its custom marketplace. The catalog at
`.claude-plugin/marketplace.json` points to the plugin at the repository root
with `source: "./"`.

```text
.claude-plugin/plugin.json       Plugin manifest and release version
.claude-plugin/marketplace.json  Repository marketplace catalog
.mcp.json                        Bundled Silverile connection
skills/                         Shared Silverile skills
commands/                       Claude workflow commands
README.md                       End-user installation and usage
```

`README.md` is for users. Keep architecture, packaging, synchronization, and
release procedures in this file. Use real Claude plugin screenshots when
adding UI illustrations; authentication codes and account details must be masked.

## Shared maintainer tools

The sync, export, packaging scripts, and their tests live outside this plugin
repository in the sibling `../plugin-tools/` directory under `silver-plugins`.
The Claude repository contains the canonical skills and commands; the tools
operate on those files from their shared location. See `../plugin-tools/README.md`
for workspace layout and usage.

## Validate and package

```bash
claude plugin validate --strict .claude-plugin/plugin.json
claude plugin validate --strict .claude-plugin/marketplace.json
python3 -B ../plugin-tools/package_plugin.py
```

The package script writes `dist/silverile.plugin`. It includes the plugin
manifest, bundled connection, README, skills, and commands. The repository
marketplace catalog, maintainer documentation, OS files, and Python caches are
excluded. The shared maintainer scripts are outside this repository. The archive
contains the same plugin content distributed
from the Git repository; it is an optional maintainer artifact, not a second
end-user installation path.

Keep release versions in `.claude-plugin/plugin.json`. Before publishing,
validate the package and test installation from the distribution repository,
browser sign-in, authenticated identity and project selection, and the packaged
workflows in each supported client. Installing from our repository does not
mean the plugin is listed in Anthropic's official Marketplace.

The declared license is currently `UNLICENSED`; changes to that declaration
require the project's licensing decision.

## Keep client plugins in sync

This checkout is the canonical source for shared Silverile behavior. Edit
the skills under `skills/` and the four workflow commands
here, then update the sibling plugin checkouts:

```bash
python3 -B ../plugin-tools/sync_plugins.py --write
python3 -B ../plugin-tools/sync_plugins.py --check
python3 -B -m unittest discover -s ../plugin-tools -p 'test_*.py'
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
uses an allowlisted planning and work-tracking toolset; its instructions do
not promise code implementation or QA execution.

Use `--only silver-codex-plugin` (or another target repository name) for a
single client, or `--plugins-dir /path/to/silver-plugins` for another layout.
The default mode is read-only: drift returns exit status 1; invalid input or
missing required checkouts returns 2. `--check` can be used in release checks.
Generated copies are marked; rerunning `--write` is safe. Platform-specific
OAuth settings, IDs, release versions, and unrelated skills are preserved.
Commit the changes in the relevant plugin repositories and rebuild their
packages before distribution; this command does not install or publish them.

## Service boundary and credentials

```text
Claude -> Silverile plugin -> https://mcp.silverile.com/mcp -> Silverile APIs
```

The plugin supplies workflow instructions and the bundled connection. Tool
schemas, tool execution, reference documentation, and Silverile API calls live
in `silver-mcp`. Do not duplicate the service implementation in this repository.

The bundled OAuth client ID `silverile-mcp` is public configuration, not a
secret. Do not commit client secrets, bearer tokens, API keys, or user credentials.
Authentication is managed by the client and Silverile's authorization service.
Use the client's Silverile connection controls to sign out and reconnect.
