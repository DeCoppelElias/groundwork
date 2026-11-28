# groundwork

A Claude Code plugin that gives a project a small set of documents and the
workflows around them, so an AI agent can work in it in a structured way.

After a line on what the project is, this file is the glossary and nothing
else: each word the project uses for its own concepts, defined in a sentence
or two. Name each term specifically, with two words when the second says what
kind of thing it is, so it cannot be taken for something else. It lists no
words to avoid, whatever another skill's format says. A term that gets
confused is renamed to something more specific instead. No implementation, no
decisions, no code. A general programming term does not belong here.

## Language

**Document**:
One of the files groundwork sets up or keeps in step: the design, the
glossary, a decision, an idea, a roadmap entry, AGENTS.md, or the README.

**Document scope**:
What a document covers and never covers, stated at its top.

**Document drift**:
A document that is out of date, or holds something outside its document scope.

**Decision**:
A file in `docs/adr/` that states the current choice on one decision topic and
why.

**Decision topic**:
The subject a decision covers, which is also its file name.

**Decision area**:
A group of decision topics under one heading in the decisions index.

**Idea**:
Something wanted and not decided, a feature or a bug to fix, with a status of idea or planned, and deleted once built.

**Roadmap entry**:
One step of the roadmap, a file named by its slug, with a status.

**Owner**:
The person who approves, named in AGENTS.md.

**Owner override**:
A rule of the owner's that changes or removes a groundwork rule, listed in
AGENTS.md.

**Procedure**:
Steps an agent runs at a moment it can name, such as finishing a roadmap
entry, shipped as a skill.

**Workflow**:
The rules in AGENTS.md and the procedures together.

**Document review**:
A check of the documents against their document scopes, one document type at a
time.

**Document alignment**:
Bringing a project's existing documents in line with the current groundwork,
whether they came from an older groundwork or another system.

**Grill**:
A session of questions that settles a design before it is written down.
