---
description: Plan or enhance a Silverile project's PentaPetal map with Claude (what needs me, decisions, suggestions, make-ready pull flow)
argument-hint: [what you want to do, or a feature id to pull]
---

Plan or enhance the current Silverile project's PentaPetal map with the person: $ARGUMENTS
(if nothing was given, start with "what needs me" below).

Call `get_documentation` with topic `"plan-with-claude"` first and follow the
workflow it returns exactly -- do not skip steps or improvise a different
sequence. That includes: asking what needs the person (`get_my_specification_work`,
because Silverile cannot push into a running session), reading the map,
decisions and suggestions, proposing changes found in the code, answering a
decision or settling a suggestion only when the person says so, and the pull
flow for a feature made ready for a dev tool (`get_ready_for_dev`, then
`get_story_for_development` for each story, build, `report_implementation`,
test runs).

Every change previews first and needs the person's approval before
`confirm=true`. If a tool says `enabled: false` or `started: false`, say so and
carry on without it.
