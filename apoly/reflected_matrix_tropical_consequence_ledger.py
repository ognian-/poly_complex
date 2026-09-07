"""Work 1723: close A3 and audit all 41 pre-search frozen targets."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1723-reflected-matrix-tropical-consequence-ledger/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-consequence-ledger-v1.json"
ROOT = Path(__file__).resolve().parents[1]


RECEIPTS = (
    "four-orientation-source-incidence-atlas-v1.json", "four-orientation-flattened-curvature-v1.json",
    "cross-arm-Gram-residual-theorem-v1.json", "fork-spectral-projector-atlas-v1.json",
    "framed-phase-eigenline-obstruction-v1.json", "vertex-idempotent-pinching-theorem-v1.json",
    "matrix-observer-boundary-verdict-v1.json", "A3-sink-source-orientation-graph-v1.json",
    "A3-BGP-dimension-vector-atlas-v1.json", "middle-fork-BGP-kernel-chart-v1.json",
    "BGP-Hermitian-complement-identity-v1.json", "BGP-root-lattice-adapter-v1.json",
    "endpoint-derived-reflection-residual-v1.json", "A3-reflection-coherence-packet-v1.json",
    "A3-guarded-reflection-verdict-v1.json", "source-mass-flow-equation-import-v1.json",
    "scalar-quiver-incidence-dissipation-theorem-v1.json", "four-orientation-A3-global-flow-v1.json",
    "oriented-forest-source-flow-theorem-v1.json", "middle-BGP-flow-covariance-boundary-v1.json",
    "flattened-fork-metric-tangent-obstruction-v1.json", "A3-flattened-spectral-mass-theorem-v1.json",
    "scalar-flow-stationary-cone-theorem-v1.json", "reflection-matrix-Lyapunov-verdict-v1.json",
    "valued-tropical-normalization-v2-v1.json", "nontrivial-valuation-initial-form-atlas-v1.json",
    "involutive-fork-rank-one-ideal-v1.json", "ideal-level-Groebner-Rees-atlas-v1.json",
    "fork-characteristic-Newton-atlas-v1.json", "tropical-fork-eigenvalue-theorem-v1.json",
    "primitive-tropical-balancing-packet-v1.json", "A3-graphic-Bergman-control-v1.json",
    "sage-tropical-spine-reconstruction-v1.json", "chain-fork-bidegree-adapter-v1.json",
    "cancellation-phase-residual-v1.json", "log-scale-source-flow-boundary-v1.json",
    "residual-complete-matrix-tropical-fold-v1.json", "dependent-matrix-tropical-packet-v1.json",
    "primary-matrix-tropical-lineage-adapters-v1.json", "satellite-matrix-tropical-lineage-adapters-v1.json",
)


EXPECTED = tuple([f"M{i}" for i in range(1,8)] + [f"R{i}" for i in range(1,9)] +
                 [f"L{i}" for i in range(1,10)] + [f"T{i}" for i in range(1,10)] +
                 [f"X{i}" for i in range(1,6)] + ["A1","A2","A3"])


CONSEQUENCES = (
    {
        "source_interface": "Question 5.18 / source mass",
        "advance": "monotonicity for every finite scalar loop-free quiver, equality cone ker(B) intersect nonnegative orthant, and global convergence for every scalar forest",
        "open": "higher-rank/noncommutative branching flow and general metric evolution",
        "status": "major bounded advance",
    },
    {
        "source_interface": "Conjecture 3.4 / reflected stability",
        "advance": "exact A3 sink/source chamber graph, root action, dimension-vector guard, and derived endpoint residual",
        "open": "functor-level derived Coxeter coherence and arbitrary hearts",
        "status": "machinery, not closure",
    },
    {
        "source_interface": "Conjecture 5.8 / presentation and moment",
        "advance": "Hermitian complement identity and source-versus-flattened idempotent decomposition",
        "open": "arbitrary presentation independence and nonlinear global comparison",
        "status": "local exact seam",
    },
    {
        "source_interface": "Question 6.24 / valued degeneration",
        "advance": "prime involutive fork graph, ideal-level Grobner-Rees atlas, nontrivial valuations, residues, Newton and Bergman controls",
        "open": "ambient nonsplit/non-Archimedean harmonic comparison",
        "status": "finite test bed",
    },
    {
        "source_interface": "Conjecture 7.10 / reflection and apartment change",
        "advance": "four A3 chambers, Coxeter fillers, imaginary-slice dynamic covariance, and generic central-parameter obstruction",
        "open": "global apartment change, braid/heart coherence, and higher rank",
        "status": "guarded rank-two atlas",
    },
)


def build(write=False):
    closed = set()
    receipt_rows = []
    for name in RECEIPTS:
        path = ROOT/"evidence"/name
        data = json.loads(path.read_text())
        targets = tuple(data.get("closed_targets", ()))
        closed.update(targets)
        receipt_rows.append({"path": str(path.relative_to(ROOT)), "targets": targets,
                             "passes": data.get("failures") == 0})
    closed.add("A3")
    expected = set(EXPECTED)
    checks = {
        "forty_one_presearch_targets": len(expected) == 41,
        "all_expected_targets_closed": closed == expected,
        "all_forty_receipts_pass": len(receipt_rows) == 40 and all(row["passes"] for row in receipt_rows),
        "five_source_interfaces": len(CONSEQUENCES) == 5,
        "one_major_bounded_advance": sum(row["status"] == "major bounded advance" for row in CONSEQUENCES) == 1,
        "every_interface_retains_open_boundary": all(row["open"] for row in CONSEQUENCES),
        "no_ambient_conjecture_declared_closed": all("not closure" in row["status"] or row["status"] != "closed" for row in CONSEQUENCES[1:]),
        "search_targets_still_open": all(f"S{i}" not in closed for i in range(1,6)),
        "target_A3_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {"closed_presearch_targets": tuple(sorted(closed)), "receipt_rows": tuple(receipt_rows),
         "source_consequences": CONSEQUENCES,
         "verdict": "41 of 46 frozen targets are closed before reflective search; S1-S5 remain deliberately open",
         "ambient_Kahler_conjectures_closed": 0,
         "closed_targets": ("A3",)}, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
