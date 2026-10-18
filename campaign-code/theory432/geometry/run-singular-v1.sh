#!/usr/bin/env bash
set -euo pipefail
exec /home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2 --library-path /home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib /home/ogi-agent/.local/sage-10.9/bin/Singular "$@"
