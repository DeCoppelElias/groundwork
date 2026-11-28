# Document alignment

Status: not started.

Builds the [Upgrading](../ideas/upgrading.md) and
[Owner overrides](../ideas/owner-overrides.md) ideas: the setting-up skill
brings a project's existing documents in line with the current groundwork,
whatever they came from. It depends on [Document review](document-review.md),
which it runs, and is bound by [Distribution](../adr/distribution.md),
[Documents](../adr/documents.md), [Workflows](../adr/workflows.md) and
[Evals](../adr/evals.md). The distribution decision gains how alignment
works, and the documents and workflows decisions are rewritten in place.

## When it runs

At first setup, as today, and whenever groundwork's documents or another
system's already exist. The skill keeps its name, `groundwork:setting-up`,
and its description names both moments: setting up, and bringing a project in
line after the plugin updates. The AGENTS.md template gains a line naming that
moment, as it does for the other skills. groundwork's README gains one
sentence beside the setup one, telling the owner to ask for alignment after
updating the plugin. Nothing detects an update, and groundwork keeps no version
stamp, since comparing with the current templates works from any older
version.

A project with code and no documents stays
[Existing code](../ideas/existing-code.md).

## What it looks at

1. The owner's recorded preferences: the Owner overrides section, the
   Documents list lines for kept documents, and any other preference the
   project's files hold. Preferences outside the repo are left alone.
2. groundwork's files: AGENTS.md, CLAUDE.md, the project settings, the CI
   workflow and its pin, `plans/` in `.gitignore`, the folder READMEs, and the
   tops of DESIGN.md and CONTEXT.md, each compared with its template by
   meaning. A missing one is written from the template.
3. Every document-like file, from a list the owner confirms: groundwork's
   paths and other markdown that holds a vision, decisions, ideas or plans.
4. The result, through the docs check and, once the changes are applied, the
   document review under the new scopes.

## Sorting

groundwork's text in a project is restored to the template's wording, or
replaced where it is stale. Steps the project wrote into a stale procedure
move after that procedure's pointer line.

Other text goes one of three ways. Text groundwork covers moves into the
document whose scope fits it, such as a superseded chain of numbered
decisions merged into one topic file. Text that describes the code is asked
about, with removal recommended. Other documentation is asked about, with
keeping it recommended, in its own file or where it is.

The owner's answers are written down in AGENTS.md. A kept document gets a
line in the Documents list stating what it holds and never holds, so the
document review checks it. An owner override, a rule of the owner's that
changes or removes a groundwork rule, gets one line in a new Owner overrides
section, which alignment and the document review read first. Each run shows
the existing preferences and overrides with a recommendation to keep, change
or drop each one.

## The glossary

The CONTEXT.md template and groundwork's own glossary gain a rule: name each
term specifically, with two words when the second says what kind of thing it
is. `Topic`, `Area` and `Drift` become `Decision topic`, `Decision area` and
`Document drift` in the glossary and the text that uses them, and the word
`kit` gives way to `groundwork`. New terms are `Document alignment` and
`Owner override`.

The glossary has no avoid lists, whatever another skill's format says. The
checker drops its avoided-word check and flags any `_Avoid_` line in
CONTEXT.md instead. Alignment proposes removing a project's avoid lines.

## The flow

The skill asks twice. First it shows the preferences and overrides and the
file list. Then it sends every proposed change at once, grouped as
groundwork's text, content moves, removals and questions, and the docs check's
findings. After the go it applies the changes on a branch, `align-documents`,
without committing, then runs the docs check and the document review on the
result, since before that the review would judge against the old scopes. Once
the owner has seen the diff and confirms, it commits, merges and pushes, or
skips the push when there is no remote. Tokens are read from the existing
AGENTS.md, and only a missing one is asked. A setup with no documents is
unchanged.

## Eval

Three cases, one run each and no baseline arm, about $1 to $1.50 in all.
`align-asks` starts from the sample as v0.1.1 left it, with a project step in
the old finishing list, a preference line, a `built` idea, avoid lines and
plans in `docs/plans/`. It grades that the skill fires, shows the preference
and the file list, and edits nothing. `align-applies` uses the same fixture
with the go given in the prompt, and grades the skill lines, the moved step,
the deleted idea, the removed avoid lines, the kept tokens and the kept
preference. `align-foreign` starts from another system's numbered decisions,
a `TODO.md` and a foreign AGENTS.md, and grades one topic file with no
history, the TODO items as indexed ideas, and the foreign instructions kept
in the merged AGENTS.md. Git steps are not graded, since cases have no Bash.
