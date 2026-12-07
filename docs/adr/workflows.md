# Workflows

A procedure, meaning steps an agent runs at a moment it can name, is a skill
shipped in the plugin, and AGENTS.md names it in one line with that moment.
A rule that holds on any turn, or overrides another skill, stays a line in
AGENTS.md, and so does a procedure of a sentence or two. Setting up, which
also runs document alignment after a plugin update, finishing a roadmap entry
and reviewing the documents are skills. Asking, the document scopes, the grill
rule, the plan folder, owner overrides and where review findings go are rules.

AGENTS.md is copied into a project at setup and changes only when the owner
runs document alignment, so a procedure written there drifts in every project,
while a skill updates with the plugin. A skill only works when something loads
it, and agents skip skills they are not pointed at, so the AGENTS.md line
names the moment, and an eval checks that each skill fires from it. A rule
that overrides another skill stays always loaded, because a skill that has not
loaded cannot win against one that has.

A project adds steps to a procedure after its line in AGENTS.md. They add to
the skill's steps and win where they conflict, since AGENTS.md is the owner's
and the skill is groundwork's. Removing a step, or changing any other
groundwork rule, is an owner override in AGENTS.md's Owner overrides section,
which every skill reads first. The checker reads no override, so an override
cannot lift one of its checks. The finishing skill runs before any general
finishing skill and ends at asking the owner, so another plugin's skill may do
the merge after the go. It checks that the tests pass but does not review the
code, since review belongs to building the entry and to the owner's own coding
workflow, which usually reviews as it goes.

The document review runs in the main agent, one document type at a time.
A Haiku reviewer per type was rejected: in its eval the main agent alone
found the same breaks at half the cost.

A grill writes nothing until it ends, then sends a summary and applies the
changes after the owner says go. Grilling itself uses mattpocock's
`grill-with-docs` rather than a groundwork skill.
