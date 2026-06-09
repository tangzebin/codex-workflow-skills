import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_script(script, *args, cwd=None):
    result = subprocess.run(
        [sys.executable, str(ROOT / script), *map(str, args)],
        cwd=cwd or ROOT,
        text=True,
        capture_output=True,
    )
    return result


class SpecLintTests(unittest.TestCase):
    def test_spec_lint_rejects_vague_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "spec.md"
            spec.write_text(
                "# Spec\n\n## Requirements\n\n- Make it better.\n\n## Acceptance Criteria\n\n- Works well.\n",
                encoding="utf-8",
            )

            result = run_script("skills/idea-to-spec/scripts/spec_lint.py", spec)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing section", result.stdout.lower())
            self.assertIn("vague acceptance criterion", result.stdout.lower())

    def test_spec_lint_accepts_actionable_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "spec.md"
            spec.write_text(
                "\n".join(
                    [
                        "# Spec",
                        "## Problem",
                        "Users need a reliable workflow.",
                        "## Goals",
                        "- Convert rough ideas into scoped work.",
                        "## Non-Goals",
                        "- Do not implement code during this phase.",
                        "## Requirements",
                        "- Capture user, scope, constraints, and edge cases.",
                        "## Acceptance Criteria",
                        "- Given a rough idea, the spec lists at least three measurable requirements.",
                        "## Risks",
                        "- Missing user context may require explicit assumptions.",
                        "## Implementation Tasks",
                        "- Write tests for the spec lint behavior.",
                        "## Verification",
                        "- Run python -m unittest tests/test_skill_scripts.py.",
                    ]
                ),
                encoding="utf-8",
            )

            result = run_script("skills/idea-to-spec/scripts/spec_lint.py", spec)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class DetectProjectTests(unittest.TestCase):
    def test_detect_project_reports_node_scripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps(
                    {
                        "scripts": {
                            "test": "vitest run",
                            "build": "vite build",
                            "lint": "eslint .",
                        },
                        "dependencies": {"react": "^19.0.0"},
                    }
                ),
                encoding="utf-8",
            )
            (root / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")

            result = run_script("skills/execution-quality/scripts/detect_project.py", root)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["ecosystems"][0]["type"], "node")
            self.assertEqual(report["ecosystems"][0]["package_manager"], "pnpm")
            self.assertIn("pnpm test", report["suggested_commands"])
            self.assertIn("react", report["frameworks"])


class OssAuditTests(unittest.TestCase):
    def test_audit_repo_finds_missing_publish_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")
            (root / "package.json").write_text(
                json.dumps({"name": "demo", "version": "0.1.0"}),
                encoding="utf-8",
            )

            result = run_script("skills/oss-project-packager/scripts/audit_repo.py", root)

            self.assertEqual(result.returncode, 1)
            report = json.loads(result.stdout)
            self.assertIn("LICENSE", report["missing_files"])
            self.assertIn("repository", report["metadata_gaps"])
            self.assertIn("license", report["metadata_gaps"])


class SkillLintTests(unittest.TestCase):
    def test_lint_skill_structure_rejects_bad_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "Bad Skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: Bad Skill\ndescription: short\n---\n\n# Bad\nTODO\n",
                encoding="utf-8",
            )

            result = run_script(
                "skills/skill-forge-evaluator/scripts/lint_skill_structure.py", skill
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("invalid skill name", result.stdout.lower())
            self.assertIn("description is too short", result.stdout.lower())
            self.assertIn("placeholder", result.stdout.lower())

    def test_lint_skill_structure_accepts_complete_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "useful-skill"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: useful-skill\n"
                "description: Use when Codex needs a focused workflow for reviewing useful skills, including trigger quality, resources, validation, and forward-test scenarios.\n"
                "---\n\n"
                "# Useful Skill\n\n"
                "## Workflow\n\n"
                "Inspect the task, choose the smallest useful process, validate outputs, and report evidence.\n",
                encoding="utf-8",
            )
            (skill / "agents" / "openai.yaml").write_text(
                'interface:\n  display_name: "Useful Skill"\n  short_description: "Review useful skills."\n  default_prompt: "Use $useful-skill to review this skill."\n',
                encoding="utf-8",
            )

            result = run_script(
                "skills/skill-forge-evaluator/scripts/lint_skill_structure.py", skill
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class RepositoryValidationTests(unittest.TestCase):
    def test_validate_all_passes_for_repository(self):
        result = run_script("scripts/validate_all.py")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("validation passed", result.stdout.lower())

    def test_validate_all_strict_official_reports_missing_dependency(self):
        result = run_script("scripts/validate_all.py", "--strict-official")

        combined = (result.stdout + result.stderr).lower()
        official_validator_unavailable = (
            "pyyaml is not installed" in combined
            or "quick_validate.py not found" in combined
        )
        if official_validator_unavailable:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class InstallLocalTests(unittest.TestCase):
    def test_install_local_dry_run_lists_skills(self):
        result = run_script("scripts/install_local.py", "--dry-run")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertIn("idea-to-spec", report["skills"])
        self.assertTrue(report["dry_run"])

    def test_install_local_copies_skills_to_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"

            result = run_script("scripts/install_local.py", "--target", target)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((target / "idea-to-spec" / "SKILL.md").exists())
            self.assertTrue((target / "execution-quality" / "SKILL.md").exists())

    def test_install_local_skips_existing_skill_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            existing = target / "idea-to-spec"
            existing.mkdir(parents=True)
            marker = existing / "SKILL.md"
            marker.write_text("custom local edit\n", encoding="utf-8")

            result = run_script("scripts/install_local.py", "--target", target)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertIn("idea-to-spec", report["skipped"])
            self.assertEqual(marker.read_text(encoding="utf-8"), "custom local edit\n")
            self.assertTrue((target / "execution-quality" / "SKILL.md").exists())

    def test_install_local_force_overwrites_existing_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            existing = target / "idea-to-spec"
            existing.mkdir(parents=True)
            marker = existing / "SKILL.md"
            marker.write_text("custom local edit\n", encoding="utf-8")

            result = run_script("scripts/install_local.py", "--target", target, "--force")

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertIn("idea-to-spec", report["overwritten"])
            self.assertIn("name: idea-to-spec", marker.read_text(encoding="utf-8"))

    def test_install_local_force_reports_new_skills_as_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"

            result = run_script("scripts/install_local.py", "--target", target, "--force")

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertIn("idea-to-spec", report["installed"])
            self.assertNotIn("idea-to-spec", report["overwritten"])


class ResourceLinkTests(unittest.TestCase):
    def test_check_resource_links_fails_for_missing_resource(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "missing-resource"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\n"
                "name: missing-resource\n"
                "description: Use when Codex needs a test skill with a missing linked resource for validation.\n"
                "---\n\n"
                "# Missing Resource\n\n"
                "Read `references/missing.md` before continuing.\n",
                encoding="utf-8",
            )

            result = run_script("scripts/check_resource_links.py", skill)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing resource", result.stdout.lower())

    def test_check_resource_links_passes_for_repository_skills(self):
        for skill in (ROOT / "skills").iterdir():
            if skill.is_dir():
                result = run_script("scripts/check_resource_links.py", skill)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class PluginManifestTests(unittest.TestCase):
    def test_check_plugin_manifest_passes_for_repository(self):
        result = run_script("scripts/check_plugin_manifest.py", ROOT)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("plugin manifest passed", result.stdout.lower())

    def test_check_plugin_manifest_rejects_invalid_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".codex-plugin").mkdir()
            (root / ".codex-plugin" / "plugin.json").write_text(
                json.dumps({"name": "Bad Plugin", "version": "1"}),
                encoding="utf-8",
            )

            result = run_script("scripts/check_plugin_manifest.py", root)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("must be kebab-case", result.stdout.lower())
            self.assertIn("strict semver", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
