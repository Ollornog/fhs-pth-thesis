---
type: Task
title: Make scripts/check-thesis.sh portable to macOS (no grep -P)
status: erledigt
id: T-7
milestone: M-2
created: '2026-12-08'
---
# T-7 — Make scripts/check-thesis.sh portable to macOS (no grep -P)

The script uses grep -oP; BSD grep on macOS has no -P, but the README promises macOS. Replace with portable tools (sed/awk/perl or Python) and run the script in CI on macos-latest. Found 2026-12-08 in the local-install work (T-6). Points: 3.
