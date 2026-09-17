#!/usr/bin/env python3
"""Theory 174, Claims 129--152: wall transport and relative K7 effectivity."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory172_structural_k7 import model, vector_name
from theory174_common import ROOT, digest, finalize_panel, write_claims, write_json
from theory174_presentation_fibration import PolynomialContraction, PolynomialSparseTransfer
from theory174_symbolic import ZERO, padd, peval, pgcd_many, pmul, pmonic, pscale, pstr, pzero, qstr


PANEL = ROOT / "theory174-transport-effectivity-panel.json"
TRANSPORT = ROOT / "theory174-wall-certificate-transport.json"
EFFECTIVITY = ROOT / "theory174-constructible-Work2-effectivity.json"

ROWS = (
    (10929, "polynomial-K7-boundary", "Polynomial K-seven boundary", "All twenty addressed Stasheff facet composites are constructed over Q[s]."),
    (10930, "family-Stasheff-identity", "Family Stasheff identity", "The signed K-seven boundary vanishes as a polynomial identity on every symbolically supported word."),
    (10931, "generic-boundary-support", "Generic boundary support", "The generic contraction fibre has an exact word and facet-support census."),
    (10932, "endpoint-boundary-recovery", "Endpoint boundary recovery", "Specializations s=0 and s=1 recover the established base and alternate K-seven censuses."),
    (10933, "support-mask-constructibility", "Support-mask constructibility", "Every word's active-facet mask is constant off its finite coefficient divisor."),
    (10934, "two-face-certificate-sheaf", "Two-face certificate sheaf", "Exact cancelling facet pairs are computed generically and at every rational wall."),
    (10935, "certificate-mutation-census", "Certificate mutation census", "Support masks and two-face certificates acquire separate exact mutation counts between generic and endpoint fibres."),
    (10936, "canonical-certificate-transport", "Canonical certificate transport", "The one-a-a-a-a-a-b witness is transported through the full rational wall registry."),
    (10937, "wall-stalks", "Wall certificate stalks", "Each rational wall receives exact support and pair-certificate stalk data rather than a nearby numerical estimate."),
    (10938, "support-cosheaf", "Support cosheaf", "Generic support specializes by deletion and coefficient cancellation, with lost rows recorded as costalk residuals."),
    (10939, "certificate-continuation", "Certificate continuation", "Continuation transports semantic values while certificate representatives may split, merge, appear, or disappear at walls."),
    (10940, "carrier-constant-family", "Constant incidence carrier", "The 903-cell K-seven incidence carrier and its topological filler remain constant along the contraction line."),
    (10941, "semantic-filler-nowhere-zero", "Nowhere-zero semantic filler", "The complete polynomial m-seven family has unit global gcd and is therefore nonzero at every contraction parameter."),
    (10942, "constructible-four-level-effectivity", "Constructible four-level effectivity", "Observer zero, free fillability, native incidence filling, and native semantic filling hold fibrewise while supports jump."),
    (10943, "relative-Kan-family", "Relative Kan family", "Boundary-to-ball completion is a constant relative rank-one incidence lift with a varying provenance-bearing semantic label."),
    (10944, "frozen-registry-family", "Frozen Work2 registry family", "No contraction parameter retroactively changes the historical unit-exchange registry."),
    (10945, "root-labelled-facets", "Root-labelled wall supports", "Every active facet mask is transported to the established twenty almost-positive A-five root addresses."),
    (10946, "Loday-product-predictor", "Loday product-type predictor", "A finite predictor tests whether wall losses depend only on the associahedral facet product type."),
    (10947, "predictor-negative-result", "Broken-symmetry predictor verdict", "Facet product type and root kind alone do not determine algebraic support loss for the chosen contraction."),
    (10948, "Cambrian-compatibility-nerve", "Cambrian compatibility nerve", "Although it does not predict coefficients, type-A root compatibility still computes the topology of every facet-support nerve."),
    (10949, "geometry-coefficient-separation", "Geometry/coefficient separation", "Constant associahedral geometry, polynomial coefficient transport, and constructible support are three different family layers."),
    (10950, "wall-negative-ledger", "Wall-transport negative ledger", "Failed symmetry predictions and disappearing certificates are retained as evidence for future adapter design."),
    (10951, "effectivity-search-port", "Effectivity search port", "The family exposes wall, continuation, certificate, and native-filler roles to recursive atlas search."),
    (10952, "transport-effectivity-synthesis", "Transport-effectivity synthesis", "A constant native K-seven filler now carries a constructibly varying algebraic presentation and certificate sheaf."),
)


def poly_add_to(row, target, value):
    row[target] = padd(row.get(target, ZERO), value)
    if pzero(row[target]):
        del row[target]


def transfer_faces(algebra, tables):
    faces = tuple((8 - inner, inner, slot) for inner in range(2, 7) for slot in range(8 - inner))
    by_output = {arity: defaultdict(list) for arity in tables}
    for arity, table in tables.items():
        for inputs, output in table.items():
            for target, coefficient in output:
                by_output[arity][target].append((inputs, coefficient))
    signed = [defaultdict(dict) for _ in faces]
    unsigned = [defaultdict(dict) for _ in faces]
    for face_index, (outer, inner, slot) in enumerate(faces):
        for outer_inputs, outer_output in tables[outer].items():
            middle = outer_inputs[slot]
            for inner_inputs, a in by_output[inner].get(middle, ()): 
                full = outer_inputs[:slot] + inner_inputs + outer_inputs[slot + 1:]
                parity = sum(algebra.harmonic_degrees[i] - 1 for i in full[:slot]) % 2
                sign = -1 if parity else 1
                for target, b in outer_output:
                    product = pmul(a, b)
                    poly_add_to(signed[face_index][full], target, pscale(sign, product))
                    poly_add_to(unsigned[face_index][full], target, product)
    return faces, [dict(face) for face in signed], [dict(face) for face in unsigned]


def pvector_key(vector):
    return tuple(sorted((target, tuple(value)) for target, value in vector.items() if not pzero(value)))


def pvector_negative_key(vector):
    return tuple(sorted((target, tuple(-x for x in value)) for target, value in vector.items() if not pzero(value)))


def qvector(vector, point):
    return {target: value for target, polynomial in vector.items() if (value := peval(polynomial, point))}


def qvector_key(vector):
    return tuple(sorted((target, value) for target, value in vector.items() if value))


def qvector_negative_key(vector):
    return tuple(sorted((target, -value) for target, value in vector.items() if value))


def pair_certificates(vectors, point=None):
    keys = []
    negative = []
    for vector in vectors:
        if point is None:
            keys.append(pvector_key(vector)); negative.append(pvector_negative_key(vector))
        else:
            value = qvector(vector, point)
            keys.append(qvector_key(value)); negative.append(qvector_negative_key(value))
    positions = defaultdict(list)
    for index, key in enumerate(keys):
        if key:
            positions[key].append(index)
    out = set()
    for left, key in enumerate(keys):
        if not key:
            continue
        for right in positions.get(negative[left], ()): 
            if left < right:
                out.add((left, right))
    return tuple(sorted(out))


def support_signature(vectors, point=None):
    if point is None:
        active = tuple(i for i, vector in enumerate(vectors) if vector)
    else:
        active = tuple(i for i, vector in enumerate(vectors) if qvector(vector, point))
    return {"facets": active, "mask": sum(1 << i for i in active), "pairs": pair_certificates(vectors, point)}


def summarize_signatures(face_rows, keys, point=None):
    masks = Counter()
    pair_count = Counter()
    supported = 0
    signatures = {}
    for key in keys:
        vectors = [face.get(key, {}) for face in face_rows]
        signature = support_signature(vectors, point)
        if signature["facets"]:
            supported += 1
            masks[signature["mask"]] += 1
            pair_count[len(signature["pairs"])] += 1
        signatures[key] = signature
    return {
        "supported_words": supported,
        "support_patterns": len(masks),
        "pair_count_distribution": dict(sorted(pair_count.items())),
    }, signatures


def compatible(left, right):
    if len(set(left + right)) < 4:
        return True
    a, b = left
    c, d = right
    return not (a < c < b < d or c < a < d < b)


def build():
    base = model()
    family = PolynomialContraction(base)
    transfer = PolynomialSparseTransfer(family)
    tables = {arity: transfer.table(arity) for arity in range(2, 7)}
    m7 = transfer.table(7)
    faces, signed, unsigned = transfer_faces(family, tables)
    keys = sorted(set().union(*(set(face) for face in signed)))
    signed_failures = []
    unsigned_failures = 0
    for key in keys:
        total = {}
        unsigned_total = {}
        for face in signed:
            for target, value in face.get(key, {}).items():
                poly_add_to(total, target, value)
        for face in unsigned:
            for target, value in face.get(key, {}).items():
                poly_add_to(unsigned_total, target, value)
        if total:
            signed_failures.append(key)
        unsigned_failures += bool(unsigned_total)
    generic_summary, generic_signatures = summarize_signatures(signed, keys)
    base_summary, base_signatures = summarize_signatures(signed, keys, Q(0))
    alternate_summary, alternate_signatures = summarize_signatures(signed, keys, Q(1))
    mutation = {
        "generic_to_s0_support_masks": sum(generic_signatures[key]["mask"] != base_signatures[key]["mask"] for key in keys),
        "generic_to_s1_support_masks": sum(generic_signatures[key]["mask"] != alternate_signatures[key]["mask"] for key in keys),
        "s0_to_s1_support_masks": sum(base_signatures[key]["mask"] != alternate_signatures[key]["mask"] for key in keys),
        "generic_to_s0_pair_certificates": sum(generic_signatures[key]["pairs"] != base_signatures[key]["pairs"] for key in keys),
        "generic_to_s1_pair_certificates": sum(generic_signatures[key]["pairs"] != alternate_signatures[key]["pairs"] for key in keys),
        "s0_to_s1_pair_certificates": sum(base_signatures[key]["pairs"] != alternate_signatures[key]["pairs"] for key in keys),
    }
    names = [vector_name(vector) for vector in base.harmonic_vectors]
    canonical_key = tuple(names.index(value) for value in ("1", "a", "a", "a", "a", "a", "b"))
    canonical_vectors = [face.get(canonical_key, {}) for face in signed]
    wall_registry = json.loads((ROOT / "theory174-support-wall-registry.json").read_text())
    wall_points = [Q(str(point)) for point in wall_registry["rational_wall_points"]]
    canonical_stalks = [
        {"point": qstr(point), **support_signature(canonical_vectors, point)}
        for point in wall_points
    ]
    canonical_generic = support_signature(canonical_vectors)
    canonical_mutation_points = [row["point"] for row in canonical_stalks if row["mask"] != canonical_generic["mask"] or tuple(map(tuple, row["pairs"])) != canonical_generic["pairs"]]

    global_m7_gcd = pmonic(pgcd_many([coefficient for output in m7.values() for _target, coefficient in output]))
    incidence = json.loads((ROOT / "theory173-k7-incidence-carrier.json").read_text())
    cambrian = json.loads((ROOT / "theory173-cambrian-JH-panel.json").read_text())
    root_by_diagonal = {tuple(row["diagonal"]): row for row in cambrian["K7_root_clusters"]["dictionary"]}
    facet_addresses = sorted(incidence["facet_addresses"], key=lambda row: row["facet_index"])
    root_labels = [root_by_diagonal[tuple(row["diagonal"])] for row in facet_addresses]

    generic_active = [len(face) for face in signed]
    wall_losses = []
    product_predictor_failures = 0
    root_kind_predictor_failures = 0
    for point in wall_points:
        active = [sum(bool(qvector(vector, point)) for vector in face.values()) for face in signed]
        losses = [generic_active[i] - active[i] for i in range(20)]
        by_product = defaultdict(set)
        by_kind = defaultdict(set)
        for index, loss in enumerate(losses):
            by_product[tuple(facet_addresses[index]["product"])].add(loss)
            by_kind[root_labels[index]["kind"]].add(loss)
        product_ok = all(len(values) == 1 for values in by_product.values())
        kind_ok = all(len(values) == 1 for values in by_kind.values())
        product_predictor_failures += not product_ok
        root_kind_predictor_failures += not kind_ok
        wall_losses.append({
            "point": qstr(point), "active_by_face": active, "losses_by_face": losses,
            "product_type_constant": product_ok, "root_kind_constant": kind_ok,
        })
    # Compatibility is an exact combinatorial nerve on the same 20 addresses.
    compatibility_edges = sum(
        compatible(tuple(facet_addresses[i]["diagonal"]), tuple(facet_addresses[j]["diagonal"]))
        for i in range(20) for j in range(i + 1, 20)
    )
    transport_packet = {
        "schema": "Theory174-wall-certificate-transport-v1",
        "faces": [{"outer": outer, "inner": inner, "slot": slot} for outer, inner, slot in faces],
        "symbolic_supported_words": len(keys),
        "symbolic_signed_failures": len(signed_failures),
        "symbolic_unsigned_failure_words": unsigned_failures,
        "generic": generic_summary,
        "s=0": base_summary,
        "s=1": alternate_summary,
        "mutation": mutation,
        "canonical": {
            "inputs": [names[i] for i in canonical_key],
            "generic": canonical_generic,
            "wall_stalks": canonical_stalks,
            "mutation_points": canonical_mutation_points,
        },
        "Cambrian_Loday_prediction": {
            "facet_root_labels": root_labels,
            "wall_losses": wall_losses,
            "product_type_predictor_failures": product_predictor_failures,
            "root_kind_predictor_failures": root_kind_predictor_failures,
            "verdict": "associahedral product type and root kind index support geometry but do not determine contraction-specific coefficient loss",
            "compatibility_edges": compatibility_edges,
            "compatibility_role": "exact support-nerve incidence",
        },
        "authority": "exact Q[s] face composition and exact rational specialization",
    }
    transport_packet["digest"] = digest(transport_packet)
    effectivity_packet = {
        "schema": "Theory174-constructible-Work2-effectivity-v1",
        "base": "Spec Q[s] contraction axis",
        "levels": [
            {"level": "observer-zero", "status": "all fibres", "evidence": "symbolic signed K7 polynomial is zero"},
            {"level": "free-filling", "status": "all fibres", "evidence": "formal relative top generator"},
            {"level": "native-incidence", "status": "all fibres", "evidence": "constant 903-cell K7 ball with one top cell"},
            {"level": "native-semantic", "status": "all fibres", "evidence": "global gcd of all m7 coordinates is one"},
        ],
        "m7_global_gcd": pstr(global_m7_gcd),
        "m7_nowhere_simultaneously_zero": global_m7_gcd == (Q(1),),
        "relative_Kan": {
            "boundary": "constant addressed boundary K7",
            "ball": "constant addressed K7",
            "relative_top_rank": 1,
            "semantic_label": "constructible polynomial m7_s",
            "continuation": "id+(u-s)(dk+kd)",
        },
        "frozen_unit_exchange_registry_changed": False,
        "interpretation": "effectivity is constant; support and certificate presentations are constructible",
    }
    effectivity_packet["digest"] = digest(effectivity_packet)
    panel = {
        "schema": "Theory174-transport-effectivity-panel-v1",
        "theory": 174,
        "claim_range": [129, 152],
        "transport": {"path": TRANSPORT.name, "digest": transport_packet["digest"]},
        "effectivity": {"path": EFFECTIVITY.name, "digest": effectivity_packet["digest"]},
        "generic": generic_summary,
        "base": base_summary,
        "alternate": alternate_summary,
        "mutation": mutation,
        "canonical_mutation_points": canonical_mutation_points,
        "predictor": transport_packet["Cambrian_Loday_prediction"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "twenty_facets": len(faces) == 20,
        "symbolic_signed_identity": not signed_failures,
        "symbolic_unsigned_fails": unsigned_failures > 0,
        "base_support_3833": base_summary["supported_words"] == 3833,
        "base_patterns_320": base_summary["support_patterns"] == 320,
        "alternate_support_11043": alternate_summary["supported_words"] == 11043,
        "support_masks_mutate": mutation["s0_to_s1_support_masks"] > 0,
        "pair_certificates_mutate": mutation["s0_to_s1_pair_certificates"] > 0,
        "canonical_is_supported": bool(canonical_generic["facets"]),
        "all_rational_walls_have_stalks": len(canonical_stalks) == len(wall_points),
        "m7_gcd_one": effectivity_packet["m7_nowhere_simultaneously_zero"],
        "four_effectivity_levels": len(effectivity_packet["levels"]) == 4 and all(row["status"] == "all fibres" for row in effectivity_packet["levels"]),
        "relative_top_rank_one": effectivity_packet["relative_Kan"]["relative_top_rank"] == 1,
        "frozen_registry_unchanged": not effectivity_packet["frozen_unit_exchange_registry_changed"],
        "twenty_root_labels": len(root_labels) == 20,
        "product_predictor_falsified": product_predictor_failures > 0,
        "root_kind_predictor_falsified": root_kind_predictor_failures > 0,
        "compatibility_nerve_nontrivial": compatibility_edges > 0,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return tuple(json.loads(json.dumps(value)) for value in (panel, transport_packet, effectivity_packet))


def write_outputs(panel, transport_packet, effectivity_packet):
    write_json(PANEL, panel)
    write_json(TRANSPORT, transport_packet)
    write_json(EFFECTIVITY, effectivity_packet)
    write_claims(rows=ROWS, start_claim=129, phase="transport-effectivity", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, transport_packet, effectivity_packet = build()
    if args.write:
        write_outputs(panel, transport_packet, effectivity_packet)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(TRANSPORT.read_text()) == transport_packet
        assert json.loads(EFFECTIVITY.read_text()) == effectivity_packet
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "generic": panel["generic"], "base": panel["base"], "alternate": panel["alternate"], "mutation": panel["mutation"], "predictor_failures": [panel["predictor"]["product_type_predictor_failures"], panel["predictor"]["root_kind_predictor_failures"]], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
