import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_sync(self):
        subprocess.run([sys.executable, ROOT / "scripts/sync.py", "--check"], check=True)

    def test_standalone(self):
        for folder in (ROOT / "skills").iterdir():
            if not folder.is_dir():
                continue
            with self.subTest(skill=folder.name), tempfile.TemporaryDirectory() as tmp:
                self.assertFalse(any(p.is_symlink() for p in folder.rglob("*")))
                copy = Path(tmp).resolve() / folder.name
                shutil.copytree(folder, copy)
                self.assertTrue((copy / "SKILL.md").is_file())
                for path in copy.rglob("*.md"):
                    content = path.read_text(encoding="utf-8")
                    for target in re.findall(r'\]\(([^)]+)\)', content):
                        resolved = (path.parent / target.split("#")[0]).resolve()
                        self.assertIn(copy, resolved.parents)
                        self.assertTrue(resolved.is_file(), target)
                if folder.name.startswith("player-"):
                    subprocess.run([sys.executable, "-I", copy / "scripts/watch.py", "--help"],
                                   check=True, cwd=tmp, stdout=subprocess.PIPE,
                                   env={"PATH": os.defpath})

    def test_wiki_links(self):
        docs = ROOT / "docs"
        index = (docs / "index.md").read_text()
        for page in docs.glob("*.md"):
            content = page.read_text()
            if page.name not in ("log.md", "index.md"):
                self.assertIn(f"({page.name})", index)
            for link in re.findall(r'\]\(([^)]+)\)', content):
                if not link.startswith("https://"):
                    self.assertTrue((docs / link).is_file(), link)
