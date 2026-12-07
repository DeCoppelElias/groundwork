---
name: finishing-a-roadmap-entry
description: "Finishes a roadmap entry once its code is written: tests, status, plan and idea cleanup, decisions and documents, then asks the owner to merge. Use when asked to wrap up, finish or close out an entry, or when an entry branch is ready to merge."
---

# Finishing a roadmap entry

Run these on the entry's branch, `entry-<slug>`, in order. Fix what a step
turns up before moving on. AGENTS.md names the owner and the commands.

1. The tests pass, using the commands in AGENTS.md's Build and run. When you
   cannot run them, the owner's word that they pass settles it. Say in the
   summary that you did not run them yourself.
2. The entry's status reads `done`, in its file and in the roadmap's README.
3. Delete the entry's plan in `plans/`.
4. Delete each idea the entry built, with its line in the ideas README.
5. Any choice made on the way is in its decision, rewritten in place.
6. The documents follow their document scopes: run
   `groundwork:reviewing-the-documents` on the types this branch changed, the
   README included if users see a change, and fix what it finds in text this
   branch wrote. Report what it finds in older text. The docs check is clean.
7. Do the steps AGENTS.md adds after its finishing line, if any. They add to
   this list, and where they conflict with it, AGENTS.md wins. A step that
   AGENTS.md's Owner overrides section removes or changes is skipped or
   changed, and the summary says so.
8. Ask the owner to merge, with a summary of what each step did. Never merge
   or push before the owner says go. After the go, any skill may do the merge.
