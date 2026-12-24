#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

failures=0

fail() {
  printf 'FAIL: %s\n' "$1"
  failures=$((failures + 1))
}

check_file() {
  if [[ ! -f "$1" ]]; then
    fail "missing required file: $1"
  fi
}

check_text() {
  local file="$1"
  local text="$2"
  local message="$3"

  if [[ -f "$file" ]] && ! grep -Fq -- "$text" "$file"; then
    fail "$message"
  fi
}

required_files=(
  README.md
  LICENSE
  CONTRIBUTING.md
  AGENTS.md
  index.md
  quick-start.md
  knowledge/README.md
  knowledge/project-overview.md
  knowledge/agent-collaboration.md
  knowledge/engineering-principles.md
  knowledge/knowledge-lifecycle.md
  knowledge/operational-access-and-environments.md
  tasks/README.md
  tasks/active/README.md
  tasks/on-hold/README.md
  tasks/archive/README.md
  runbooks/README.md
  runbooks/knowledge-freshness-review.md
  runbooks/bootstrap-knowledge-base.md
  runbooks/end-to-end-agent-workflow.md
  artifacts/README.md
  local/README.md
  scripts/README.md
  scripts/kb.py
  scripts/test_kb.py
  scripts/audit-kb.sh
  scripts/new-task.sh
  scripts/check-freshness.sh
  scripts/validate-kb.sh
  templates/README.md
  templates/architecture.md
  templates/decision.md
  templates/task.md
  templates/spec.md
  templates/durable-note.md
  templates/runbook.md
  templates/system-landscape.md
)

for file in "${required_files[@]}"; do
  check_file "$file"
done

check_text LICENSE 'MIT License' 'LICENSE must contain the MIT License heading'
check_text index.md 'knowledge/knowledge-lifecycle.md' 'index.md must route to the knowledge lifecycle'
check_text index.md 'runbooks/end-to-end-agent-workflow.md' 'index.md must route to the end-to-end workflow'
check_text index.md 'knowledge/operational-access-and-environments.md' 'index.md must route to operational access guidance'
check_text index.md 'templates/spec.md' 'index.md must route to the specification template'
check_text index.md 'scripts/check-freshness.sh' 'index.md must route to the freshness check'

for adapter in CLAUDE.md GEMINI.md .github/copilot-instructions.md; do
  if [[ -f "$adapter" ]]; then
    check_text "$adapter" 'AGENTS.md' "$adapter must route to AGENTS.md"
    check_text "$adapter" 'index.md' "$adapter must route to index.md"
  fi
done

if ! python3 scripts/kb.py validate; then
  fail 'check document metadata, links and task lifecycle'
fi

while IFS= read -r file; do
  if [[ ! -x "$file" ]]; then
    fail "shell script is not executable: $file"
  fi
  if ! bash -n "$file"; then
    fail "shell script has invalid syntax: $file"
  fi
done < <(find scripts -maxdepth 1 -type f -name '*.sh' | sort)

if find tasks -maxdepth 1 -type f ! -name 'README.md' | grep -q .; then
  fail 'task notes must live under active, on-hold, or archive'
fi

if [[ $failures -gt 0 ]]; then
  printf '\nKnowledge-base validation failed with %d issue(s).\n' "$failures" >&2
  exit 1
fi

printf 'Knowledge-base validation passed.\n'
