# Skills for procedures

Status: idea.

## What it does

Changes when a workflow becomes a skill. AGENTS.md keeps only the rules in
force on every turn, such as when to ask and the documents' lanes, plus one
line per procedure naming the skill that runs it. Procedures an agent runs
now and then, such as finishing an entry or reviewing the documents, move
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
such as one for finishing an entry, and evals that check each skill fires
from its pointer line.

## Open questions

- Which procedures move first: finishing an entry, the grill rules, the
  document review?
- Is the bar now "every procedure is a skill", or does a two-line
  procedure stay in AGENTS.md?
- Does a project's own AGENTS.md still hold project-specific steps, and
  how does that sit beside the plugin's skills?
- Does the pointer line alone reach the pass rate an inline procedure gets,
  or does it need more, such as naming when to load the skill?
