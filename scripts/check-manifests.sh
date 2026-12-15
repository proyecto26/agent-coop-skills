#!/usr/bin/env bash
# Usage: bash scripts/check-manifests.sh [--allow-skips]
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

allow_skips=false
if [[ $# == 1 && $1 == --allow-skips && -z ${CI:-} ]]; then
  allow_skips=true
elif [[ $# != 0 ]]; then
  echo "Use --allow-skips only for local checks outside CI" >&2
  exit 2
fi

missing() {
  if $allow_skips; then
    echo "SKIP: $1 (incomplete release check)" >&2
  else
    echo "FAIL: $1" >&2
    exit 1
  fi
}

python3 scripts/sync.py --check
python3 - <<'PY'
import json
from pathlib import Path

def read(name):
    return json.loads(Path(name).read_text(encoding="utf-8"))

def check(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)

root = read("plugin.json")
claude = read(".claude-plugin/plugin.json")
codex = read(".codex-plugin/plugin.json")
market = read(".claude-plugin/marketplace.json")
catalog = read(".agents/plugins/marketplace.json")
name = "agent-coop-skills"
check(root.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "unexpected schema")
check(root["name"] == market["name"] == name, "wrong plugin or Claude marketplace name")
check(root["repository"] == "https://github.com/proyecto26/" + name, "wrong repository")
check(catalog["name"] == name + "-marketplace", "wrong Codex marketplace name")
check(len(market["plugins"]) == len(catalog["plugins"]) == 1, "expected one plugin per catalog")
entry, local = market["plugins"][0], catalog["plugins"][0]
for key in ("name", "version", "description"):
    check(root[key] and root[key] == claude[key] == codex[key] == entry[key], key + " differs")
for key in ("author", "license", "repository", "homepage", "keywords"):
    check(root[key] == claude[key] == codex[key], key + " differs")
check(entry["source"] == "./" and entry.get("strict", True) is True, "Claude source or strict mode")
check(not ({"skills", "commands", "agents", "hooks", "mcpServers"} & (entry.keys() | claude.keys())),
      "Claude should discover skills from the plugin root")
check(local["name"] == name and local["source"] == {"source": "local", "path": "./"}, "Codex source")
check(local["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "Codex policy")
check(codex["skills"] == "./skills/" and local["category"] == codex["interface"]["category"], "Codex metadata")
check(catalog["interface"]["displayName"] == codex["interface"]["displayName"], "Codex display name")
expected = {"player-one", "player-two", "github-writing-templates", "github-stacked-prs"}
check({p.parent.name for p in Path("skills").glob("*/SKILL.md")} == expected, "unexpected skills")
for skill in expected:
    path = Path("skills", skill, "SKILL.md")
    check(f"name: {skill}" in path.read_text().split("---", 2)[1].splitlines(), str(path))
print(f"OK: {name} {root['version']} across five manifests and four skills")
PY

if command -v claude >/dev/null; then
  claude plugin validate .claude-plugin/plugin.json --strict
  claude plugin validate .claude-plugin/marketplace.json --strict
else
  missing "Claude Code CLI is required for host validation"
fi

schema_url="https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
python_cmd=(python3)
if ! python3 -c 'import jsonschema' 2>/dev/null; then
  if command -v uv >/dev/null; then
    python_cmd=(uv run --isolated --no-project --with 'jsonschema>=4.18,<5' python)
  else
    missing "Install Python jsonschema or uv for schema validation"
    exit 0
  fi
fi
if schema=$(curl --fail --silent --show-error --location --max-time 20 "$schema_url"); then
  "${python_cmd[@]}" - "$schema" <<'PY'
import json, sys
from pathlib import Path
from jsonschema import Draft202012Validator

schema = json.loads(sys.argv[1])
Draft202012Validator.check_schema(schema)
Draft202012Validator(schema).validate(json.loads(Path("plugin.json").read_text()))
print("OK: Agent Plugins 1.0.0 schema")
PY
else
  missing "Cannot download the Agent Plugins schema"
fi
