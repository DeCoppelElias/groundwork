"""Tests for docs_check.py. Run with: python tests/test_docs_check.py"""

import importlib.util
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "docs_check", Path(__file__).resolve().parent.parent / "scripts" / "docs_check.py"
)
docs_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(docs_check)

DESIGN = """# Sample design

This file holds the vision, goals and non-goals.

## Vision

A small app.
"""

CONTEXT = """# Sample

A small app.

## Language

**Card**:
One task on the board.
_Avoid_: ticket
"""

ADR = """# Storage

Cards are kept in one JSON file, because the app is single-user.
"""

IDEA = """# Some idea

Status: idea.

## What it does

## Why it is interesting

## What it would touch

## Open questions
"""

ENTRY = """# Board

Status: not started.

Text.
"""


class DocsCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.write("DESIGN.md", DESIGN)
        self.write("CONTEXT.md", CONTEXT)
        self.write("docs/adr/storage.md", ADR)
        self.write("docs/adr/README.md", "# Decisions\n\n## Data\n\n- [Storage](storage.md) one JSON file.\n")
        self.write("docs/ideas/some-idea.md", IDEA)
        self.write("docs/ideas/README.md", "# Ideas\n\n- [Some idea](some-idea.md)\n")
        self.write("docs/roadmap/board.md", ENTRY)
        self.write("docs/roadmap/README.md", "# Roadmap\n\n1. [Board](board.md)\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def findings(self):
        return docs_check.check(self.root)

    def assertFinding(self, fragment):
        found = self.findings()
        self.assertTrue(any(fragment in f for f in found), f"no finding with {fragment!r} in {found}")

    def test_a_valid_project_is_clean(self):
        self.assertEqual(self.findings(), [])

    def test_a_broken_link_is_found(self):
        self.write("docs/ideas/some-idea.md", IDEA + "\nSee [gone](gone.md).\n")
        self.assertFinding("docs/ideas/some-idea.md:13: broken link gone.md")

    def test_a_link_inside_code_is_ignored(self):
        self.write("docs/ideas/some-idea.md", IDEA + "\n`[gone](gone.md)`\n")
        self.assertEqual(self.findings(), [])

    def test_a_missing_backticked_docs_path_is_found(self):
        self.write("CONTEXT.md", CONTEXT + "\nSee `docs/adr/gone.md`.\n")
        self.assertFinding("missing path docs/adr/gone.md")

    def test_web_links_are_not_followed(self):
        self.write("docs/ideas/some-idea.md", IDEA + "\n[site](https://example.com)\n")
        self.assertEqual(self.findings(), [])

    def test_design_over_the_cap_is_found(self):
        self.write("DESIGN.md", DESIGN + "line\n" * 150)
        self.assertFinding("DESIGN.md: 157 lines, the cap is 150")

    def test_design_linking_an_adr_is_found(self):
        self.write("DESIGN.md", DESIGN + "\nSee [storage](docs/adr/storage.md).\n")
        self.assertFinding("DESIGN.md:9: links a decision")

    def test_design_naming_an_adr_path_is_found(self):
        self.write("DESIGN.md", DESIGN + "\nSee `docs/adr/storage.md`.\n")
        self.assertFinding("DESIGN.md:9: links a decision")

    def test_design_may_name_the_adr_folder(self):
        self.write("DESIGN.md", DESIGN + "\nHow it is built lives in `docs/adr/`.\n")
        self.assertEqual(self.findings(), [])

    def test_code_in_design_is_found(self):
        self.write("DESIGN.md", DESIGN + "\n```\nx = 1\n```\n")
        self.assertFinding("DESIGN.md:9: holds a code block")

    def test_code_in_context_is_found(self):
        self.write("CONTEXT.md", CONTEXT + "\n```\nx = 1\n```\n")
        self.assertFinding("CONTEXT.md:11: holds a code block")

    def test_a_missing_design_is_found(self):
        (self.root / "DESIGN.md").unlink()
        self.assertFinding("DESIGN.md is missing")

    def test_context_is_optional(self):
        (self.root / "CONTEXT.md").unlink()
        self.assertEqual(self.findings(), [])

    def test_a_numbered_adr_is_found(self):
        self.write("docs/adr/0001-storage.md", ADR)
        self.assertFinding("docs/adr/0001-storage.md: name it by its topic")

    def test_an_unindexed_adr_is_found(self):
        self.write("docs/adr/sync.md", "# Sync\n\nText.\n")
        self.assertFinding("docs/adr/sync.md is not in docs/adr/README.md")

    def test_an_adr_without_a_title_is_found(self):
        self.write("docs/adr/storage.md", "Cards are kept in JSON.\n")
        self.assertFinding("docs/adr/storage.md:1: no title")

    def test_a_missing_adr_index_is_found(self):
        (self.root / "docs/adr/README.md").unlink()
        self.assertFinding("docs/adr/README.md is missing")

    def test_an_unknown_idea_status_is_found(self):
        self.write("docs/ideas/some-idea.md", IDEA.replace("Status: idea.", "Status: maybe."))
        self.assertFinding("docs/ideas/some-idea.md: status must start with one of")

    def test_a_built_idea_is_found_so_it_gets_deleted(self):
        self.write(
            "docs/ideas/some-idea.md",
            IDEA.replace("Status: idea.", "Status: built, [storage](../adr/storage.md)."),
        )
        self.assertFinding("docs/ideas/some-idea.md: built, so delete it and its index line")

    def test_a_planned_idea_must_link_its_entry(self):
        self.write("docs/ideas/some-idea.md", IDEA.replace("Status: idea.", "Status: planned."))
        self.assertFinding("planned but links no roadmap entry")

    def test_a_missing_idea_section_is_found(self):
        self.write("docs/ideas/some-idea.md", IDEA.replace("## Open questions\n", ""))
        self.assertFinding("missing section Open questions")

    def test_an_unindexed_idea_is_found(self):
        self.write("docs/ideas/other.md", IDEA)
        self.assertFinding("docs/ideas/other.md is not in docs/ideas/README.md")

    def test_a_numbered_entry_is_found(self):
        self.write("docs/roadmap/01-board.md", ENTRY)
        self.assertFinding("docs/roadmap/01-board.md: name it by its topic")

    def test_an_entry_without_status_is_found(self):
        self.write("docs/roadmap/board.md", "# Board\n\nText.\n")
        self.assertFinding("docs/roadmap/board.md: no status line")

    def test_an_unknown_entry_status_is_found(self):
        self.write("docs/roadmap/board.md", ENTRY.replace("not started", "soon"))
        self.assertFinding("status 'soon'")

    def test_an_unlisted_entry_is_found(self):
        self.write("docs/roadmap/sync.md", ENTRY)
        self.assertFinding("docs/roadmap/sync.md is not in docs/roadmap/README.md")

    def test_naming_an_entry_by_number_is_found(self):
        self.write("docs/ideas/some-idea.md", IDEA + "\nThis waits for entry 3.\n")
        self.assertFinding("docs/ideas/some-idea.md:13: names a roadmap entry by number")

    def test_entry_number_inside_code_is_ignored(self):
        self.write("docs/ideas/some-idea.md", IDEA + "\n`entry 3`\n")
        self.assertEqual(self.findings(), [])

    def test_an_unfilled_token_is_found(self):
        self.write("AGENTS.md", "# AGENTS.md\n\nAsk {{OWNER}} first.\n")
        self.assertFinding("AGENTS.md:3: unfilled token {{OWNER}}")

    def test_a_token_inside_code_is_ignored(self):
        self.write("AGENTS.md", "# AGENTS.md\n\nThe skill fills `{{OWNER}}`.\n")
        self.assertEqual(self.findings(), [])

    def test_an_avoided_word_is_found(self):
        self.write("docs/adr/storage.md", ADR + "\nEach ticket is one line.\n")
        self.assertFinding("docs/adr/storage.md:5: says 'ticket'; the glossary's word is Card")

    def test_an_avoided_word_is_found_whatever_its_case(self):
        self.write("AGENTS.md", "# AGENTS.md\n\nTicket order is kept.\n")
        self.assertFinding("AGENTS.md:3: says 'ticket'")

    def test_an_avoided_phrase_is_found(self):
        self.write("CONTEXT.md", CONTEXT.replace("_Avoid_: ticket", "_Avoid_: ticket, task card"))
        self.write("README.md", "# Sample\n\nAdd a task card.\n")
        self.assertFinding("README.md:3: says 'task card'")

    def test_an_avoided_word_inside_code_is_ignored(self):
        self.write("docs/adr/storage.md", ADR + "\nThe `ticket` field is legacy.\n")
        self.assertEqual(self.findings(), [])

    def test_an_avoided_word_inside_a_longer_word_is_ignored(self):
        self.write("docs/adr/storage.md", ADR + "\nTicketing is out of scope.\n")
        self.assertEqual(self.findings(), [])

    def test_a_missing_root_is_reported_as_such(self):
        missing = str(self.root / "nowhere")
        with redirect_stdout(io.StringIO()) as out:
            code = docs_check.main(["docs_check.py", missing])
        self.assertEqual(code, 2)
        self.assertIn("is not a folder", out.getvalue())


if __name__ == "__main__":
    unittest.main()
