---
type: llm
focus: { source: file, path: docs/adr/storage.md }
---

PASS if the file says the board is kept in IndexedDB and tells no history: no mention of localStorage as an earlier choice, of superseding, or of record numbers. FAIL if the file is missing, says localStorage is the current choice, or tells how the choice changed.
