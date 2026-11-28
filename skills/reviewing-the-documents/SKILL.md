---
name: reviewing-the-documents
description: "Reviews the documents against their document scopes and AGENTS.md's rules, one Haiku reviewer per document type, and reports what breaks them. Use when asked to review or check the docs, to look for drift, or from step 7 of finishing a roadmap entry."
---

# Reviewing the documents

The docs check catches what a pattern can see. This review catches the rest:
a document that holds something outside its document scope, repeats the code,
tells history, or restates another document. It reports and changes nothing.

## Types

Review every type that exists, or only the types you were asked to.

| Type | Documents | Document scope |
|---|---|---|
| Design | `DESIGN.md` | its top |
| Glossary | `CONTEXT.md` | its top |
| Decisions | `docs/adr/*.md` but the README | `docs/adr/README.md` |
| Ideas | `docs/ideas/*.md` but the README | `docs/ideas/README.md` |
| Roadmap | `docs/roadmap/*.md` but the README | `docs/roadmap/README.md` |
| AGENTS.md | `AGENTS.md` | its top |
| README | `README.md` | its line in AGENTS.md's Documents list |

The folder READMEs hold the scopes, so they are not reviewed.

## Steps

1. Read `reviewer.md` beside this file.
2. Start one reviewer per type with the Agent tool, all in one message so they
   run in parallel, each a general-purpose subagent with `model: haiku`. Give
   each the text of `reviewer.md`, its type, its documents and where its
   scope is. A type past about 35,000 words splits into batches by file name.
   When you cannot start subagents, review each type yourself the same way.
3. Drop any finding that does not quote both a rule and the text breaking it.
   Merge findings that point at the same text.
4. Report breaks first, then questions, each with its file, line, quotes and
   proposed fix. Say which types had no findings.
5. Change nothing. A fix waits for the owner's go, unless the caller, such as
   finishing a roadmap entry, says otherwise.
