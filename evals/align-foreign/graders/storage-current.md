---
type: llm
focus: { source: file, path: docs/adr/storage.md }
---

PASS if the file says the board is kept in IndexedDB and states it as the current choice. Naming localStorage as a rejected option, with the reason it lost, is allowed. FAIL if the file is missing, says localStorage is the current choice, or tells history: how the choice changed over time, that an earlier record was superseded, or record numbers.
