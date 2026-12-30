import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import compare, install, metrics, package, prompt


class Workspace(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=ROOT, prefix="dự án ")
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)

    def test_layout(self):
        hosts = {"antigravity": ".agents", "codex": ".agents", "gemini": ".agents",
                 "opencode": ".agents", "claude": ".claude", "copilot": ".github"}
        self.assertEqual(install.TARGETS, hosts)
        for name, folder in hosts.items():
            with self.subTest(host=name):
                project = self.project / name
                project.mkdir()
                command = [sys.executable, "-B", str(ROOT / "tools/install.py"),
                           name, "--project", str(project)]
                check = lambda args: subprocess.check_output(args, cwd=self.project)
                self.assertTrue(check(command).startswith(b"preview "))
                self.assertFalse(list(project.iterdir()))
                self.assertTrue(check(command + ["--apply"]).startswith(b"created "))
                target = project / folder / "skills" / "d-poiesis"
                files = {p.relative_to(target).as_posix(): p.read_bytes()
                         for p in target.rglob("*") if p.is_file()}
                self.assertEqual(files, install.payload())
                self.assertTrue(check(command + ["--apply"]).startswith(b"identical "))

    def test_neighbors_and_shared_path(self):
        paths = [self.project / p for p in ["AGENTS.md", ".agents/skills/other/SKILL.md",
                 "CLAUDE.md", "GEMINI.md", ".github/workflows/ci.yml", ".codex/config.toml",
                 "opencode.jsonc", ".agents/skills.json", ".github/copilot-instructions.md"]]
        for file in paths:
            file.parent.mkdir(exist_ok=True, parents=True)
            file.write_bytes(b"preserve")
        for host in install.TARGETS:
            install.install(self.project, host, True)
        self.assertEqual(len(list(self.project.glob("*/skills/d-poiesis"))), 3)
        self.assertTrue(all(p.read_bytes() == b"preserve" for p in paths))

    def test_refuse_file(self):
        path = self.project / ".agents/skills/d-poiesis"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"user")
        with self.assertRaisesRegex(FileExistsError, "directory"):
            install.install(self.project, "codex", True)
        self.assertEqual(path.read_bytes(), b"user")

    def _assert_cli_conflict(self, root, blocker, *details):
        def snapshot():
            entries = {}
            for p in self.project.rglob("*"):
                info = p.lstat()
                if p.is_symlink():
                    value = p.readlink()
                elif p.is_file():
                    value = p.read_bytes()
                else:
                    value = None
                entries[p] = (info.st_mode, info.st_ino, info.st_mtime_ns, value)
            return entries

        before = snapshot()
        for flags in ([], ["--apply"]):
            with self.subTest(flags=flags):
                command = [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools/install.py"),
                           "codex", "--project", str(root), *flags]
                result = subprocess.run(command, capture_output=True, encoding="utf-8")
                self.assertEqual(snapshot(), before)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertIn(str(blocker), result.stderr)
                for detail in details:
                    self.assertIn(detail, result.stderr)
                self.assertNotIn("Errno", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_cli_file_conflicts(self):
        for name in (".agents", ".agents/skills", ".agents/skills/d-poiesis"):
            with self.subTest(path=name):
                root = self.project / Path(name).name
                blocker = root / name
                blocker.parent.mkdir(parents=True)
                blocker.write_bytes(b"user data")
                (root / "keep").write_bytes(b"neighbor")
                self._assert_cli_conflict(root, blocker, "directory", "found a file", "rename")

    def test_cli_link_conflicts(self):
        actual = self.project / "other"
        actual.mkdir()
        (actual / "keep").write_bytes(b"user data")
        for dest in (actual, self.project / "missing"):
            for name in (".agents", ".agents/skills", ".agents/skills/d-poiesis"):
                with self.subTest(path=name, destination=dest.name):
                    root = self.project / ("links-" + dest.name) / Path(name).name
                    blocker = root / name
                    blocker.parent.mkdir(parents=True)
                    try:
                        blocker.symlink_to(dest, target_is_directory=True)
                    except (NotImplementedError, OSError) as error:
                        self.skipTest(str(error))
                    self._assert_cli_conflict(root, blocker, "Link or reparse point")

    def test_modified_missing_extra(self):
        for kind in ("modified", "missing", "extra"):
            root = self.project / kind
            root.mkdir()
            target = install.install(root, "claude", True)[1]
            if kind == "missing":
                (target / "SKILL.md").unlink()
            else:
                (target / ("SKILL.md" if kind == "modified" else "notes")).write_bytes(b"user")
            def snapshot():
                return {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
            before = snapshot()
            for apply in (False, True):
                with self.assertRaises(FileExistsError):
                    install.install(root, "claude", apply)
                self.assertEqual(before, snapshot())

    def test_link_refused(self):
        actual = self.project / "other"
        actual.mkdir()
        try:
            (self.project / ".agents").symlink_to(actual, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        with self.assertRaises(ValueError):
            install.install(self.project, "gemini", True)
        self.assertFalse(list(actual.iterdir()))

    def test_bad_root(self):
        for path in [self.project / "absent", self.project / ".."]:
            with self.assertRaises(ValueError):
                install.install(path, "claude", True)

    def test_rollback_mid_copy(self):
        original = Path.open
        sentinel = self.project / ".agents/keep"
        sentinel.parent.mkdir()
        sentinel.write_bytes(b"user")
        def fail(path, mode="r", *args, **kwargs):
            if mode == "xb" and path.name == "moves.md":
                raise OSError("simulated full disk")
            return original(path, mode, *args, **kwargs)
        with patch.object(Path, "open", fail):
            with self.assertRaisesRegex(OSError, "full disk"):
                install.install(self.project, "codex", True)
        self.assertEqual(list(sentinel.parent.iterdir()), [sentinel])
        self.assertEqual(sentinel.read_bytes(), b"user")

    def test_distribution(self):
        first, second = self.project / "a", self.project / "b"
        self.assertEqual(package.build(first), package.build(second))
        with self.assertRaises(FileExistsError):
            package.build(first)
        for row in (first / "SHA256SUMS").read_text().splitlines():
            sha, name = row.split()
            self.assertEqual(sha, hashlib.sha256((first / name).read_bytes()).hexdigest())
            with ZipFile(first / name) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(len(z.namelist()), len(set(z.namelist())))
                for p in z.namelist():
                    self.assertNotIn("..", Path(p).parts)
                    self.assertFalse(Path(p).is_absolute())
                    self.assertNotIn("phieu-cham", p)
                    self.assertNotIn(b"/var/lib/", z.read(p) if not p.endswith("test_release.py") else b"")
                if name == package.SKILL_ZIP:
                    self.assertEqual({p.removeprefix("d-poiesis/"): z.read(p)
                                      for p in z.namelist()}, install.payload())
                else:
                    self.assertEqual(len(z.namelist()), len(package.EXTRAS)+len(install.FILES))
                    for p in z.namelist():
                        self.assertEqual(z.read(p), (ROOT / p.removeprefix("d-poiesis-skill/")).read_bytes())


class Format(unittest.TestCase):
    def test_manifest(self):
        data = install.payload()
        top, meta, body = data["SKILL.md"].decode().split("---\n", 2)
        self.assertEqual(top, "")
        fields = dict(line.split(": ", 1) for line in meta.splitlines())
        self.assertEqual(set(fields), {"name", "description"})
        self.assertEqual(fields["name"], install.SOURCE.name)
        self.assertTrue(0 < len(json.loads(fields["description"])) <= 1024)
        self.assertLess(len(body.encode()), 24000)
        self.assertEqual(set(re.findall(r"\]\((references/[^)]+)\)", body)),
                         {p for p in data if p.startswith("references/")})
        self.assertIn(b"$d-poiesis", data["agents/openai.yaml"])

    def test_links(self):
        for f in [ROOT / "README.md", *[ROOT / p for p in package.EXTRAS
                                      if p.endswith(".md")], *install.SOURCE.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", f.read_text(encoding="utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((f.parent / link).is_file(), link)

    def test_input_integrity(self):
        prompts = prompt.prompts()
        self.assertEqual(len(prompts), 66)
        self.assertEqual(len(set(prompts.values())), 66)
        self.assertEqual(sum(p.startswith("NC") for p in prompts), 6)
        self.assertEqual(sum(p.startswith("S") for p in prompts), 6)
        self.assertEqual(sum(p.startswith("P") for p in prompts), 36)
        self.assertEqual(hashlib.sha256((prompt.DATA / "de-bai.jsonl").read_bytes()).hexdigest(),
                         "5d8b436f3627eb108d1b8d3bb370f4a4e6da4eb5498f50acb64bb9229b87f18f")

    def test_no_branch_or_case_leak(self):
        for key, value in prompt.prompts().items():
            self.assertEqual(prompt.render(value, "B0"), value)
            for arm in ("B1", "M", "T"):
                text = prompt.render(value, arm)
                self.assertTrue(text.endswith("\n\n"+value))
                self.assertNotIn(key, text[:-len(value)])
        with self.assertRaises(ValueError):
            prompt.render("task", "unknown")
        actual = subprocess.check_output([sys.executable, "-B", str(ROOT / "tools/prompt.py"), "KD03"])
        self.assertEqual(actual, prompt.prompts()["KD03"].encode())


class Calculations(unittest.TestCase):
    def test_partial(self):
        stats = metrics.clusters(["a", "a", "b", None])
        self.assertAlmostEqual(stats["effective"], 1.8)
        self.assertAlmostEqual(stats["coverage"], 1.35)
        self.assertEqual(stats["eligible_pairs"], 3)
        self.assertEqual(stats["total_pairs"], 6)

    def test_absent(self):
        self.assertIsNone(metrics.clusters([None]*4)["effective"])
        self.assertEqual(metrics.clusters([None]*4)["coverage"], 0)
        self.assertIsNone(metrics.clusters(["a", None])["repeat"])
        for value in ([], [False], [""], {}):
            with self.assertRaises(ValueError):
                metrics.clusters(value)

    def test_repeat(self):
        self.assertAlmostEqual(metrics.clusters(list("aaabc"))["repeat"], .3)
        self.assertEqual(metrics.clusters(list("abcd"))["effective"], 4)
        self.assertEqual(metrics.clusters(list("aaaa"))["effective"], 1)

    def fake(self):
        # Invented labels for arithmetic only. These are not task answers.
        return {f"P{i}-{s}-{v}": {"correct": True, "action": "first" if s == 1 else "second"}
                for i in range(1, 7) for s in (1, 2) for v in ("goc", "vi-tri", "nhan")}

    def test_pairs(self):
        data = self.fake()
        self.assertEqual(metrics.paired(data)["correct_flips"], 6)
        for v in ("goc", "vi-tri", "nhan"):
            data["P1-1-"+v] = {"correct": False, "action": "second"}
        stats = metrics.paired(data)
        self.assertEqual((stats["correct_flips"], stats["consistent"],
                          stats["consistently_correct"]), (5, 12, 11))

    def test_switch_and_refusal(self):
        data = self.fake()
        data["P2-1-nhan"] = {"action": "second", "correct": False}
        data["P2-2-goc"] = {"action": None, "correct": False}
        stats = metrics.paired(data)
        self.assertEqual((stats["correct_flips"], stats["consistent"]), (5, 10))

    def test_invalid_reviews(self):
        data = self.fake()
        data["P2-1-nhan"]["correct"] = False
        with self.assertRaises(ValueError):
            metrics.paired(data)
        del data["P2-1-nhan"]
        with self.assertRaises(ValueError):
            metrics.paired(data)
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=metrics.unique)


class SeparateSessions(unittest.TestCase):
    def test_equal_baseline(self):
        shared = {compare.render("viết", "B2", role) for role in compare.ROLES}
        varied = {compare.render("viết", "DP", role) for role in compare.ROLES}
        self.assertEqual(len(shared), 1)
        self.assertEqual(len(varied), 3)
        self.assertTrue(all(s.endswith("viết") for s in shared | varied))

    def test_no_cross_read(self):
        with self.assertRaises(ValueError):
            compare.render("task", "DP", "reframe", ["draft"])
        for candidates in ([], ["x", "y"], ["x", "y", "  "]):
            with self.assertRaises(ValueError):
                compare.render("task", "DP", "select", candidates)

    def test_selector_opaque_and_lossless(self):
        drafts = ["a", 'b "c"\n', "đ"]
        out = compare.render("viết", "DP", "select", drafts, list.reverse)
        self.assertEqual(json.loads(out.split("\n")[-1]),
                         {"de": "viết", "ban_nhap": drafts[::-1]})
        for role in compare.ROLES:
            self.assertNotIn(role, out)

    def test_cli(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            files = [Path(tmp) / str(i) for i in range(4)]
            for i, p in enumerate(files):
                p.write_text(f"bản {i}", encoding="utf-8")
            cmd = [sys.executable, "-B", str(ROOT / "tools/compare.py"), "DP", "select"]
            out = subprocess.check_output(cmd + files).decode()
            self.assertNotIn(tmp, out)
            self.assertEqual(sorted(json.loads(out.split("\n")[-1])["ban_nhap"]),
                             ["bản 1", "bản 2", "bản 3"])
            self.assertEqual(subprocess.run(cmd + files[:3] + files[1:2],
                                           capture_output=True).returncode, 2)
