#!/usr/bin/env bash
set -euo pipefail
campaign358_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
exec env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$campaign358_root/apoly:$campaign358_root/tests" \
 /home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2 \
 --library-path /home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib \
 /home/ogi-agent/.local/sage-10.9/bin/python "$@"
