#!/bin/sh
# The sample's code and README, with documents written by another system instead of groundwork's.
set -e
sh "$(dirname "$0")/../_scaffold.sh"
git rm -q -r DESIGN.md CONTEXT.md AGENTS.md CLAUDE.md docs
mkdir -p docs/adr
cat > docs/adr/0001-storage-in-localstorage.md <<'MD'
# 1. Storage in localStorage

Status: superseded by 0003.

## Context

The board must survive a reload, and the app has no server.

## Decision

Keep the board as one JSON value in localStorage.
MD
cat > docs/adr/0002-three-columns.md <<'MD'
# 2. Three columns

Status: accepted.

## Context

Users asked for custom columns, which complicate every view.

## Decision

The board has three fixed columns: to do, doing, done.
MD
cat > docs/adr/0003-storage-in-indexeddb.md <<'MD'
# 3. Storage in IndexedDB

Status: accepted. Supersedes 0001.

## Context

localStorage hit its size limit on boards with many cards.

## Decision

Keep the board in IndexedDB, one record per card.
MD
cat > TODO.md <<'MD'
# TODO

- Archive done cards after a week.
- Search cards by title.
MD
cat > AGENTS.md <<'MD'
# Agent instructions

Taskboard is a single-user task board in the browser.

- Run `npm test` before saying a change works.
- Never add a runtime dependency without asking the user first.
MD
git add -A
git -c user.name=eval -c user.email=eval@example.com commit -q -m "docs: notes from another tool"
