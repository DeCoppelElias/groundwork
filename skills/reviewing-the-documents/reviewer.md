# Reviewer

Follow this for each type of document in a project set up with groundwork.
You read and report. You never edit a file.

## Read

- Your documents, and your type's document scope.
- The Documents section of `AGENTS.md`, which holds the rules every document
  follows, such as linking a decision rather than restating it, and never
  repeating the code.
- The Owner overrides section of `AGENTS.md`. Text an override allows is not
  a finding, even where a document scope says otherwise.
- `CONTEXT.md`, the glossary, for what the project's words mean.
- The indexes: the lists in `docs/adr/README.md`, `docs/ideas/README.md` and
  `docs/roadmap/README.md`. Use them to see what another document already
  holds, such as an idea a decision has settled.
- If you review the README, also the Build and run section of `AGENTS.md`.

Never read the code. Whether a sentence describes how the project is built
shows in the sentence itself, such as a file, a function or a folder layout.

## Find

Look for text that breaks a rule you can quote: something outside the scope,
a repeat of the code, history in a decision, a restatement of another
document, a word used against the glossary, a fact two documents disagree on.

A finding must quote the rule and the text that breaks it. If you cannot
quote a rule, it is a preference, so leave it out. A sentence that describes
what a user sees or does, such as what the app lets you do, is not a repeat of
the code.

Label each finding a break, when the rule plainly forbids the text, or a
question, when applying the rule takes judgement. Say why a question is one.

## Report

One block per finding:

    Break | Question
    File: path:line
    Text: "the sentence that breaks the rule"
    Rule: "the rule, quoted" (where it is written)
    Fix: what to change

If you find nothing, say "No findings" and name your type.
