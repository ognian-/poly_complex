#!/usr/bin/env bash
set -euo pipefail

repo_root=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
lean_project="$repo_root/env-lean"
lean_root_default="${HOME}/.local/lean-4.33.0"
lean_root="${POLY_LEAN_ROOT:-$lean_root_default}"

if command -v lean >/dev/null 2>&1 && command -v lake >/dev/null 2>&1; then
  lean_cmd=$(command -v lean)
  lake_cmd=$(command -v lake)
elif [[ -x "${HOME}/.elan/bin/lean" && -x "${HOME}/.elan/bin/lake" ]]; then
  lean_cmd="${HOME}/.elan/bin/lean"
  lake_cmd="${HOME}/.elan/bin/lake"
elif [[ -x "$lean_root/bin/lean" && -x "$lean_root/bin/lake" ]]; then
  lean_cmd="$lean_root/bin/lean"
  lake_cmd="$lean_root/bin/lake"
  export PATH="$lean_root/bin:$PATH"
  export LEAN_SYSROOT="$lean_root"
  export LAKE_HOME="$lean_root/src/lean/lake"
  glibc_root="${POLY_GLIBC_ROOT:-${HOME}/.local/glibc-runtime/usr/lib/x86_64-linux-gnu}"
  if [[ -d "$glibc_root" ]]; then
    export LD_LIBRARY_PATH="$glibc_root:$lean_root/lib/lean${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  fi
else
  echo "Lean 4.33.0 was not found. Set POLY_LEAN_ROOT or install the pinned toolchain." >&2
  exit 127
fi

command_name=${1:-status}
if [[ $# -gt 0 ]]; then
  shift
fi

case "$command_name" in
  status)
    "$lean_cmd" --version
    "$lake_cmd" --version
    printf 'project=%s\nlean=%s\nlake=%s\n' "$lean_project" "$lean_cmd" "$lake_cmd"
    ;;
  build)
    cd "$lean_project"
    "$lake_cmd" build "$@"
    ;;
  lean)
    cd "$lean_project"
    "$lean_cmd" "$@"
    ;;
  lake)
    cd "$lean_project"
    "$lake_cmd" "$@"
    ;;
  *)
    echo "usage: ./lean-env.sh {status|build|lean|lake} [arguments...]" >&2
    exit 2
    ;;
esac
