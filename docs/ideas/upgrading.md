# Upgrading

Status: planned, in [Document alignment](../roadmap/document-alignment.md).

## What it does

Lets the setting-up skill bring a project in line with the current kit, from
the same templates it writes at setup. When groundwork's documents already
exist, it compares each template with its file by meaning instead of
stopping. It reports each kit rule the file lacks or contradicts, with a fix,
and keeps what the owner added, reading the tokens from the existing
AGENTS.md. After the owner's go it applies the fixes on a branch and raises
the CI pin, then runs the docs check and offers the document review, which
then judges against the new scopes. Comparing with the current kit works from
any older version, so the kit keeps no version stamp or notes per release.

## Why it is interesting

The plugin updates itself, but AGENTS.md and the folder READMEs are copied
once at setup, so a project keeps the rules it was set up with. A skill loads
from its line in AGENTS.md, so a project set up before a skill existed never
runs it. EvolutionSimulation shows all of it. Its AGENTS.md names neither
skill. It still lists the old finishing steps, which mark an idea `built`, and
the current checker reports 10 such ideas. The avoided-word check adds 494
findings, since its glossary's avoid list predates the rule that it holds only
true synonyms. CI stays green, because it pins the checker at v0.1.0.

The review cannot see this today, because it reads the project's own copies
of the rules as the scopes, so a stale scope passes. Every eval runs on a
current sample, so no case starts from an old project.

## What it would touch

The setting-up skill and its description, which would name both moments, and
an eval that starts from the sample as v0.1.1 left it. Documents from another
system and code with no documents still stop setting up, the second being
[Existing code](existing-code.md).

## Open questions

- How does setting up tell an owner's change from drift? This depends on
  [Owner overrides](owner-overrides.md).
- What tells the owner a plugin update is worth an alignment pass?
- Does the avoided-word check skip AGENTS.md, whose kit text uses words a
  project's glossary may avoid?
