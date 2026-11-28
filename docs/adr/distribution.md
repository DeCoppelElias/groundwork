# Distribution

groundwork is a Claude Code plugin in its own marketplace, plus a
`setting-up` skill that writes a project's documents. A template
repository was rejected because a fix would never reach projects made from it,
and synced copies were rejected because every project would carry a copy to
update. The plugin keeps skills and the checker in one place.

The templates are copied into a project, so a project keeps the text it was
set up with until document alignment brings it in line. Setting-up compares
each document with the current templates by meaning, which works from any
older version, so groundwork keeps no version stamp in a project and no notes
per release. The same path takes documents from another system, since moving
them onto groundwork is the same sorting with more mapping. Nothing detects a
plugin update: the owner asks for alignment, prompted by the README and the
AGENTS.md line.

The checker is on the agent's PATH through the plugin's `bin/`, with an sh
launcher for Bash and a `.cmd` launcher because PowerShell cannot run the sh
one. A project's CI fetches the checker at a pinned tag instead, since CI has
no plugins.

groundwork declares no plugin dependencies, and the README recommends
superpowers and mattpocock's skills instead. An eval run loads only the plugin
under test, and a plugin whose dependencies are missing does not load, so
declared dependencies would leave groundwork untestable. It calls none of
their skills, so nothing breaks without them.
