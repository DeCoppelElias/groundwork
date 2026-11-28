# Skills for procedures

Status: planned, built by [Finishing skill](../roadmap/finishing-skill.md).

## What it does

Changes when a workflow becomes a skill. AGENTS.md keeps only the rules in
force on every turn, such as when to ask and the document scopes, plus one
line per procedure naming the skill that runs it. Procedures an agent runs
now and then, such as finishing a roadmap entry or reviewing the documents, move
into skills shipped with the plugin. Documents stay context: what the
project is, its words, its decisions and its order.

## Why it is interesting

The workflows decision makes a skill earn its place through an eval where
AGENTS.md alone fails, on the view that skills cost context and drift. For
groundwork the drift runs the other way. AGENTS.md is copied into each
project at setup and drifts there, while a skill ships in the plugin, so a
fix reaches every project, which is the design's one place to change. A
long procedure in AGENTS.md also costs context on every turn, even when no
one is running it.

The risk is a skill that never loads. Vercel's evals found agents skipped
the skill in 56% of cases, and an explicit line telling them to use it
raised the pass rate from 53% to 79%, while an index in AGENTS.md reached
100%. The pointer line in AGENTS.md is the answer to that, and an eval per
skill would check that it fires.

Sources: https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals
and https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills

## What it would touch

The workflows decision, the AGENTS.md template and its copies, new skills
such as one for finishing a roadmap entry, and evals that check each skill fires
from its pointer line.

## Open questions

Settled in a grill, and the answers are in its roadmap entry.
