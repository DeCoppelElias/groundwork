# groundwork

A Claude Code plugin that gives a project a small set of documents and the
workflows around them, so an AI agent can work in it in a structured way.

After a line on what the project is, this file is the glossary and nothing
else: each word the project uses for its own concepts, defined in a sentence
or two, with the words to avoid where there are any. A word to avoid is one
that would mean the same thing and nothing else here; a word with another
meaning in use gets its own entry instead. No implementation, no decisions, no
code. A general programming term does not belong here.

## Language

**Document**:
One of the files groundwork sets up or keeps in step: the design, the
glossary, a decision, an idea, a roadmap entry, AGENTS.md, or the README.
_Avoid_: doc page

**Document scope**:
What a document covers and never covers, stated at its top.
_Avoid_: lane, section rules

**Drift**:
A document that is out of date, or holds something outside its document scope.

**Decision**:
A file in `docs/adr/` that states the current choice on one topic and why.
_Avoid_: ADR number, record

**Topic**:
The subject a decision covers, which is also its file name.

**Area**:
A group of topics under one heading in the decisions index.

**Idea**:
Something wanted and not decided, a feature or a bug to fix, with a status of idea or planned, and deleted once built.
_Avoid_: proposal, backlog item

**Roadmap entry**:
One step of the roadmap, a file named by its slug, with a status.
_Avoid_: milestone, phase

**Owner**:
The person who approves, named in AGENTS.md.
_Avoid_: maintainer

**Procedure**:
Steps an agent runs at a moment it can name, such as finishing a roadmap
entry, shipped as a skill.

**Workflow**:
The rules in AGENTS.md and the procedures together.

**Document review**:
A check of the documents against their document scopes, one document type at a
time.

**Grill**:
A session of questions that settles a design before it is written down.
_Avoid_: interview
