# Document review

Status: in progress.

Builds the [document review](../ideas/document-review.md) idea as the second
procedure skill. It depends on [Finishing skill](finishing-skill.md), whose
step 7 calls it, and is bound by [Workflows](../adr/workflows.md),
[Documents](../adr/documents.md) and [Evals](../adr/evals.md).

## Where it runs

On demand, through its own pointer line in AGENTS.md, and from step 7 of
finishing a roadmap entry for the document types the branch changed. Never in
CI, where no one can answer a judgement call.

## Reviewers

One Haiku subagent per type: design, glossary, decisions, ideas, roadmap,
AGENTS.md and README. A type splits into batches only past 50,000 tokens.
Folder READMEs are not reviewed, since they hold the document scopes.

Each reviewer reads its documents, their document scope, the Documents section
of AGENTS.md, the glossary and the other types' indexes. The README reviewer
also reads AGENTS.md's Build and run. None reads the code.

## The report

Every finding quotes the rule it breaks and the text that breaks it, with a
file, a line and a proposed fix, or it is dropped. Each is labelled a break,
where the rule plainly forbids the text, or a question, where it takes
judgement. The running agent merges duplicates and lists breaks first.

On demand, findings are reported for the owner's go. At finishing, findings
in the branch's own text are fixed and listed, and findings in older text are
reported for the owner's go.

## Eval

A `document-review` case on the existing sample, which its fixture edits in
five places after copying: DESIGN.md restating a decision, a decision telling
history, a README mapping the source folders, a roadmap entry restating a
decision, and an idea a decision already settled. One decoy README line
describes what a user sees and must not be flagged. Six graders, one run in
each of two arms, with the skill and without it, about $0.30 to $0.50.

If the skill finds more and spares the decoy, the reviewers stay. If the arms
tie, the review stays a skill that runs in the main agent without subagents.
If it flags the decoy, the report rules tighten first.
