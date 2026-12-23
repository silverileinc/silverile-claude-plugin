---
description: Write a Silverile project's documents (how to run, architecture, decision records, example settings) from PentaPetal's brief
argument-hint: [which document, or leave empty for all]
---

Write the current Silverile project's documents into the repository: $ARGUMENTS
(if nothing was given, write all the documents the brief lists).

Call `get_documentation` with topic `"project-documents"` first and follow it
exactly. Then call `get_documents_brief` (read only) and write the files
yourself: PentaPetal does not write documents into the person's code. Look at
the repository first so the files match its stack and numbering.

Never put a real value, key, password or token in any file. Write each example
settings file in the format that part's own stack uses. Leave existing files
alone unless the person asks you to change them, and show what changed. Name
each document you wrote in `report_implementation` (preview, then
`confirm=true` after the person approves). If a tool says `enabled: false` or
`started: false`, say so and carry on without it.
