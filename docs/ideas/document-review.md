# Document review

Status: idea.

## What it does

Adds a second, deeper check beside the docs check. The script stays the
quick check for what a pattern can see. The review starts one small model
per document type, such as Haiku, and each reads every document of its type
against that type's lane and the documents' rules. It reports what breaks
them, such as a decision that tells history or a README that maps the code,
and changes nothing.

## Why it is interesting

The design wants nothing to drift unseen, and today what a pattern cannot
catch relies on an agent noticing it in passing. Rules like "never repeat
the code" or "state the present" are judgement calls a regex cannot make,
and they are the ones agents break. One reviewer per type keeps each prompt
small, with one lane to hold in mind, and a small model keeps a full review
cheap enough to run often.

## What it would touch

A new skill or command that runs the review, a prompt per document type
built from each lane, and evals with planted drift to show it finds what an
agent asked to audit with AGENTS.md alone misses. The audit eval is that
baseline today.

## Open questions

- Is it a skill, a command, or a step in finishing an entry?
- Does it run in CI, which needs an API key, or only on demand?
- One reviewer per type, or one per file for large folders?
- Does each reviewer read only its lane, or also the rule in AGENTS.md and
  the code a document could be repeating?
- How does the report sort a clear break from a judgement call, so the owner
  is not handed noise?
