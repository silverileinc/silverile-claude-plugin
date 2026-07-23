---
description: Verify (QA-test) a Silverile story or defect via the Silverile MCP server
argument-hint: [story or defect number]
---

Verify Silverile item $ARGUMENTS (if no number was given, ask which
story/defect, or offer to fetch "my work" to pick one). This requires
codebase access -- filesystem, file-reading, or IDE tools -- to check the
implementation against the item, not just Silverile data.

Call `get_documentation` with topic `"start-testing"` first and follow the
workflow it returns exactly -- do not skip steps or improvise a different
sequence. That includes: resolving the target and confirming it's actually
ready for verification, backfilling test cases if none exist, fetching
validation data via `validate_story`, evaluating each acceptance criterion
against the codebase with cited evidence, filing defects for failures,
recording results via `record_testcase_run`, and reporting back with a
remark before proposing any status change.
