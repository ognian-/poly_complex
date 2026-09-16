#!/usr/bin/env sage
"""Exact Smith/rank audit for the Theory 173 K7 cellular matrices."""
import hashlib
import json
import os
from pathlib import Path

from sage.all import ZZ, matrix


ROOT = Path(os.environ.get("THEORY173_ROOT", Path.cwd())).resolve()
CARRIER = ROOT / "theory173-k7-incidence-carrier.json"
OUTPUT = ROOT / "theory173-k7-smith-panel.json"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=int).encode()).hexdigest()


def build():
    carrier = json.loads(CARRIER.read_text())
    matrices = {}
    for degree in range(1, 6):
        row = carrier["boundary_matrices"][str(degree)]
        entries = {(int(i), int(j)): int(value) for i, j, value in row["entries"]}
        value = matrix(ZZ, int(row["rows"]), int(row["columns"]), entries)
        elementary = [int(x) for x in value.elementary_divisors()]
        matrices[str(degree)] = {
            "shape": [int(value.nrows()), int(value.ncols())],
            "rank": int(value.rank()),
            "nonzero_elementary_divisors": [x for x in elementary if x],
            "torsion_divisors": [abs(x) for x in elementary if abs(x) > 1],
        }
    ranks = {int(k): v["rank"] for k, v in matrices.items()}
    dimensions = {int(k): int(v) for k, v in carrier["cell_counts"].items()}
    ball_betti = {}
    boundary_betti = {}
    for degree in range(6):
        incoming = ranks.get(degree + 1, 0)
        outgoing = ranks.get(degree, 0)
        ball_betti[degree] = dimensions[degree] - outgoing - incoming
        boundary_dimension = dimensions[degree] if degree < 5 else 0
        boundary_outgoing = ranks.get(degree, 0) if degree < 5 else 0
        boundary_incoming = ranks.get(degree + 1, 0) if degree + 1 < 5 else 0
        boundary_betti[degree] = boundary_dimension - boundary_outgoing - boundary_incoming
    checks = {
        "boundary_ranks_exact": [ranks[i] for i in range(1, 6)] == [131, 199, 101, 19, 1],
        "all_nonzero_smith_entries_units": all(not row["torsion_divisors"] for row in matrices.values()),
        "ball_betti_100000": [ball_betti[i] for i in range(6)] == [1, 0, 0, 0, 0, 0],
        "boundary_betti_100010": [boundary_betti[i] for i in range(6)] == [1, 0, 0, 0, 1, 0],
    }
    packet = {
        "schema": "Theory173-K7-Smith-v1",
        "carrier_sha256": hashlib.sha256(CARRIER.read_bytes()).hexdigest(),
        "matrices": matrices,
        "ball_betti": {str(k): v for k, v in ball_betti.items()},
        "boundary_betti": {str(k): v for k, v in boundary_betti.items()},
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
    }
    packet["digest"] = digest(packet)
    return packet


def main():
    packet = build()
    if os.environ.get("THEORY173_WRITE") == "1":
        OUTPUT.write_text(json.dumps(packet, sort_keys=True, indent=2, default=int) + "\n")
    else:
        assert json.loads(OUTPUT.read_text()) == packet
    print(json.dumps({"ranks": {k: v["rank"] for k, v in packet["matrices"].items()}, "failures": packet["failures"], "digest": packet["digest"]}, sort_keys=True))
    raise SystemExit(bool(packet["failures"]))


main()
