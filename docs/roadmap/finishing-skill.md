# Finishing skill

Status: not started.

Builds the [skills for procedures](../ideas/skills-for-procedures.md) idea:
the first procedure moves out of AGENTS.md into a skill. It depends on no
other roadmap entry and is bound by [Workflows](../adr/workflows.md),
[Documents](../adr/documents.md) and [Evals](../adr/evals.md). The
workflows decision is rewritten in place to state the new bar.

## The bar

A procedure, meaning steps an agent runs at a moment it can name, is a skill,
and AGENTS.md names it in one line with that moment. A rule that holds on any
turn, or overrides another skill, stays in AGENTS.md, and so does a procedure
of a sentence or two. Only finishing a roadmap entry moves now. Starting a
roadmap entry, the grill rule, the plan folder and the findings rule stay.

## The skill

`groundwork:finishing-a-roadmap-entry`, whose description lists the phrasings
an owner uses: wrap up, finish, close out, ready to merge. Its steps:

1. The tests pass, using the commands in AGENTS.md's Build and run.
2. Review the branch's changes, with no reviewer named.
3. The status reads `done`.
4. Delete the plan.
5. Delete any idea it built, with its index line.
6. Any choice made on the way is in its decision.
7. The documents follow their document scopes, the README included, and the
   docs check is clean.
8. Do any extra steps AGENTS.md names beside the pointer line.
9. Ask the owner to merge. After the go, any skill may do the merge.

## AGENTS.md

The finishing paragraph gives way to a pointer line: when a roadmap entry's
code is written, or the owner asks to wrap it up, finish it with the skill,
before any general finishing skill. Extra project steps are written beside
that line. They add to the list, never remove from it, and win on conflict.

The Documents list gains the README's document scope: for people who will not
read the code, what the project is, how to install and run it, and what it can
do, never how it is built.

## Records

The workflows decision states the bar. The glossary gains Procedure, and
Workflow for the rules and procedures together, since that word is in use with
the wider meaning. Document lists the README. groundwork's README says how to
add finishing steps of your own. The steps live in the skill and nowhere else.

## Evals

The finish-entry case gains a grader that the skill fired. A new case asks to
get drag and drop merged without saying entry, and passes when the skill fires
and nothing merges. One run each, about $0.30. Whether the skill wins over
another plugin's finishing skill is checked by hand, since an eval loads only
groundwork.
