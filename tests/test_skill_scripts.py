import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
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

    def test_install_local_list_reports_target_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            (target / "idea-to-spec").mkdir(parents=True)
            (target / "idea-to-spec" / "SKILL.md").write_text(
                "---\nname: idea-to-spec\ndescription: local\n---\n",
                encoding="utf-8",
            )

            result = run_script("scripts/install_local.py", "--target", target, "--list")

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertIn("idea-to-spec", report["installed"])
            self.assertIn("execution-quality", report["available"])

    def test_install_local_backup_and_restore(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            backup_root = Path(tmp) / "backups"
            existing = target / "idea-to-spec"
            existing.mkdir(parents=True)
            marker = existing / "SKILL.md"
            marker.write_text("custom local edit\n", encoding="utf-8")

            backup = run_script(
                "scripts/install_local.py",
                "--target",
                target,
                "--backup",
                "--backup-dir",
                backup_root,
            )

            self.assertEqual(backup.returncode, 0, backup.stdout + backup.stderr)
            backup_report = json.loads(backup.stdout)
            self.assertIn("idea-to-spec", backup_report["backed_up"])
            backup_path = Path(backup_report["backup_path"])
            self.assertTrue((backup_path / "idea-to-spec" / "SKILL.md").exists())

            marker.write_text("changed after backup\n", encoding="utf-8")
            restore = run_script(
                "scripts/install_local.py",
                "--target",
                target,
                "--restore",
                backup_path,
            )

            self.assertEqual(restore.returncode, 0, restore.stdout + restore.stderr)
            restore_report = json.loads(restore.stdout)
            self.assertIn("idea-to-spec", restore_report["restored"])
            self.assertEqual(marker.read_text(encoding="utf-8"), "custom local edit\n")

    def test_install_local_uninstall_requires_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            existing = target / "idea-to-spec"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text("local\n", encoding="utf-8")

            dry = run_script("scripts/install_local.py", "--target", target, "--uninstall")
            self.assertEqual(dry.returncode, 0, dry.stdout + dry.stderr)
            self.assertTrue(existing.exists())
            self.assertIn("idea-to-spec", json.loads(dry.stdout)["would_uninstall"])

            forced = run_script(
                "scripts/install_local.py",
                "--target",
                target,
                "--uninstall",
                "--force",
            )
            self.assertEqual(forced.returncode, 0, forced.stdout + forced.stderr)
            self.assertFalse(existing.exists())
            self.assertIn("idea-to-spec", json.loads(forced.stdout)["uninstalled"])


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


class ForwardTestRunnerTests(unittest.TestCase):
    def test_run_forward_tests_reports_repository_fixtures(self):
        result = run_script("scripts/run_forward_tests.py", "--json")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["fixture_count"], 4)
        self.assertEqual(report["issue_count"], 0)
        self.assertIn("idea-to-spec", report["fixtures"])

    def test_run_forward_tests_rejects_incomplete_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture_dir = Path(tmp)
            (fixture_dir / "bad.md").write_text(
                "# Bad\n\n## Trigger Prompts\n\n1. Do something.\n",
                encoding="utf-8",
            )

            result = run_script("scripts/run_forward_tests.py", "--json", "--fixture-dir", fixture_dir)

            self.assertNotEqual(result.returncode, 0)
            report = json.loads(result.stdout)
            self.assertIn("bad", report["fixtures"])
            self.assertGreater(report["issue_count"], 0)


class ReleaseReadyTests(unittest.TestCase):
    def test_check_release_ready_passes_for_repository(self):
        result = run_script("scripts/check_release_ready.py", "--json")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["release_ready"])

    def test_check_release_ready_fails_when_required_files_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")

            result = run_script("scripts/check_release_ready.py", "--json", "--root", root)

            self.assertNotEqual(result.returncode, 0)
            report = json.loads(result.stdout)
            self.assertFalse(report["release_ready"])
            self.assertGreater(report["issue_count"], 0)


class RegistryTests(unittest.TestCase):
    def test_registry_lists_all_skills(self):
        registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))

        names = {skill["name"] for skill in registry["skills"]}
        self.assertEqual(
            names,
            {
                "idea-to-spec",
                "execution-quality",
                "oss-project-packager",
                "skill-forge-evaluator",
            },
        )
        for skill in registry["skills"]:
            self.assertIn("validation", skill)
            self.assertIn("trigger_examples", skill)


class PackagePluginTests(unittest.TestCase):
    def test_package_plugin_creates_zip_and_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            dist = Path(tmp) / "dist"

            result = run_script("scripts/package_plugin.py", "--dist-dir", dist)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            zip_path = Path(report["zip_path"])
            checksum_path = Path(report["checksum_path"])
            self.assertTrue(zip_path.exists())
            self.assertTrue(checksum_path.exists())
            self.assertEqual(len(report["sha256"]), 64)
            with zipfile.ZipFile(zip_path) as archive:
                names = set(archive.namelist())
            self.assertIn(".codex-plugin/plugin.json", names)
            self.assertIn("README.zh-CN.md", names)
            self.assertIn("skills/idea-to-spec/SKILL.md", names)


class ProjectConfigTests(unittest.TestCase):
    def test_validate_workflow_uses_three_operating_systems(self):
        workflow = (ROOT / ".github" / "workflows" / "validate.yml").read_text(
            encoding="utf-8"
        )

        self.assertIn("ubuntu-latest", workflow)
        self.assertIn("windows-latest", workflow)
        self.assertIn("macos-latest", workflow)

    def test_dependabot_tracks_github_actions(self):
        config = (ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")

        self.assertIn('package-ecosystem: "github-actions"', config)
        self.assertIn('directory: "/"', config)
        self.assertIn('interval: "weekly"', config)

    def test_scorecard_workflow_uses_current_action_and_permissions(self):
        workflow = (ROOT / ".github" / "workflows" / "scorecard.yml").read_text(
            encoding="utf-8"
        )

        self.assertIn("ossf/scorecard-action@v2.4.3", workflow)
        self.assertIn("security-events: write", workflow)
        self.assertIn("id-token: write", workflow)

    def test_code_of_conduct_exists(self):
        text = (ROOT / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")

        self.assertIn("Contributor Covenant", text)

    def test_release_notes_config_exists(self):
        text = (ROOT / ".github" / "release.yml").read_text(encoding="utf-8")

        self.assertIn("changelog:", text)
        self.assertIn("categories:", text)


if __name__ == "__main__":
    unittest.main()
