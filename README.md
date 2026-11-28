# groundwork

A Claude Code plugin that gives a project a small set of documents and the
workflows around them, so an AI agent can work in it in a structured way.

What it sets up:

- `DESIGN.md` for the vision, goals and non-goals.
- `CONTEXT.md` for the project's glossary.
- `docs/adr/` for decisions, one file per decision topic, rewritten in place.
- `docs/ideas/` for what is wanted and not decided, bugs included.
- `docs/roadmap/` for the committed build order.
- `AGENTS.md` for how agents work in the project and when they ask, with
  `CLAUDE.md` pointing at it.
- `.claude/settings.json`, which turns the plugin on for everyone who opens
  the project.
- A GitHub Actions workflow that runs the checker, if the project is on GitHub.

A project that already has documents, from an older groundwork or another
system, is brought in line instead: Claude proposes where each piece of text
goes, what to remove and what to keep, and changes nothing before you say go.
Rules of your own that change groundwork's go in the Owner overrides section
of `AGENTS.md`. An existing `CLAUDE.md` or `.claude/settings.json` is merged
into, never replaced.

It also ships `groundwork-docs-check`, which checks that the documents link up
and stay within their rules. The rules live in `AGENTS.md`, and the
procedures are skills: `setting-up` writes the documents, and
`finishing-a-roadmap-entry` closes out a roadmap entry before it merges, and
`reviewing-the-documents` checks the documents for what the docs check cannot
see. To add steps of your own when a roadmap entry finishes, write them after
the finishing line in `AGENTS.md`.

It builds on [superpowers](https://github.com/obra/superpowers) and
[mattpocock/skills](https://github.com/mattpocock/skills).

## Install

```
claude plugin marketplace add DeCoppelElias/groundwork
claude plugin install groundwork@groundwork
```

The checker needs Python 3 on the PATH, as `python3`, `python` or, on
Windows, `py`.

groundwork works best alongside superpowers and mattpocock's skills, whose
grills it relies on:

```
claude plugin marketplace add obra/superpowers
claude plugin install superpowers@superpowers-dev
claude plugin marketplace add mattpocock/skills
claude plugin install mattpocock-skills@mattpocock
```

In a new project, ask Claude to set it up with groundwork. After updating the
plugin, ask Claude to bring the project in line with groundwork.

MIT licensed.
