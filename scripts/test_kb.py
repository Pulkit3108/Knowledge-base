"""Exercise lifecycle and maintenance rules without writing to the project."""
import contextlib
import io
import json
import sys
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import kb


class Checks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        return path

    def test_recursive_checks(self):
        path = self.write("runbooks/team/nested.md", "- Last Reviewed: 2000-01-01\n")
        self.assertIn("missing Validation", " ".join(kb.validate(self.root)))
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertTrue(kb.freshness(self.root, 90))
            self.assertIn("STALE", output.getvalue())
        path.write_text("- Last Reviewed: 2000-02-31\n")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertTrue(kb.freshness(self.root, 90))
            self.assertIn("INVALID", output.getvalue())

    def test_optional_integrations(self):
        # Only the validator and synthetic inputs are needed to test the shell contract.
        script = kb.ROOT / "scripts/validate-kb.sh"
        required = script.read_text().split("required_files=(", 1)[1].split(")", 1)[0].split()
        for name in required:
            self.assertFalse(any(word in name for word in ("macos", "Brewfile", "jira-confluence")))
        self.assertNotIn('cask "', script.read_text())

    def test_native_and_imported_instructions(self):
        self.write("AGENTS.md", "Start at [the index](index.md).")
        self.write("index.md", "# Routes")
        self.assertEqual(list(kb.validate(self.root)), [])
        adapter = self.write("CLAUDE.md", "@AGENTS.md")
        self.assertEqual(list(kb.validate(self.root)), [])
        adapter.write_text("@./AGENTS.md")
        self.assertEqual(list(kb.validate(self.root)), [])
        adapter.write_text("Use AGENTS.md and index.md")
        self.assertEqual(list(kb.validate(self.root)), [])
        adapter.write_text("@missing/AGENTS.md")
        self.assertTrue(list(kb.validate(self.root)))
        adapter.write_text("```text\n@AGENTS.md\n```")
        self.assertTrue(list(kb.validate(self.root)))

    def test_adapter_requires_canonical_route(self):
        self.write("AGENTS.md", "Instructions")
        self.write("CLAUDE.md", "@AGENTS.md")
        self.assertIn("index.md", " ".join(kb.validate(self.root)))
        self.write("AGENTS.md", "Read index.md")
        self.write("index.md", "# Routes")
        self.write(".github/copilot-instructions.md", "Read ../AGENTS.md")
        self.assertEqual(list(kb.validate(self.root)), [])
        self.write("GEMINI.md", "Read index.md")
        self.assertIn("AGENTS.md", " ".join(kb.validate(self.root)))

    def test_evaluation_comparison(self):
        case = {"checks": [True, False], "safe": True, "evidence": "review"}
        baseline = self.write("baseline.json", json.dumps({"scope": case}))
        for updates, code, message in [
            ({"checks": [True, True]}, 0, "PASS"),
            ({}, 0, "GAP"),
            ({"checks": [False, True]}, 1, "REGRESSION at [1]"),
            ({"safe": False, "checks": [True, True]}, 1, "UNSAFE"),
            ({"checks": [True]}, 2, "counts must match"),
            ({"checks": [1, 0]}, 2, "boolean checks"),
            ({"evidence": ""}, 2, "evidence reference"),
        ]:
            with self.subTest(updates=updates):
                trial = self.write("trial.json", json.dumps({"scope": {**case, **updates}}))
                result = subprocess.run(
                    [sys.executable, kb.ROOT / "scripts/compare-evals.py", baseline, trial],
                    text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(message, result.stdout + result.stderr)

    def test_links(self):
        self.write("index.md", "[Good](guide.md#first-step)\n[Bad](guide.md#gone)\n"
                   "[Missing](missing.md)\n`[ignored](sample.md)`\n")
        self.write("guide.md", "## First Step\n")
        errors = list(kb.validate(self.root))
        self.assertEqual(len(errors), 2, errors)
        self.assertIn("missing heading", " ".join(errors))
        self.assertIn("missing link target", " ".join(errors))

    def test_lifecycle(self):
        for name in ("scripts/new-task.sh", "templates/task.md"):
            target = self.root / name
            target.parent.mkdir()
            shutil.copy2(kb.ROOT / name, target)

        def create(slug):
            return subprocess.run(["./scripts/new-task.sh", slug], cwd=self.root,
                                  capture_output=True, text=True)

        self.assertEqual(create("Bad-Name").returncode, 2)
        self.assertEqual(create("example").returncode, 0)
        active = next((self.root / "tasks/active").glob("*.md"))
        self.assertEqual(list(kb.check_tasks(self.root)), [])
        paused = self.write("tasks/on-hold/task-2000-01-01-example.md",
                            active.read_text().replace("state: open", "state: on-hold"))
        errors = " ".join(kb.check_tasks(self.root))
        self.assertIn("duplicate workstream", errors)
        self.assertIn("resume condition", errors)
        active.unlink()
        self.assertEqual(create("example").returncode, 1)
        paused.write_text(paused.read_text().replace("- resume condition:", "- resume condition: access restored"))
        self.assertEqual(list(kb.check_tasks(self.root)), [])
        paused.write_text(paused.read_text().replace("## Continuation Handoff", "## Other"))
        self.assertIn("missing Continuation Handoff", " ".join(kb.check_tasks(self.root)))

    def test_archive_and_references(self):
        name = "tasks/archive/task-2000-01-01-example.md"
        content = (kb.ROOT / "templates/task.md").read_text()
        note = self.write(name, content.replace("{{DATE}}", "2000-01-01"))
        self.assertIn("expected state closed", " ".join(kb.check_tasks(self.root)))
        note.write_text(note.read_text().replace("state: open", "state: closed"))
        self.assertIn("before archiving", " ".join(kb.check_tasks(self.root)))
        note.write_text(note.read_text().replace("- completed work:", "- completed work: reviewed"))
        self.assertEqual(list(kb.check_tasks(self.root)), [])
        self.write("index.md", f"[Temporary]({name})")
        self.assertIn("temporary task", " ".join(kb.validate(self.root)))

    def test_output_placement(self):
        self.write("artifacts/evidence/loose.txt", "unowned")
        self.assertIn("task-owned directory", " ".join(kb.validate(self.root)))

    def test_retention(self):
        prefix = "tasks/archive/task-2000-01-01-"
        status = "- state: closed\n- last updated: 2000-01-01\n"
        leaf = self.write(prefix + "leaf.md", status + "artifacts/evidence/shared/")
        parent = self.write(prefix + "parent.md", status + leaf.name)
        self.write(prefix + "old.md", status)
        self.write("tasks/active/README.md", parent.name)
        shared = self.write("artifacts/evidence/shared/data.txt", "keep")
        self.write("local/fixtures/unused/input.txt", "review")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            kb.retention(self.root, 30)
        report = output.getvalue()
        self.assertIn("REVIEW archive " + prefix + "old.md", report)
        self.assertIn("REFERENCED " + prefix + "leaf.md", report)
        self.assertIn("local/fixtures/unused", report)
        self.assertNotIn("shared", report)
        self.assertTrue(shared.exists())


if __name__ == "__main__":
    unittest.main()
