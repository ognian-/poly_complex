#!/usr/bin/env bash
# Environment B launcher — Julia + Oscar + Catlab + AlgebraicRewriting
# Activates the repo-local Julia project and drops you in a REPL.
#
#   ./julia-env.sh            # interactive REPL (recommended)
#   ./julia-env.sh file.jl    # run a script
#   ./julia-env.sh -e '...'   # one-liner
export PATH="$HOME/.juliaup/bin:$PATH"
cd "$(dirname "$0")"
exec julia --project=env-julia "$@"
