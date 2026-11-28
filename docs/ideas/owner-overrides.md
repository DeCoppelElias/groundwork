# Owner overrides

Status: planned, in [Document alignment](../roadmap/document-alignment.md).

## What it does

Lets an owner change any rule, document scope or template the kit ships, in a
place a plugin update leaves alone, and tells an agent how to tell such a
change from drift. Today the one case covered is extra finishing steps written
beside a pointer line in AGENTS.md, which add to the skill and win on
conflict.

## Why it is interesting

The kit's text reaches a project in two ways, and neither fits a preference.
Templates are copied once at setup, so an owner's edit to one is silently
lost from the kit's view and looks like drift to a review. Skills ship in the
plugin, so an edit to one is wiped by the next update. An owner who wants
decisions to carry a consequences section, or a README with a changelog, has
no sanctioned place for it.

The glossary check showed a third case. The sample glossary avoided `lane`,
`list` and `project` while the kit's own AGENTS.md and folder READMEs use all
three, so a project's words can collide with the kit's text in its documents.

## What it would touch

The AGENTS.md template, which might gain a section for the owner's changes,
the document review, which must read it before calling something drift, the
setting-up skill, and the documents decision.

## Open questions

- Is it one section in AGENTS.md, a file of its own, or a note in the
  document whose scope changes?
- May an owner remove a kit rule, such as the review step, or only add and
  narrow?
- When a project's glossary avoids a word the kit's text uses, does the kit
  text change, or does the owner's glossary give way?
- Does the checker read the overrides, for example a raised design length cap?
