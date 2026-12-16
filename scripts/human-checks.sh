#!/usr/bin/env bash
# Human-run local equivalents of the research CI gates. Stops at first failure.
set -euo pipefail
research_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
if [[ $# != 1 || $1 != /* || -e $1 ]]; then
  echo "Usage: bash scripts/human-checks.sh /absolute/new/evidence-directory" >&2
  exit 2
fi
check_output=$1
mkdir -- "$check_output"
check_output=$(cd -- "$check_output" && pwd -P)
case "$check_output/" in "$research_root/"*) echo 'Output must be outside research checkout' >&2; exit 2;; esac
mkdir -p "$check_output/cache" "$check_output/build"
export GOTOOLCHAIN=local GOWORK=off GOFLAGS='' PYTHONDONTWRITEBYTECODE=1
export GOCACHE="$check_output/cache/go-build" GOMODCACHE="$check_output/cache/mod" GOPATH="$check_output/cache/gopath"
cd -- "$research_root"
check() {
  local label=$1 status
  shift
  printf '%s ' "$label" >> "$check_output/status.txt"
  printf '%q ' "$@" > "$check_output/$label.command"
  printf '\n' >> "$check_output/$label.command"
  if "$@" > "$check_output/$label.log" 2>&1; then status=0; else status=$?; fi
  printf '%s\n' "$status" >> "$check_output/status.txt"
  cat -- "$check_output/$label.log"
  return "$status"
}
check go-version go version
check python-version python3 --version
[[ $(go env GOVERSION) == go1.27.5 ]] || { echo 'Go 1.27.5 is required'; exit 2; }
check module-tidiness go mod tidy -diff
check scenarios python3 scripts/scenarios.py validate
check uncertainty-fixtures python3 scripts/replay_boundary.py --check-fixtures
check lesson-links python3 scripts/check_lesson_links.py
check formatting bash -c 'files=$(gofmt -l plugin/*.go) || exit; test -z "$files" || { printf "%s\n" "$files"; exit 1; }'
check plugin-tests go test -race ./...
check evidence-tests python3 -m unittest discover -s scripts -p 'test_*.py'
check vet go vet ./...
check build go build -o "$check_output/build/" ./...
printf 'Human checks completed; inspect %s/status.txt\n' "$check_output"
