#!/usr/bin/env bash
# Rebuild final.json from the workflow journals, write it into the Ciphers repo, and stage it.
# Run from anywhere: paths are relative to this folder (<Ciphers repo>/Le Figaro work).
# Stops at the first failure (nothing is staged after a failed render). Commit separately (sole author, no
# Co-Authored-By line). EXCLUDE_PENDING=1 leaves out readings whose two checks are not both finished.
# Journals: add a new run's journal.jsonl to journals/ and to the J list below.
set -euo pipefail
W="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
R="$(dirname "$W")"
J="journals/run1.jsonl,journals/run2.jsonl"   # relative to this folder (build_final runs from here)
if [ -n "${PYTHON:-}" ]; then PY="$PYTHON"; elif [ -x /c/Python314/python ]; then PY=/c/Python314/python; else PY=python; fi
cd "$R"
git pull -q --ff-only
cd "$W"
"$PY" -I build_final.py "$J" overrides.json > "$W/build.log"
tail -1 "$W/build.log"
grep "WARNING" "$W/build.log" || true
"$PY" -I render.py final.json > "$W/render.log" 2>&1 || { grep -v "LF will be replaced" "$W/render.log"; exit 1; }
grep -v "LF will be replaced" "$W/render.log" || true
cd "$R"
git -c core.safecrlf=false add -A 2>/dev/null
echo "staged: $(git diff --cached --name-only | wc -l) files; to be reported folders:"
ls "Solved/Le Figaro/to be reported"
echo "solutions_list lines: $(wc -l < 'Solved/Le Figaro/to be reported/solutions_list.txt')"
