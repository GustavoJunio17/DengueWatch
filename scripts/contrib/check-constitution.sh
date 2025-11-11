#!/usr/bin/env bash
# Simple check script used by CI to ensure tasks include constitution markers
set -e
if grep -q "\[CON\]" specs/001-dengue-monitoramento/tasks.md; then
  echo "Constitution tasks present"
  exit 0
else
  echo "Constitution tasks MISSING" >&2
  exit 1
fi
