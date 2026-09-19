#!/usr/bin/env bash
set -euo pipefail

lean_root="${POLY_LEAN_ROOT:-${HOME}/.local/lean-4.33.0}"
glibc_root="${POLY_GLIBC_ROOT:-${HOME}/.local/glibc-runtime/usr/lib/x86_64-linux-gnu}"
loader="$glibc_root/ld-linux-x86-64.so.2"

if [[ ! -x "$loader" ]]; then
  echo "missing user-local glibc loader: $loader" >&2
  exit 1
fi
if ! command -v patchelf >/dev/null 2>&1; then
  echo "patchelf is required on a musl host" >&2
  exit 1
fi

for binary in cadical clang lake ld.lld lean leanc leanchecker leanir llvm-ar; do
  path="$lean_root/bin/$binary"
  if [[ ! -x "$path" ]]; then
    echo "missing Lean toolchain executable: $path" >&2
    exit 1
  fi
  if [[ $(patchelf --print-interpreter "$path") != "$loader" ]]; then
    patchelf --set-interpreter "$loader" "$path"
  fi
done

export LD_LIBRARY_PATH="$glibc_root:$lean_root/lib/lean${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
"$lean_root/bin/lean" --version
"$lean_root/bin/lake" --version
