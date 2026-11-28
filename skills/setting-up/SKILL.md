---
name: setting-up
description: "Sets up groundwork's documents in a project, or brings a project's existing documents in line with the current groundwork, whether they came from an older groundwork or another system. Use when asked to set up groundwork or start a project's docs, after the groundwork plugin updates, or when asked whether the documents still follow groundwork."
---

# Setting up

The templates under `${CLAUDE_PLUGIN_ROOT}/skills/setting-up/templates/` are
groundwork's text. Setting up copies them. Document alignment compares a
project with them.

## Which path

Look for `DESIGN.md`, `AGENTS.md`, `CONTEXT.md`, `docs/adr/`, `docs/ideas/`
and `docs/roadmap/`, and for any other document-like file as step 2 of
document alignment lists them, such as a `TODO.md`, a `docs/decisions/` folder
or a CLAUDE.md that holds instructions of its own. If none exists, set up a
new project. If any exists, whatever wrote it, run document alignment. Never
overwrite a file without the owner's go.

## Tokens

Gather these for both paths. In document alignment, read them from the
existing AGENTS.md and the project's files first, and ask only for a missing
one.

- `{{PROJECT}}`: the project's name, from the folder or its manifest.
- `{{ONE_LINE}}`: what it is, in one sentence. Ask; do not invent it.
- `{{OWNER}}`: who approves, from `git config user.name`. Confirm it. When
  that is empty or the folder is not a git repository, ask.
- `{{BUILD_COMMANDS}}`: the build, test and run commands, from the project's
  files (package.json scripts, pom.xml, pyproject.toml, Makefile). Show what
  you found and confirm. Write `None yet.` when there are none.
- `{{GROUNDWORK_TAG}}`: the plugin's version from
  `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`, prefixed with `v`.

Ask whether the project is on GitHub. Only then copy or update the CI
workflow.

## Setting up a new project

Copy every template to the same path in the project, filling the tokens. Skip
`.github/` unless the owner said the project is on GitHub. Two files may
already exist and are merged, never replaced. If `CLAUDE.md` exists, add
`@AGENTS.md` as its first line. If `.claude/settings.json` exists, merge the
two keys into it. Add `plans/` to `.gitignore`, creating the file if there is
none.

Then run `groundwork-docs-check` and fix what it reports. Leave the Goals,
Non-goals and Language sections for the owner to fill, and offer to grill
them with `grill-with-docs`.

Do not commit. Show the list of files written and let the owner decide.

## Document alignment

1. Read the owner's recorded preferences: the Owner overrides section of
   AGENTS.md, the Documents list lines for documents beyond groundwork's, and
   any other preference the project's files state, such as a line in
   AGENTS.md or CLAUDE.md about how to work. Leave preferences outside the
   repository alone.
2. List the document-like files: groundwork's paths, and any other markdown
   that holds a vision, decisions, ideas, plans or instructions for agents,
   such as `docs/**`, `TODO.md`, `ROADMAP.md`, a PRD or an AGENTS.md written
   for another agent. `README.md` stays where it is. Code comments and images
   are not documents.
3. First ask. Show each preference with a recommendation to keep, change or
   drop it, and the file list for the owner to confirm. Wait.
4. Compare groundwork's files with their templates by meaning: AGENTS.md,
   CLAUDE.md, `.claude/settings.json`, the CI workflow and its pin, `plans/`
   in `.gitignore`, the folder READMEs, and the tops of DESIGN.md and
   CONTEXT.md. groundwork's text that is still current goes back to the
   template's wording. Text an older template wrote is replaced, and steps the
   project wrote into an old procedure move after that procedure's pointer
   line. A missing file is written from its template. Change only
   groundwork's passages, never the whole file: every other line, such as a
   rule the project wrote about how to work, stays word for word where it
   is unless step 5 or the owner moves it.
5. Sort the other text, passage by passage:
   - groundwork covers it: move it into the document whose scope fits, such
     as a vision paragraph into DESIGN.md, a TODO item into an idea, or a
     chain of numbered decisions into one decision topic file that states
     the current choice.
   - It describes the code: ask, recommending removal, since the code says
     it. A user-facing description in the README is judged by its own line.
   - Anything else: ask, recommending keeping it, in its own file or where it
     is, with a Documents list line saying what it holds and never holds.
   An owner override or a kept preference wins over every one of these.
6. Propose removing every `_Avoid_` line in the glossary. Where a term was
   confused, propose a more specific name for it.
7. Run `groundwork-docs-check` and add what it reports, such as ideas marked
   `built`, to the proposal.
8. Second ask. Send every proposed change at once, grouped: groundwork's text,
   content moves, removals and questions, and the docs check's findings. The
   first group may take one go. Each removal and question takes its own.
   Wait.
9. After the go, apply the changes without committing. In a git repository,
   first note the branch you are on, then create `align-documents`, or
   `align-documents-2` and so on when that name is taken. Without git, apply
   them in place. Record the answers: a line in the Documents list for each
   kept document, and a line in Owner overrides for each override. Raise the
   CI pin to `{{GROUNDWORK_TAG}}`.
10. Run `groundwork-docs-check`, then `groundwork:reviewing-the-documents` on
    every type. Fix what they find in text this alignment wrote, and report
    the rest.
11. Show the owner the changed files and what each step did. Once the owner
    has seen the diff and confirms, commit on the alignment branch and merge
    it into the branch you started from, or open a pull request where the
    project works that way. Push when there is a remote. Without git, the
    owner's confirmation ends it.
