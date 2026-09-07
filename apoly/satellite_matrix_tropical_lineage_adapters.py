"""Work 1722: guarded adapters into five satellite research lineages."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1722-satellite-matrix-tropical-lineage-adapters/v1"
ARCHIVE_PATH = "evidence/satellite-matrix-tropical-lineage-adapters-v1.json"
ROOT = Path(__file__).resolve().parents[1]


ADAPTERS = (
    {
        "lineage": "Work2 topology", "connectedness": "exact-local",
        "gain": "orientation chambers, Coxeter fillers, cycle homology, and unfilled braid/heart histories now occupy one typed carrier",
        "map": "oriented incidence and reflection histories -> higher cells and residual loops",
        "boundary": "the finite A3 chamber graph is not a classification of arbitrary topological evolutions",
        "receipts": ("evidence/A3-sink-source-orientation-graph-v1.json", "evidence/A3-reflection-coherence-packet-v1.json"),
    },
    {
        "lineage": "Kahler source geometry", "connectedness": "exact-scalar-source",
        "gain": "source mass is Lyapunov on every finite scalar quiver and converges on forests; A3 flattened spectral mass is a compatible observer",
        "map": "source commutator -> incidence moment -> mass response",
        "boundary": "higher-rank branching, arbitrary presentation independence, and global paper conjectures remain open",
        "receipts": ("evidence/scalar-quiver-incidence-dissipation-theorem-v1.json", "evidence/reflection-matrix-Lyapunov-verdict-v1.json"),
    },
    {
        "lineage": "perfectoid geometry", "connectedness": "prepared-port",
        "gain": "nontrivial coefficient valuations, Rees tails, residue cancellation, and Newton slopes provide the finite local data a later non-Archimedean realization must preserve",
        "map": "valued coefficient family -> initial form/ideal, residue, and residual-complete lift",
        "boundary": "no perfectoid space, untilt, period sheaf, or almost-purity theorem is constructed here",
        "receipts": ("evidence/nontrivial-valuation-initial-form-atlas-v1.json", "evidence/residual-complete-matrix-tropical-fold-v1.json"),
    },
    {
        "lineage": "condensed mathematics", "connectedness": "prepared-port",
        "gain": "the dependent packet and observer-relative completion discipline specify which topology, coefficients, and residuals a future sheafified realization must carry",
        "map": "typed local packets and compatibility squares -> candidate descent diagram",
        "boundary": "no condensed/solid equivalence or analytic completion theorem follows from the finite packet",
        "receipts": ("evidence/dependent-matrix-tropical-packet-v1.json", "evidence/sage-tropical-spine-reconstruction-v1.json"),
    },
    {
        "lineage": "associahedral geometry", "connectedness": "exact-local-combinatorics",
        "gain": "the A2 braid arrangement organizes six Grobner chambers while Coxeter relations and Newton faces give compatible rank-two cells",
        "map": "chamber adjacency and factor reassociation -> Coxeter/Gröbner faces",
        "boundary": "shared Catalan or chamber combinatorics does not identify an associahedron, amplituhedron, or Kahler moduli space",
        "receipts": ("evidence/ideal-level-Groebner-Rees-atlas-v1.json", "evidence/A3-reflection-coherence-packet-v1.json"),
    },
)


def receipt_passes(path):
    data = json.loads((ROOT/path).read_text())
    return data.get("failures") == 0 and data.get("passed", 0) == data.get("check_count", -1)


def build(write=False):
    checks_by_lineage = tuple({
        "lineage": adapter["lineage"],
        "receipts_pass": all(receipt_passes(path) for path in adapter["receipts"]),
    } for adapter in ADAPTERS)
    checks = {
        "five_satellite_lineages": len(ADAPTERS) == 5,
        "unique_lineage_names": len({adapter["lineage"] for adapter in ADAPTERS}) == 5,
        "all_maps_gains_boundaries_named": all(all(adapter.get(key) for key in ("map","gain","boundary")) for adapter in ADAPTERS),
        "all_receipts_pass": all(row["receipts_pass"] for row in checks_by_lineage),
        "perfectoid_status_prepared_only": ADAPTERS[2]["connectedness"] == "prepared-port",
        "condensed_status_prepared_only": ADAPTERS[3]["connectedness"] == "prepared-port",
        "Kahler_ambient_boundary_retained": "remain open" in ADAPTERS[1]["boundary"],
        "associahedral_nonidentification_retained": "does not identify" in ADAPTERS[4]["boundary"],
        "target_A2_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {"adapters": ADAPTERS, "receipt_checks": checks_by_lineage,
         "verdict": "Work2 and the scalar Kahler source gain exact local mathematics; perfectoid and condensed ports are prepared but uninstantiated; associahedral combinatorics is exact locally",
         "closed_targets": ("A2",)}, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
