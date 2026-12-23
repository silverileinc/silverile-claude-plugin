---
description: Start development on a Silverile story or defect via the Silverile MCP server
argument-hint: [story or defect number]
---

Start development on Silverile item $ARGUMENTS (if no number was given, ask
which story/defect, or offer to fetch "my work" to pick one).

Call `get_documentation` with topic `"start-development"` first and follow the
workflow it returns exactly -- do not skip steps or improvise a different
sequence. That includes: resolving the item (`get_story_for_development` for a
story, `get_defect_for_development` for a defect), confirming scope before writing any code,
kicking off (assign/sprint/status -- each previewed and confirmed
individually), implementing on a branch, and reporting back with a remark
before proposing any status change.

If `get_story_for_development` returns a `specification` section with
`linked: true`, build from that Feature's confirmed description and behaviors
and, after the remark, call `report_implementation` (words and file names only,
never code). If it says `enabled: false` or `linked: false`, skip Specification.
