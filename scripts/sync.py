"""Maintainer-only build step. Installed skills contain ordinary independent files."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
ONE = SKILLS / "player-one"


def outputs():
    for name in ("protocol.md", "wiki.md"):
        path = Path("references") / name
        yield SKILLS / "player-two" / path, (ONE / path).read_bytes()
    for path in (ONE / "references/okf").glob("*.md"):
        yield SKILLS / "player-two" / path.relative_to(ONE), path.read_bytes()
    yield SKILLS / "player-two/scripts/watch.py", (ONE / "scripts/watch.py").read_bytes()
    for folder in SKILLS.iterdir():
        if not folder.is_dir():
            continue
        yield folder / "LICENSE", (ROOT / "LICENSE").read_bytes()
        if folder.name in ("player-one", "player-two"):
            for origin, dest in [("github-writing-templates", "writing"), ("github-stacked-prs", "stacks")]:
                source = (SKILLS / origin / "SKILL.md").read_text(encoding="utf-8")
                body = source.split("\n---\n", 1)[1].lstrip()
                yield folder / "references" / (dest + ".md"), body.encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, content in outputs():
        if args.check:
            if not path.is_file() or path.read_bytes() != content:
                raise SystemExit(f"Out of sync: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
