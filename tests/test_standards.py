from __future__ import annotations

from pathlib import Path
import re
import tempfile
import unittest

from tooling.catalog import load_catalog
from tooling.composer import compose, load_manifest
from tooling.renderer import render_plan

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestEngineeringStandards(unittest.TestCase):
    def test_catalog_is_valid(self) -> None:
        catalog, errors = load_catalog(REPO_ROOT)
        self.assertEqual(errors, [], f"Unexpected catalog errors: {errors}")
        self.assertGreaterEqual(len(catalog.standards), 7)
        self.assertIn("UNI-001", catalog.standards)

    def test_universal_standards_are_technology_agnostic(self) -> None:
        catalog, errors = load_catalog(REPO_ROOT)
        self.assertEqual(errors, [])
        forbidden_tokens = ("rust", "axum", "sqlx", "postgresql", "redis", "react", "authentik", "onvo", "uiarc")
        for std in catalog.standards.values():
            if std.category != "universal":
                continue
            combined = f"{std.title}\n{std.summary}\n{std.body}".lower()
            for token in forbidden_tokens:
                self.assertIsNone(
                    re.search(rf"\b{re.escape(token)}\b", combined),
                    f"Universal standard {std.id} should not mention technology '{token}'",
                )

    def test_unknown_technology_works_without_profiles_or_core_changes(self) -> None:
        catalog, errors = load_catalog(REPO_ROOT)
        self.assertEqual(errors, [])
        manifest = load_manifest(REPO_ROOT / "examples/unknown-tech-project/standards.yaml")
        plan = compose(catalog, manifest)

        ids = {s.id for s in plan.standards}
        # Universal baseline + api/observability only; irrelevant capabilities must NOT be included
        self.assertIn("UNI-001", ids)
        self.assertIn("ENG-API-001", ids)
        self.assertNotIn("ENG-PAY-001", ids)
        self.assertNotIn("ENG-SEC-001", ids)
        self.assertNotIn("ARC-001", ids)
        self.assertEqual(plan.technology_guides, ())

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            render_plan(plan, out)
            agents_md = (out / "AGENTS.md").read_text(encoding="utf-8")
            claude_md = (out / "CLAUDE.md").read_text(encoding="utf-8")
            gemini_md = (out / "GEMINI.md").read_text(encoding="utf-8")

            self.assertIn("elixir", agents_md)
            self.assertIn("phoenix", agents_md)
            self.assertIn("project-rules.md", agents_md)
            self.assertIn(".engineering-standards/standards/ENG-API-001.md", agents_md)
            self.assertIn("Claude Code entrypoint", claude_md)
            self.assertIn("Gemini CLI entrypoint", gemini_md)
            self.assertTrue((out / ".engineering-standards/standards/UNI-001.md").exists())
            self.assertFalse((out / ".engineering-standards/standards/ENG-PAY-001.md").exists())

    def test_reproducible_render_is_byte_identical(self) -> None:
        catalog, _ = load_catalog(REPO_ROOT)
        manifest = load_manifest(REPO_ROOT / "examples/fullstack-project/standards.yaml")
        plan = compose(catalog, manifest)

        with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
            out1, out2 = Path(tmp1), Path(tmp2)
            render_plan(plan, out1)
            render_plan(plan, out2)

            files1 = sorted(p.relative_to(out1) for p in out1.rglob("*") if p.is_file())
            files2 = sorted(p.relative_to(out2) for p in out2.rglob("*") if p.is_file())
            self.assertEqual(files1, files2)
            for rel in files1:
                self.assertEqual(
                    (out1 / rel).read_bytes(),
                    (out2 / rel).read_bytes(),
                    f"Non-deterministic output in {rel}",
                )

    def test_exclusions_and_dependency_resolution(self) -> None:
        catalog, _ = load_catalog(REPO_ROOT)
        manifest = load_manifest(REPO_ROOT / "examples/fullstack-project/standards.yaml")
        plan = compose(catalog, manifest)

        ids = {s.id for s in plan.standards}
        self.assertIn("ENG-PAY-001", ids)
        self.assertIn("ENG-DATA-001", ids)
        self.assertIn("ARC-001", ids)
        self.assertNotIn("ENG-UX-001", ids)
        self.assertNotIn("ENG-UI-001", ids)

    def test_personal_profiles_compose_uiarc_and_ai_workflow(self) -> None:
        catalog, errors = load_catalog(REPO_ROOT)
        self.assertEqual(errors, [])
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = Path(tmp) / "standards.yaml"
            manifest_path.write_text(
                "project:\n  name: personal-app\nprofiles:\n  - personal-default\n  - personal-ui\n",
                encoding="utf-8",
            )
            manifest = load_manifest(manifest_path)
            plan = compose(catalog, manifest)
            ids = {s.id for s in plan.standards}
            self.assertIn("UNI-001", ids)
            self.assertIn("ENG-TOOL-001", ids)
            self.assertIn("ENG-UI-001", ids)
            self.assertIn("ENG-UX-001", ids)
            self.assertNotIn("ENG-PAY-001", ids)

    def test_security_baseline_profile_includes_all_security_standards(self) -> None:
        catalog, errors = load_catalog(REPO_ROOT)
        self.assertEqual(errors, [])
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = Path(tmp) / "standards.yaml"
            manifest_path.write_text(
                "project:\n  name: secure-app\nprofiles:\n  - security-baseline\n",
                encoding="utf-8",
            )
            manifest = load_manifest(manifest_path)
            plan = compose(catalog, manifest)
            ids = {s.id for s in plan.standards}
            for expected in ("ENG-SEC-001", "ENG-SEC-002", "ENG-SEC-003", "ENG-SEC-004", "ENG-SEC-005", "ENG-API-001"):
                self.assertIn(expected, ids)

    def test_invalid_metadata_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "VERSION").write_text("0.1.0\n", encoding="utf-8")
            bad_dir = root / "standards/universal"
            bad_dir.mkdir(parents=True)
            (bad_dir / "bad.md").write_text(
                "---\nid: BAD-1\ntitle: Missing fields\ncategory: engineering\nstatus: bogus\nnormativity: required\nscope: x\napplies_when: x\nsummary: x\n---\n\n## Rule\nOnly rule.\n",
                encoding="utf-8",
            )
            _, errors = load_catalog(root)
            self.assertTrue(any("invalid status" in e for e in errors))
            self.assertTrue(any("does not match directory" in e for e in errors))
            self.assertTrue(any("missing required Markdown sections" in e for e in errors))

    def test_exclusion_without_reason_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            manifest_path = Path(tmp) / "standards.yaml"
            manifest_path.write_text(
                "project:\n  name: demo\nexclusions:\n  - id: UNI-001\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_manifest(manifest_path)

    def test_conflict_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "VERSION").write_text("0.1.0\n", encoding="utf-8")
            arch_dir = root / "standards/architecture"
            arch_dir.mkdir(parents=True)
            for sid, conflict in (("ARC-A", "ARC-B"), ("ARC-B", "ARC-A")):
                (arch_dir / f"{sid}.md").write_text(
                    f"---\nid: {sid}\ntitle: {sid}\ncategory: architecture\nstatus: active\n"
                    f"normativity: optional\nscope: test\napplies_when: test\nsummary: test\n"
                    f"conflicts_with:\n  - {conflict}\n---\n\n## Rule\nx\n\n## Rationale\nx\n\n## Verification\nx\n",
                    encoding="utf-8",
                )
            catalog, errors = load_catalog(root)
            self.assertEqual(errors, [])
            manifest_path = root / "standards.yaml"
            manifest_path.write_text(
                "project:\n  name: conflict-demo\ninclude_universal: false\nstandards:\n  - ARC-A\n  - ARC-B\n",
                encoding="utf-8",
            )
            manifest = load_manifest(manifest_path)
            with self.assertRaisesRegex(ValueError, "conflict"):
                compose(catalog, manifest)


if __name__ == "__main__":
    unittest.main()
