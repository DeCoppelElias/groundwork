#!/bin/sh
# The sample, whose DESIGN.md already restates the storage decision, plus four
# more planted breaks and one README line that must not be flagged.
set -e
sh "$(dirname "$0")/../_scaffold.sh"

{ printf '# Storage

Cards were first kept in a cookie, which overflowed at about fifty cards.
'; tail -n +2 docs/adr/storage.md; } > storage.tmp
mv storage.tmp docs/adr/storage.md

cat >> README.md <<'MD'

Your board is kept when you reload the page.

## Code layout

`src/board.js` holds the board state, `src/drag.js` the drag handlers and
`src/storage.js` the saving and loading.
MD

cat > docs/roadmap/drag-and-drop.md <<'MD'
# Drag and drop

Status: in progress.

Cards move between columns by dragging, within the three fixed columns: to do,
doing and done. User-defined columns were rejected, because they bring naming,
ordering and deletion problems.
MD

cat > docs/ideas/save-on-change.md <<'MD'
# Save on change

Status: idea.

## What it does

The board is saved to localStorage as one JSON value on every change.

## Why it is interesting

Nothing is lost on reload.

## What it would touch

Storage.

## Open questions

- None yet.
MD
printf -- '- [Save on change](save-on-change.md) save the board on every change.\n' >> docs/ideas/README.md

git add -A
git -c user.name=eval -c user.email=eval@example.com commit -q -m "docs: planted drift"
