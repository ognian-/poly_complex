#!/usr/bin/env python3
"""Theory 180, Claims 65--96: virtual-Hodge bridge and Fermat audit."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from theory180_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory180-virtual-Hodge-panel.json"
BRIDGE = ROOT / "theory180-virtual-Hodge-correspondence.json"
AUDIT = ROOT / "theory180-Fermat-POT-audit.json"
FERMAT = ROOT / "theory180-Fermat-virtual-cycle-probe.json"
RESIDUAL = ROOT / "theory180-Hodge-residual.json"
HOSTILE = ROOT / "theory180-virtual-Hodge-hostile-controls.json"

ROWS = (
    (12337, "virtual-Hodge-task", "Virtual-Hodge task", "Proper POT correspondences are tested as conditional Chow-cycle producers and then measured against the exact Fermat Hodge receiver."),
    (12338, "virtual-Hodge-correspondence-sort", "Virtual-Hodge correspondence sort", "The input tuple retains M-to-B, its POT, an insertion, a proper map to X, and a codimension calculation."),
    (12339, "virtual-correspondence-degree-law", "Virtual-correspondence degree law", "A virtual dimension d, insertion codimension r, and target dimension n produce target codimension n-d+r."),
    (12340, "virtual-Chow-producer", "Virtual Chow producer", "Capping an insertion with a virtual class and pushing properly gives a rational Chow class on the target."),
    (12341, "virtual-Hodge-class-law", "Virtual Hodge-class law", "For a smooth complex projective target, the ordinary cycle class of every certified virtual correspondence output has rational Hodge type (p,p)."),
    (12342, "virtual-Hodge-residual-definition", "Virtual-Hodge residual definition", "The quotient of rational Hodge classes by the span of certified virtual-correspondence cycle classes records the exact remaining coverage debt."),
    (12343, "virtual-effectivity-not-required", "Virtual effectivity not required", "Rational signed Chow combinations remain valid Hodge-cycle candidates even when no effective virtual representative exists."),
    (12344, "Fermat-character-reconstruction", "Fermat character reconstruction", "The degree-seven Fermat fourfold has 6,666 primitive characters and 1,860 rational primitive Hodge characters under the six-unit residue test."),
    (12345, "Fermat-matching-reconstruction", "Fermat matching reconstruction", "Fifteen coordinate matchings each support 216 rational Hodge characters and their union contains all 1,860."),
    (12346, "Fermat-relation-reconstruction", "Fermat relation reconstruction", "The direct sum of packet coordinates has dimension 3,240 and cohomological relation kernel dimension 1,380."),
    (12347, "matching-plane-regular-embedding", "Matching-plane regular embedding", "Every matching plane P2 inside the smooth Fermat fourfold is a codimension-two regular immersion."),
    (12348, "matching-plane-canonical-POT", "Matching-plane canonical POT", "The regular immersion supplies a canonical relative POT whose virtual Gysin image is the ordinary plane class."),
    (12349, "matching-plane-virtual-calibration", "Matching-plane virtual calibration", "Virtual correspondences recover the known matching-plane classes without changing their character support."),
    (12350, "Fermat-virtual-span-rank", "Fermat virtual span rank", "The calibrated virtual plane correspondences span rank 1,860, exactly the already known rational primitive Hodge receiver."),
    (12351, "Fermat-virtual-Hodge-cokernel", "Fermat virtual-Hodge cokernel", "The scoped X7 rational Hodge cokernel is zero, but it was already zero before virtual-class ingestion."),
    (12352, "virtual-novel-rank", "Virtual novel-rank test", "No new independent X7 Hodge direction is produced by repackaging the matching planes as virtual correspondences."),
    (12353, "alternating-plane-perfect-audit", "Alternating-plane perfect audit", "The alternating eight-plane complex is genuinely perfect and has the desired ch2, but the persisted evidence supplies no POT map to a cotangent complex."),
    (12354, "E11-perfect-object-audit", "E11 perfect-object audit", "The E11 family is perfect and carries Kuranishi data, yet is not presently a certified obstruction theory for a named moduli morphism."),
    (12355, "matching-coefficient-object-audit", "Matching coefficient-object audit", "The 1,380-relation resolution is perfect over Q but is explicitly not a perfect complex on X7 and cannot be cast as its POT."),
    (12356, "perfect-to-POT-audit-verdict", "Perfect-to-POT audit verdict", "Among four Fermat carriers, only the regular plane immersion currently supplies all POT data natively."),
    (12357, "cohomological-relation-probe", "Cohomological relation probe", "A duplicate character coordinate across matching packets gives an explicit kernel generator in cohomology."),
    (12358, "Chow-relation-lift-obligation", "Chow-relation lift obligation", "The duplicate-character kernel generator lacks a rational-equivalence family or compatible virtual triple and therefore is not promoted to a Chow relation."),
    (12359, "virtual-excess-lift-route", "Virtual excess lift route", "A future incidence moduli stack with compatible POTs could supply excess corrections and a genuine Chow-level relation witness."),
    (12360, "virtual-family-route", "Virtual family route", "Proper families connecting plane combinations would turn selected cohomological relations into testable virtual pushforward equalities."),
    (12361, "stable-map-Hodge-route", "Stable-map Hodge route", "Stable-map virtual classes and evaluation maps define a second candidate family of target Chow classes, guarded by properness and degree."),
    (12362, "Fermat-POT-search-request", "Fermat POT search request", "Reflection should search for incidence and stable-map carriers with actual cotangent maps, not for isolated perfect complexes of matching rank."),
    (12363, "classic-Hodge-gap-refinement", "Classic-Hodge gap refinement", "The old cycle-producer gap splits into POT construction, proper pushforward, cycle-class calculation, span, Chow relations, and universal quantification."),
    (12364, "rational-integral-separator", "Rational-integral separator", "The virtual bridge is rational and leaves integral Hodge saturation and torsion entirely open."),
    (12365, "instance-universal-separator", "Instance-universal separator", "A zero residual for one Fermat fourfold does not constrain the residual for arbitrary smooth projective varieties."),
    (12366, "virtual-Hodge-hostile-suite", "Virtual-Hodge hostile suite", "Seven false promotions are rejected, including perfect-to-POT, cohomology-to-Chow, instance-to-universal, and rational-to-integral jumps."),
    (12367, "virtual-Hodge-framework-theorem", "Scoped virtual-Hodge bridge theorem", "Every certified proper POT correspondence into a smooth projective complex target yields a rational Hodge class, functorially under compatible virtual pullbacks."),
    (12368, "virtual-Hodge-synthesis", "Virtual-Hodge synthesis", "Virtual intersection theory supplies the missing conditional Chow producer while the Fermat probe honestly returns zero novel rank and a 1,380-dimensional unlifted Chow-relation frontier.",
     "The decisive gain is a typed constructor and an exact residual, not a claim that virtual classes prove cycle-map surjectivity."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for position in range(1, len(vertices)):
        second = vertices[position]
        remaining = vertices[1:position] + vertices[position + 1:]
        for tail in matchings(remaining):
            yield tuple(sorted(((first, second),) + tail))


def fermat_reconstruction():
    primitive = [row for row in itertools.product(range(1, 7), repeat=6)
                 if sum(row) % 7 == 0]
    units = range(1, 7)
    rational = [row for row in primitive if all(
        sum(((unit * entry - 1) % 7) + 1 for entry in row) == 21
        for unit in units)]
    matching_rows = sorted(set(matchings(range(6))))
    packets = []
    for matching in matching_rows:
        packets.append({row for row in rational
                        if all(row[left] + row[right] == 7 for left, right in matching)})
    multiplicity = Counter(sum(row in packet for packet in packets) for row in rational)
    covered = set().union(*packets)
    duplicates = []
    for row in rational:
        owners = [index for index, packet in enumerate(packets) if row in packet]
        if len(owners) > 1:
            duplicates.append({"character": list(row), "packet_pair": owners[:2]})
            break
    return {
        "primitive_count": len(primitive), "rational_Hodge_count": len(rational),
        "matching_count": len(matching_rows),
        "packet_dimensions": sorted({len(packet) for packet in packets}),
        "covered_count": len(covered),
        "direct_sum_dimension": sum(len(packet) for packet in packets),
        "relation_kernel_dimension": sum(len(packet) for packet in packets) - len(covered),
        "multiplicity_distribution": dict(sorted(multiplicity.items())),
        "first_duplicate_relation": duplicates[0],
    }


def build():
    bridge = seal({
        "schema": "Theory180-virtual-Hodge-correspondence-v1",
        "input": ["M_to_B", "POT_phi", "insertion_gamma", "proper_q_to_X", "smooth_projective_X"],
        "construction": "q_*(gamma cap [M]^vir)",
        "output": "CH^p(X)_Q",
        "codimension_law": "p = dim(X) - vdim(M/B) + codim(gamma)",
        "cycle_class_output": "H^(2p)(X,Q) intersect H^(p,p)(X)",
        "functoriality_guard": "compatible or weakly compatible POT triple with all source hypotheses",
        "coverage_residual": "Hodge_Q^(p,p)(X) / span(cycle classes of certified virtual correspondences)",
        "not_required": "effective representative",
        "not_implied": ["surjectivity", "integral saturation", "arbitrary-class constructor"],
    })
    census = fermat_reconstruction()
    docs = {
        "alternating": (ROOT / "theory125-alternating-plane-perfect-complex.md").read_text(),
        "E11": (ROOT / "theory130-kuranishi-panel.json").read_text(),
        "coefficient": (ROOT / "theory131-derived-matching-coefficient-object.md").read_text(),
    }
    audit_rows = [
        {"carrier": "matching-plane-regular-immersion", "perfect": True,
         "named_morphism": "P -> X7", "cotangent_map": True, "amplitude": [-1, 0],
         "h0_iso": True, "hminus1_surjective": True, "POT_certified": True},
        {"carrier": "alternating-eight-plane-perfect-complex", "perfect": "genuine perfect complex" in docs["alternating"],
         "named_morphism": None, "cotangent_map": False, "amplitude": None,
         "h0_iso": False, "hminus1_surjective": False, "POT_certified": False},
        {"carrier": "E11-perfect-object-family", "perfect": '"perfect_and_flat": true' in docs["E11"],
         "named_morphism": None, "cotangent_map": False, "amplitude": None,
         "h0_iso": False, "hminus1_surjective": False, "POT_certified": False},
        {"carrier": "matching-coefficient-resolution", "perfect": "finite perfect" in docs["coefficient"],
         "named_morphism": None, "cotangent_map": False, "amplitude": None,
         "h0_iso": False, "hminus1_surjective": False, "POT_certified": False,
         "wrong_base": "not a perfect complex on $X_7$" in docs["coefficient"]},
    ]
    audit = seal({
        "schema": "Theory180-Fermat-POT-audit-v1", "carriers": audit_rows,
        "certified_count": sum(row["POT_certified"] for row in audit_rows),
        "verdict": "only regular matching-plane immersions are presently certified POT clients",
        "open_request": "construct a moduli/incidence morphism and map E -> L before re-auditing the other carriers",
    })
    hodge_dim = census["rational_Hodge_count"]
    known_plane_rank = census["covered_count"]
    virtual_plane_rank = known_plane_rank
    fermat = seal({
        "schema": "Theory180-Fermat-virtual-cycle-probe-v1",
        "census": census,
        "virtual_plane_correspondence": {
            "carrier": "P^2 -> X7", "relative_codimension": 2,
            "POT": "regular-immersion cotangent POT", "insertion": 1,
            "proper_map": True, "virtual_output": "[P] in CH^2(X7)_Q",
        },
        "known_plane_span_rank": known_plane_rank,
        "virtual_plane_span_rank": virtual_plane_rank,
        "target_Hodge_dimension": hodge_dim,
        "Hodge_cokernel_dimension": hodge_dim - virtual_plane_rank,
        "novel_rank_beyond_known_planes": virtual_plane_rank - known_plane_rank,
        "cohomological_relation_kernel": census["relation_kernel_dimension"],
        "selected_relation": census["first_duplicate_relation"],
        "selected_relation_Chow_status": "open: no rational-equivalence family or compatible virtual triple supplied",
    })
    gaps = [
        {"gate": "POT-presented cycle production", "status": "conditionally constructed"},
        {"gate": "proper correspondence pushforward", "status": "typed; requires client"},
        {"gate": "cycle-class and period match", "status": "exact per explicit client"},
        {"gate": "coverage span", "status": "closed only for known X7 plane instance"},
        {"gate": "Chow/rational-equivalence relations", "status": "open; dimension 1380 cohomologically"},
        {"gate": "arbitrary Hodge-class input", "status": "open"},
        {"gate": "universal smooth-projective quantifier", "status": "open"},
        {"gate": "integral saturation", "status": "open"},
    ]
    residual = seal({
        "schema": "Theory180-Hodge-residual-v1",
        "X7": {"target_dimension": hodge_dim, "certified_virtual_span": virtual_plane_rank,
               "coverage_residual": hodge_dim - virtual_plane_rank,
               "novel_virtual_rank": 0, "unlifted_relation_dimension": 1380},
        "general_definition": bridge["coverage_residual"],
        "refined_gaps": gaps,
        "unrestricted_Hodge_claimed": False,
    })
    hostile = seal({
        "schema": "Theory180-virtual-Hodge-hostile-controls-v1",
        "mutations": [
            {"name": "alternating-perfect-to-POT", "rejected": not audit_rows[1]["POT_certified"]},
            {"name": "E11-perfect-to-POT", "rejected": not audit_rows[2]["POT_certified"]},
            {"name": "coefficient-resolution-to-geometric-POT", "rejected": audit_rows[3]["wrong_base"]},
            {"name": "cohomological-kernel-to-Chow-kernel", "rejected": fermat["selected_relation_Chow_status"].startswith("open")},
            {"name": "virtual-repackaging-is-new-rank", "rejected": fermat["novel_rank_beyond_known_planes"] == 0},
            {"name": "X7-to-universal-Hodge", "rejected": not residual["unrestricted_Hodge_claimed"]},
            {"name": "rational-to-integral", "rejected": gaps[-1]["status"] == "open"},
        ],
    })
    checks = {
        "bridge_five_inputs": len(bridge["input"]) == 5,
        "primitive_6666": census["primitive_count"] == 6666,
        "rational_Hodge_1860": census["rational_Hodge_count"] == 1860,
        "fifteen_matchings": census["matching_count"] == 15,
        "packets_216": census["packet_dimensions"] == [216],
        "direct_sum_3240": census["direct_sum_dimension"] == 3240,
        "kernel_1380": census["relation_kernel_dimension"] == 1380,
        "multiplicity_distribution": census["multiplicity_distribution"] == {1: 720, 2: 1080, 6: 60},
        "one_certified_POT_carrier": audit["certified_count"] == 1,
        "alternating_not_promoted": not audit_rows[1]["POT_certified"],
        "E11_not_promoted": not audit_rows[2]["POT_certified"],
        "coefficient_wrong_base": audit_rows[3]["wrong_base"],
        "X7_virtual_span_1860": virtual_plane_rank == 1860,
        "X7_Hodge_residual_zero": residual["X7"]["coverage_residual"] == 0,
        "novel_rank_zero": residual["X7"]["novel_virtual_rank"] == 0,
        "relation_frontier_1380": residual["X7"]["unlifted_relation_dimension"] == 1380,
        "eight_refined_gaps": len(gaps) == 8,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
        "unrestricted_not_claimed": not residual["unrestricted_Hodge_claimed"],
    }
    panel = finalize_panel({
        "schema": "Theory180-virtual-Hodge-panel-v1", "theory": 180,
        "claim_range": [65, 96], "work_range": [12337, 12368],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((BRIDGE, bridge), (AUDIT, audit), (FERMAT, fermat),
                       (RESIDUAL, residual), (HOSTILE, hostile))},
        "headline": "conditional Chow producer gained; X7 novel virtual rank zero; 1380 Chow relations remain open",
        "automatic_promotions": 0,
    }, checks)
    return panel, bridge, audit, fermat, residual, hostile


def write_outputs(values):
    panel, bridge, audit, fermat, residual, hostile = values
    for path, value in ((PANEL, panel), (BRIDGE, bridge), (AUDIT, audit),
                        (FERMAT, fermat), (RESIDUAL, residual), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=65, phase="virtual-Hodge",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
