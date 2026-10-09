#!/usr/bin/env bash
set -euo pipefail
campaign361_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
exec env DOT_SAGE=/tmp/poly-complex-theory361-sage-root "$campaign361_root/campaign-code/theory358/run-python.sh" "$@"
