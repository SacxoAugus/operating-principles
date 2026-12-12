import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from shutil import copytree

ROOT = Path(__file__).resolve().parents[1]
NAME = "operating-principles"
SOURCE = ROOT / "skills" / NAME


class PackageTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "test user"
        self.target = self.home / ".agents" / "skills" / NAME
        self.managed = self.home / ".codex" / "skills" / NAME

    def run_install(self, root=ROOT, custom=None):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                   CODEX_HOME=str(custom or self.home / ".codex"))
        return subprocess.run([sys.executable, str(root / "install.py")], env=env,
                              cwd=self.home.parent, capture_output=True, text=True)

    def test_metadata(self):
        text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        before, meta, body = text.split("---\n", 2)
        self.assertEqual(before, "")
        self.assertIn(f"name: {NAME}\n", meta)
        self.assertIn("description: ", meta)
        self.assertIn("license: MIT\n", meta)
        self.assertTrue(body.strip())
        self.assertIn("$" + NAME, (SOURCE / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SOURCE / "LICENSE").read_bytes())

    def test_install_and_refuse_overwrite(self):
        result = self.run_install()
        self.assertEqual(result.returncode, 0, result.stderr)
        paths = {p.relative_to(self.target).as_posix() for p in self.target.rglob("*") if p.is_file()}
        self.assertEqual(paths, {"SKILL.md", "agents/openai.yaml", "LICENSE"})
        for path in paths:
            self.assertEqual((SOURCE / path).read_bytes(), (self.target / path).read_bytes())
        self.assertFalse((self.home / ".codex").exists())
        (self.target / "SKILL.md").write_bytes(b"keep this edit")
        self.assertNotEqual(self.run_install().returncode, 0)
        self.assertEqual((self.target / "SKILL.md").read_bytes(), b"keep this edit")

    def test_existing_managed_copy(self):
        self.managed.mkdir(parents=True)
        self.assertNotEqual(self.run_install().returncode, 0)
        self.assertFalse(self.target.exists())

    def test_custom_codex_home(self):
        custom = self.home / "custom"
        (custom / "skills" / NAME).mkdir(parents=True)
        self.assertNotEqual(self.run_install(custom=custom).returncode, 0)
        self.assertFalse(self.target.exists())

    @unittest.skipIf(os.name == "nt", "Creating symlinks can require additional privileges")
    def test_dangling_link(self):
        self.target.parent.mkdir(parents=True)
        self.target.symlink_to(self.home / "missing")
        self.assertNotEqual(self.run_install().returncode, 0)
        self.assertTrue(self.target.is_symlink())

    def test_unexpected_file(self):
        other = self.home.parent / "copy"
        copytree(ROOT / "skills", other / "skills")
        (other / "install.py").write_bytes((ROOT / "install.py").read_bytes())
        (other / "skills" / NAME / "extra.txt").write_text("unexpected")
        self.assertNotEqual(self.run_install(root=other).returncode, 0)
        self.assertFalse(self.target.exists())


if __name__ == "__main__":
    unittest.main()
