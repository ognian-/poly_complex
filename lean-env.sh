#!/usr/bin/env bash
# Environment C launcher — Lean 4 + Mathlib (§25.13 trusted verification layer)
# Puts elan/lean/lake on PATH and runs lake from the project root.
#
#   ./lean-env.sh                 # show status
#   ./lean-env.sh build           # lake build
#   ./lean-env.sh repl            # drop into a Lean REPL isn't via lake; opens a shell
#   ./lean-env.sh lake <args...>  # arbitrary lake command
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/env-lean"
case "${1:-status}" in
  status) echo "Lean: $(lean --version 2>/dev/null | head -1)"; echo "Lake: $(lake --version 2>/dev/null | head -1)"; echo "Mathlib: pinned to v4.33.0 in lakefile.toml" ;;
  build)  exec lake build ;;
  clean)  exec lake clean ;;
  lake)   shift; exec lake "$@" ;;
  *)      echo "usage: $0 [status|build|clean|lake <args...>]"; exit 1 ;;
esac
