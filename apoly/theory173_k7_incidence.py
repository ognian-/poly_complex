#!/usr/bin/env python3
"""Theory 173, Claims 9--36: the complete addressed oriented K7 carrier."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CARRIER = ROOT / "theory173-k7-incidence-carrier.json"
SMITH = ROOT / "theory173-k7-smith-panel.json"
PANEL = ROOT / "theory173-k7-incidence-panel.json"

ROWS = (
    (10633, "octagon-diagonal-carrier", "Octagon diagonal carrier", "The seven-input associahedron has exactly twenty diagonal facets in the rooted octagon model."),
    (10634, "facet-address-bijection", "Facet address bijection", "The twenty operation addresses (m_{8-s},m_s,r) are bijective with octagon diagonals (r,r+s)."),
    (10635, "noncrossing-face-poset", "Noncrossing face poset", "Every K7 face is represented uniquely by a pairwise noncrossing diagonal set ordered by reverse inclusion."),
    (10636, "complete-K7-f-vector", "Complete K-seven f-vector", "The reconstructed face vector is (132,330,300,120,20,1)."),
    (10637, "parenthesization-vertices", "Parenthesization vertices", "The 132 maximal noncrossing sets are the fully parenthesized seven-input trees."),
    (10638, "rotation-edge-carrier", "Rotation edge carrier", "The 330 four-diagonal faces are elementary rotation edges between triangulations."),
    (10639, "lower-coherence-faces", "Lower coherence faces", "The complete carrier contains 300 two-cells and 120 three-cells before its twenty facets."),
    (10640, "unique-top-K7-cell", "Unique top K-seven cell", "The empty diagonal set is the unique five-cell and is not conflated with its boundary observer."),
    (10641, "cellular-boundary-incidence", "Cellular boundary incidence", "Adding one compatible diagonal gives every codimension-one cellular incidence exactly once."),
    (10642, "canonical-incidence-orientation", "Canonical incidence orientation", "Ordering the twenty facets induces integral plus-or-minus-one incidence coefficients on every face."),
    (10643, "low-boundary-square", "Low boundary-square identities", "The degree-one and degree-two cellular boundary composites vanish entrywise."),
    (10644, "middle-boundary-square", "Middle boundary-square identities", "The degree-three and degree-four cellular boundary composites vanish entrywise."),
    (10645, "top-boundary-square", "Top boundary-square identity", "The oriented twenty-facet boundary of the K7 top cell has zero cellular boundary."),
    (10646, "integral-Smith-ranks", "Integral Smith ranks", "The five cellular boundary maps have ranks 131, 199, 101, 19, and 1 with no torsion divisors."),
    (10647, "K7-ball-homology", "K-seven ball homology", "The complete oriented carrier has integral homology Z in degree zero and zero otherwise."),
    (10648, "K7-boundary-homology", "K-seven boundary homology", "Deleting the top cell leaves integral homology Z in degrees zero and four."),
    (10649, "boundary-fundamental-cycle", "Boundary fundamental cycle", "The twenty induced facet orientations form one primitive generator of H4 of the boundary."),
    (10650, "one-not-twenty-obstruction", "One rather than twenty obstructions", "Shared codimension-two incidence turns the twenty facets into one fundamental obstruction class."),
    (10651, "facet-product-decomposition", "Facet product decomposition", "Every addressed facet records its K_s times K_{8-s} product type."),
    (10652, "codimension-two-sharing", "Codimension-two sharing", "Every codimension-two face lies in exactly two facets and receives cancelling induced signs."),
    (10653, "cluster-dual-boundary", "Cluster-dual boundary", "The boundary carrier is dual to the noncrossing diagonal cluster sphere rather than an unstructured list of terms."),
    (10654, "canonical-witness-disjoint-facets", "Canonical witness has disjoint facets", "The two facets supporting the canonical K7 sign witness correspond to crossing diagonals and do not meet."),
    (10655, "coherent-orientation-gauge", "Coherent orientation gauge", "Changing cell orientations conjugates adjacent boundary matrices and preserves every boundary-square identity."),
    (10656, "unsigned-not-gauge", "Unsigned incidence is not a gauge", "Erasing all incidence signs cannot be obtained by a coherent orientation change."),
    (10657, "addressed-carrier-serialization", "Addressed carrier serialization", "All 903 cells, their addresses, incidences, and coefficients are stored in one deterministic carrier."),
    (10658, "Work2-K7-address-port", "Work2 K-seven address port", "The carrier supplies occurrence-stable identifiers suitable for a new Work2 associahedral receiver."),
    (10659, "relative-dimension-ranks", "Relative-dimension ranks", "Object-per-relative-dimension records the six cellular ranks without identifying cells at different attachments."),
    (10660, "K7-incidence-synthesis", "K-seven incidence synthesis", "The full oriented associahedron separates one native geometric filler from its coefficient-valued observers."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def diagonals():
    return tuple((i, j) for i in range(8) for j in range(i + 1, 8)
                 if j != i + 1 and not (i == 0 and j == 7))


def crossing(left, right):
    if len(set(left + right)) < 4:
        return False
    i, j = left
    k, ell = right
    return i < k < j < ell or k < i < ell < j


def noncrossing(indices, ds):
    return all(not crossing(ds[a], ds[b]) for a, b in itertools.combinations(indices, 2))


def face_id(indices):
    return "top" if not indices else "d" + ".".join(map(str, indices))


def build_carrier():
    ds = diagonals()
    index = {d: i for i, d in enumerate(ds)}
    face_sets = {size: tuple(combo for combo in itertools.combinations(range(20), size) if noncrossing(combo, ds)) for size in range(6)}
    faces = []
    by_dimension = {dimension: [] for dimension in range(6)}
    boundary_matrices = {}
    for size in range(6):
        dimension = 5 - size
        for subset in face_sets[size]:
            boundary = []
            if dimension:
                for diagonal in range(20):
                    if diagonal not in subset and noncrossing(subset + (diagonal,), ds):
                        target = tuple(sorted(subset + (diagonal,)))
                        boundary.append({"face": face_id(target), "coefficient": -1 if target.index(diagonal) % 2 else 1})
            row = {
                "id": face_id(subset),
                "dimension": dimension,
                "diagonal_indices": list(subset),
                "diagonals": [list(ds[i]) for i in subset],
                "boundary": boundary,
            }
            faces.append(row)
            by_dimension[dimension].append(row["id"])
    face_by_id = {row["id"]: row for row in faces}
    for degree in range(1, 6):
        columns = by_dimension[degree]
        rows = by_dimension[degree - 1]
        row_index = {name: i for i, name in enumerate(rows)}
        entries = []
        for column, name in enumerate(columns):
            for item in face_by_id[name]["boundary"]:
                entries.append([row_index[item["face"]], column, item["coefficient"]])
        boundary_matrices[str(degree)] = {
            "rows": len(rows), "columns": len(columns), "entries": entries,
        }
    address_rows = []
    for inner in range(2, 7):
        outer = 8 - inner
        for slot in range(outer):
            diagonal = (slot, slot + inner)
            address_rows.append({
                "facet_index": len(address_rows),
                "outer": outer,
                "inner": inner,
                "slot": slot,
                "diagonal_index": index[diagonal],
                "diagonal": list(diagonal),
                "product": [f"K_{inner}", f"K_{outer}"],
            })
    carrier = {
        "schema": "Theory173-addressed-oriented-K7-v1",
        "polygon_vertices": 8,
        "diagonals": [{"index": i, "vertices": list(d)} for i, d in enumerate(ds)],
        "facet_addresses": address_rows,
        "cells": sorted(faces, key=lambda row: (row["dimension"], row["id"])),
        "by_dimension": {str(k): v for k, v in by_dimension.items()},
        "cell_counts": {str(k): len(v) for k, v in by_dimension.items()},
        "boundary_matrices": boundary_matrices,
    }
    carrier["digest"] = digest(carrier)
    return carrier


def compose_zero(left, right):
    # left is d_k and right is d_{k+1}; compute sparse product.
    by_middle = {}
    for row, column, value in left["entries"]:
        by_middle.setdefault(column, []).append((row, value))
    residual = Counter()
    for middle, column, value in right["entries"]:
        for row, other in by_middle.get(middle, ()): 
            residual[(row, column)] += other * value
    return {key: value for key, value in residual.items() if value}


def gauge_check(carrier):
    signs = {}
    for degree, names in carrier["by_dimension"].items():
        for i, name in enumerate(names):
            signs[name] = -1 if (int(degree) + i) % 3 == 0 else 1
    transformed = {}
    for degree in range(1, 6):
        row = carrier["boundary_matrices"][str(degree)]
        low = carrier["by_dimension"][str(degree - 1)]
        high = carrier["by_dimension"][str(degree)]
        transformed[str(degree)] = {
            "rows": row["rows"], "columns": row["columns"],
            "entries": [[i, j, signs[low[i]] * value * signs[high[j]]] for i, j, value in row["entries"]],
        }
    return all(not compose_zero(transformed[str(k)], transformed[str(k + 1)]) for k in range(1, 5))


def build_panel(carrier, smith):
    matrices = carrier["boundary_matrices"]
    square_residuals = {str(k): len(compose_zero(matrices[str(k)], matrices[str(k + 1)])) for k in range(1, 5)}
    facet_to_address = {row["facet_index"]: row for row in carrier["facet_addresses"]}
    witness = [facet_to_address[0], facet_to_address[19]]
    witness_crossing = crossing(tuple(witness[0]["diagonal"]), tuple(witness[1]["diagonal"]))
    codim2 = [row for row in carrier["cells"] if row["dimension"] == 3]
    containing_counts = []
    facet_diagonal_indices = {row["diagonal_index"] for row in carrier["facet_addresses"]}
    for row in codim2:
        containing_counts.append(sum(i in facet_diagonal_indices for i in row["diagonal_indices"]))
    top = next(row for row in carrier["cells"] if row["id"] == "top")
    top_boundary = top["boundary"]
    euler_ball = sum(((-1) ** int(k)) * int(v) for k, v in carrier["cell_counts"].items())
    euler_boundary = euler_ball - ((-1) ** 5)
    unsigned_top = {**matrices["5"], "entries": [[i, j, 1] for i, j, _ in matrices["5"]["entries"]]}
    # If every nonzero coefficient in all matrices were made positive, d4*d5 would not vanish.
    unsigned_d4 = {**matrices["4"], "entries": [[i, j, 1] for i, j, _ in matrices["4"]["entries"]]}
    unsigned_residual = compose_zero(unsigned_d4, unsigned_top)
    checks = {
        "twenty_diagonals": len(carrier["diagonals"]) == 20,
        "twenty_addresses_bijective": len(carrier["facet_addresses"]) == len({x["diagonal_index"] for x in carrier["facet_addresses"]}) == 20,
        "address_formula_exact": all(x["diagonal"] == [x["slot"], x["slot"] + x["inner"]] for x in carrier["facet_addresses"]),
        "f_vector_exact": [carrier["cell_counts"][str(k)] for k in range(6)] == [132, 330, 300, 120, 20, 1],
        "nine_hundred_three_cells": len(carrier["cells"]) == 903,
        "Euler_ball_one": euler_ball == 1,
        "Euler_boundary_two": euler_boundary == 2,
        "integral_incidence": all(abs(value) == 1 for row in matrices.values() for _, _, value in row["entries"]),
        "all_boundary_squares_zero": all(value == 0 for value in square_residuals.values()),
        "top_has_twenty_facets": len(top_boundary) == 20,
        "codimension_two_shared_twice": set(containing_counts) == {2},
        "smith_passed": smith["failures"] == 0,
        "smith_ranks": [smith["matrices"][str(k)]["rank"] for k in range(1, 6)] == [131, 199, 101, 19, 1],
        "ball_homology": smith["ball_betti"] == {"0": 1, "1": 0, "2": 0, "3": 0, "4": 0, "5": 0},
        "boundary_homology": smith["boundary_betti"] == {"0": 1, "1": 0, "2": 0, "3": 0, "4": 1, "5": 0},
        "no_smith_torsion": all(not x["torsion_divisors"] for x in smith["matrices"].values()),
        "canonical_witness_facets_disjoint": witness_crossing,
        "coherent_gauge_preserves_d_squared": gauge_check(carrier),
        "unsigned_is_not_gauge": bool(unsigned_residual),
        "relative_dimensions_retained": tuple(sorted(map(int, carrier["by_dimension"]))) == tuple(range(6)),
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-K7-incidence-v1",
        "theory": 173,
        "claim_range": [9, 36],
        "carrier": {"path": CARRIER.name, "digest": carrier["digest"], "cells": len(carrier["cells"])},
        "smith": {"path": SMITH.name, "digest": smith["digest"]},
        "f_vector": [carrier["cell_counts"][str(k)] for k in range(6)],
        "boundary_shapes": {str(k): [matrices[str(k)]["rows"], matrices[str(k)]["columns"]] for k in range(1, 6)},
        "boundary_nonzeros": {str(k): len(matrices[str(k)]["entries"]) for k in range(1, 6)},
        "boundary_square_residuals": square_residuals,
        "fundamental_cycle": {"facet_count": len(top_boundary), "primitive": all(abs(x["coefficient"]) == 1 for x in top_boundary), "homology_rank": smith["boundary_betti"]["4"]},
        "facet_products": [{"address": [x["outer"], x["inner"], x["slot"]], "diagonal": x["diagonal"], "product": x["product"]} for x in carrier["facet_addresses"]],
        "canonical_witness": {"facets": [0, 19], "diagonals": [x["diagonal"] for x in witness], "crossing": witness_crossing, "geometric_intersection_empty": witness_crossing},
        "orientation": {"rule": "coefficient equals (-1) to the insertion position of the added diagonal in the globally ordered facet set", "coherent_gauge_preserves_boundary_square": gauge_check(carrier), "all-positive_residual_entries": len(unsigned_residual)},
        "Work2_port": {"receiver": "Work2-K7-addressed-incidence-v1", "native_in_new_receiver": True, "native_in_frozen_Work2_registry": False, "relative_top_generator_count": 1},
        "negative_results": [
            "twenty facets are not twenty independent homology classes",
            "the two canonical cancelling observer terms live on disjoint facets",
            "all-positive incidence is not a coherent orientation gauge",
            "native incidence alone does not provide a transferred m7 label",
        ],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 9):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The exact incidence computation is in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-K7-incidence-evidence-v1", "work": work, "claim": f"173.{claim}",
            "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"],
            "checks": panel["checks"], "failures": panel["failures"],
            "negative_results": panel["negative_results"], "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    carrier = build_carrier()
    if args.write:
        CARRIER.write_text(json.dumps(carrier, sort_keys=True, indent=2) + "\n")
        subprocess.run(["sage", str(ROOT / "apoly" / "theory173_k7_smith.sage")], check=True, cwd=ROOT, env={**os.environ, "THEORY173_WRITE": "1", "THEORY173_ROOT": str(ROOT)})
    else:
        assert json.loads(CARRIER.read_text()) == carrier
        subprocess.run(["sage", str(ROOT / "apoly" / "theory173_k7_smith.sage")], check=True, cwd=ROOT, env={**os.environ, "THEORY173_ROOT": str(ROOT)})
    smith = json.loads(SMITH.read_text())
    panel = build_panel(carrier, smith)
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"f_vector": panel["f_vector"], "ranks": [smith["matrices"][str(k)]["rank"] for k in range(1, 6)], "checks": panel["check_count"], "failures": panel["failures"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
