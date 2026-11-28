# AGENTS.md

A Claude Code plugin that gives a project a small set of documents and the workflows around them, so an AI agent can work in it in a structured way.

This file holds how agents work in this project and when they ask. Past its
first line, it never holds what the project is for or what it decided,
which have documents of their own.

## Documents

- `DESIGN.md` what groundwork is for. Read it before proposing a feature.
- `CONTEXT.md` the glossary. Use its words.
- `docs/adr/` the decisions, one file per decision topic. Its README maps them
  by decision area. Read the ones that bear on a change before making it.
- `docs/ideas/` what is wanted and not decided, and bugs found along the way.
  A new idea goes here without asking, in the format its README gives.
- `docs/roadmap/` the committed build order, listed in its README.
- `README.md` for people who will not read the code: what the project is,
  how to install and run it, and what it can do once built. Never how it is
  built.

Each document says at its top what it holds and never holds. When you are not
sure where something belongs, ask the owner rather than picking. Link a
decision or a roadmap entry rather than restating it.

A document the owner keeps beyond these gets a line in the list above, saying
what it holds and never holds, the way `README.md` has one.

A document holds what its reader cannot get from the code. It repeats the
code only for a reader who will not read it, and only at the level a user
sees: what the project does and how to run it, never how it is built.

`python scripts/docs_check.py .` checks links, indexes and status lines. Run it after
changing any document.

To review the documents, or when the owner asks to check them for document
drift, use `groundwork:reviewing-the-documents`.

After the groundwork plugin updates, or when the owner asks whether the
documents still follow groundwork, bring them in line with
`groundwork:setting-up`.

## Asking

Ask the owner before promoting an idea onto the roadmap, changing an accepted
decision, adding or reordering roadmap entries, and before any push, merge,
pull request or tag. Asking means giving the options with a recommendation and
waiting, not deciding and asking for confirmation afterwards.

When a document has drifted or holds something outside its document scope,
report it with the fix you propose, and change it only after the owner says
go.

A grill writes nothing to the documents until it ends. Then it sends a summary
of every choice and the changes it makes, and applies them on a branch after
the owner says go.

## Roadmap entries

A roadmap entry is built on its own branch, `entry-<slug>`. A review covers
what the branch changed, and a finding it did not cause goes into
`docs/ideas/`. Grill the details it leaves open before planning. Its
implementation plan goes in `plans/`, whatever a planning skill's default is,
and is never committed.

When a roadmap entry's code is written, or the owner asks to wrap it up,
finish it with `groundwork:finishing-a-roadmap-entry` before any general
finishing skill. Steps this project adds go after this line.

## Owner overrides

Rules of the owner's that change or remove a groundwork rule, one line each.
They win over groundwork's text and skills, and document alignment and the
document review read them first.

None yet.

## Build and run

```
python tests/test_docs_check.py     the checker's tests
python scripts/docs_check.py .      the checker on these documents
claude plugin validate .            the manifests
claude plugin eval . --scaffold --trust-plugin --allow-tools Write Edit    the evals, which cost money; ask first
```
