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
