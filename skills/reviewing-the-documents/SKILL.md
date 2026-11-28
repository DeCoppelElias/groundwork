---
name: reviewing-the-documents
description: "Reviews the documents against their document scopes and AGENTS.md's rules, one type at a time, and reports what breaks them. Use when asked to review or check the docs, to look for document drift, or from step 7 of finishing a roadmap entry."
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
| Other documents | each file AGENTS.md's Documents list names beyond these | its line in that list |

The folder READMEs hold the scopes, so they are not reviewed.

## Steps

1. Read `reviewer.md` beside this file. It is the checklist for each type.
2. Review the types one at a time, following it.
3. Drop any finding that does not quote both a rule and the text breaking it.
   Merge findings that point at the same text.
4. Report breaks first, then questions, each with its file, line, quotes and
   proposed fix. Say which types had no findings.
5. Change nothing. A fix waits for the owner's go, unless the caller, such as
   finishing a roadmap entry, says otherwise.
