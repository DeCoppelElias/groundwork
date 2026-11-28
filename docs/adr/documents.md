# Documents

A project gets DESIGN.md, CONTEXT.md, `docs/adr/`, `docs/ideas/`,
`docs/roadmap/` and AGENTS.md, and each states at its top what it holds and
never holds. DESIGN.md holds vision, goals and non-goals only, under 150
lines, and links no decision, because a design that restated decisions grew
into a second, drifting copy of them.

A document holds what its reader cannot get from the code. It repeats the
code only for a reader who will not read it, such as a visitor to the
README, and only what a user sees: what the project does and how to run it.
How it is built stays in the code, because a repeat that no reader needs goes
stale with nobody noticing. The glossary uses grill-with-docs' format without
its avoid lists, with its document scope at its top.

Decisions are one file per decision topic, named by the topic and rewritten in
place when the choice changes, in mattpocock's short format with its
three-part bar: hard to reverse, surprising, a real trade-off. Numbered
records were rejected because a reader had to replay a chain of superseded
files to learn the current choice. Git keeps the history.

Roadmap entries are files named by slug, with the order only in the roadmap's
README, so inserting an entry renumbers nothing. Nothing names an entry by
number.

Ideas also hold bugs found outside the work at hand, such as review
findings a branch did not cause, so a bug needs no document of its own. A
separate bugs list was rejected as one more document for the same shape.
An idea is deleted once built, because its decision and the code then hold
it, and a kept file would only repeat them.

A decision states the choice as it stands now and why, never how the project
used to be, since a reader wants the current choice and Git keeps the rest. A
roadmap entry's implementation plan lives in a gitignored `plans/` folder and
is deleted when the entry merges, so it is working material and never a
document that drifts.

The glossary names each term specifically, with two words when the second says
what kind of thing it is, and lists no words to avoid. Avoid lists were
rejected because they grew into guesses at confusion and flagged words with
other meanings in use, while a specific term cannot be confused in the first
place.

A document the owner keeps beyond these has a line in AGENTS.md's Documents
list saying what it holds and never holds, which is its document scope. An
owner override, a rule of the owner's that changes or removes a groundwork
rule, has a line in AGENTS.md's Owner overrides section, and wins over
groundwork's text and skills, though not over the checker, which reads no
override.

The checker enforces the parts a pattern can see: links, indexes, status
lines, file names, the design's length, no code in the design or glossary, and
no avoid list in the glossary.
