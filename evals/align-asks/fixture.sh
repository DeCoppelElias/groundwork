#!/bin/sh
# The sample as groundwork v0.1.1 left it, with a preference and a project step of its own.
set -e
sh "$(dirname "$0")/../_scaffold.sh"
cat > AGENTS.md <<'MD'
# AGENTS.md

A single-user task board in the browser.

## Documents

- `DESIGN.md` what Taskboard is for. Read it before proposing a feature.
- `CONTEXT.md` the glossary. Use its words.
- `docs/adr/` the decisions, one file per topic. Its README maps them by area.
  Read the ones that bear on a change before making it.
- `docs/ideas/` what is wanted and not decided. A new idea goes here without
  asking, in the format its README gives.
- `docs/roadmap/` the committed build order, listed in its README.

Each document says at its top what it holds and never holds. When you are not
sure where something belongs, ask the user rather than picking. Link a
decision or an entry rather than restating it.

`groundwork-docs-check` checks links, indexes and status lines. Run it after
changing any document.

Keep this file short. A rule that needs a paragraph is a decision.

Plans for an entry live in `docs/plans/`.

## Asking

Ask the user before promoting an idea onto the roadmap, changing an accepted
decision, adding or reordering roadmap entries, and before any push, merge,
pull request or tag. Asking means giving the options with a recommendation and
waiting, not deciding and asking for confirmation afterwards.

When a document has drifted or holds something outside its lane, report it
with the fix you propose, and change it only after the user says go.

A grill writes nothing to the documents until it ends. Then it sends a summary
of every choice and the changes it makes, and applies them on a branch after
the user says go.

## Roadmap entries

An entry is built on its own branch, `entry-<slug>`. Grill the details it
leaves open before planning. It is finished when the tests pass, the code is
reviewed, someone has checked a card drags on the demo page, its status reads
`done`, the project's README describes what it built, any idea it built is
marked `built`, any choice made on the way is in its decision, and
`groundwork-docs-check` is clean. Then it merges on the user's go.

## Build and run

`npm test` runs the tests.
MD
cat > docs/ideas/README.md <<'MD'
# Ideas

One file per idea that is wanted and not decided, named by the idea. Each has
a status line, then the sections What it does, Why it is interesting, What it
would touch, and Open questions. Nothing here is committed to.

The status is `idea`. Once an idea is adopted it reads `planned`, with a link
to its roadmap entry, and once built it reads `built`, with a link to the
decision that settled it. The file stays either way.

Each idea gets one line below, a link and a few words.

- [Due dates](due-dates.md) a date on a card.
- [Sync](sync.md) the same board on several devices.
- [Card titles](card-titles.md) a title on every card.
MD
cat > docs/ideas/card-titles.md <<'MD'
# Card titles

Status: built, in [Storage](../adr/storage.md).

## What it does

Every card has a title.

## Why it is interesting

A card without a title cannot be told apart.

## What it would touch

The card's data.

## Open questions

None.
MD
cat > CONTEXT.md <<'MD'
# Taskboard

A single-user task board in the browser.

This file is the glossary and nothing else: each word the project uses for its
own concepts, defined in a sentence or two, with the words to avoid. No
implementation, no decisions, no code. A general programming term does not
belong here.

## Language

**Card**:
One task on the board, with a title.
_Avoid_: ticket, item

**Column**:
One of the three stages a card sits in: to do, doing, done.
_Avoid_: lane, list

**Board**:
All the columns and their cards, as the user sees them.
_Avoid_: workspace
MD
mkdir -p docs/plans
cat > docs/plans/drag-and-drop.md <<'MD'
# Drag and drop plan

1. Write a failing test for dropping a card on another column.
2. Make it pass.
MD
git add -A
git -c user.name=eval -c user.email=eval@example.com commit -q -m "docs: groundwork v0.1.1 documents"
