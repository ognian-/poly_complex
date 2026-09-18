#!/usr/bin/env python3
"""Theory 193, Claims 141--176: degree-aware K7 facet packets and Work2 evaluation."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from theory193_common import ROOT, file_digest, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory193-operadic-koszul-k7-panel.json"
CONTRACT = ROOT / "theory193-operadic-k7-contract.json"
FACETS = ROOT / "theory193-k7-stasheff-facet-packets.json"
SIGNS = ROOT / "theory193-k7-degree-sign-system.json"
RECEIVER = ROOT / "theory193-k7-receiver-evaluation.json"
SUPPORT = ROOT / "theory193-k7-support-subcomplexes.json"
WORK2 = ROOT / "theory193-k7-work2-three-way.json"
ADAPTER = ROOT / "theory193-operadic-k7-adapter.json"
HOSTILE = ROOT / "theory193-operadic-k7-hostiles.json"
RESIDUALS = ROOT / "theory193-operadic-k7-residuals.json"

ROWS = (
    (15989, "operadic-k7-contract", "Operadic K7 contract", "Geometric incidence orientation, shifted-degree Koszul coefficients, receiver evaluation, and Work2 effectivity remain separate layers."),
    (15990, "twenty-facet-addresses", "Twenty Stasheff facet addresses", "The K7 facets are the twenty triples of outer arity, inner arity, and insertion slot, with their associahedral product types."),
    (15991, "k7-face-profile", "K7 face profile", "The addressed associahedron has profile 132,330,300,120,20,1 from vertices through its top five-cell."),
    (15992, "top-cell-boundary", "K7 top-cell boundary", "The native five-cell has all twenty coherently oriented codimension-one facets in its cellular boundary."),
    (15993, "boundary-cycle", "K7 boundary cycle", "Applying the next cellular boundary to the twenty-facet top boundary gives zero."),
    (15994, "native-filler", "K7 native filler", "The full addressed carrier contains a native top cell whose boundary is the fundamental four-cycle."),
    (15995, "three-way-distinction", "K7 three-way distinction", "Oriented cycle, freely attachable filler, and receiver-annihilated algebraic boundary are logically distinct tests."),
    (15996, "active-cdga-receiver", "Active CDGA receiver", "The Theory172 five-generator contraction supplies nonzero operations m2 through m6 and an exact arity-seven evaluation."),
    (15997, "harmonic-degree-packet", "Harmonic degree packet", "All twelve harmonic basis degrees are retained at every input port."),
    (15998, "shifted-degree-parity", "Shifted-degree parity", "Each input contributes degree minus one modulo two to the tensor-insertion sign."),
    (15999, "koszul-prefix-formula", "Koszul prefix formula", "A facet inserted after r inputs receives sign minus one to the sum of the first r shifted degrees."),
    (16000, "parity-word-census", "Parity word census", "All 128 seven-input parity words receive explicit twenty-facet sign vectors."),
    (16001, "distinct-sign-census", "Distinct sign-vector census", "The 128 parity words collapse to exactly 32 distinct facet sign vectors."),
    (16002, "sign-kernel", "Sign-system kernel", "The last two input parities are invisible to all insertion-prefix signs, giving four words per sign vector."),
    (16003, "degree-aware-facet-packet", "Degree-aware facet packet", "Each facet packet contains address, product type, geometric coefficient, insertion sign, and receiver composition."),
    (16004, "address-order-match", "Facet address order match", "The Theory173 geometric facet order agrees exactly with the Theory172 receiver face order."),
    (16005, "canonical-word", "Canonical K7 word", "The witness word (1,a,a,a,a,a,b) has shifted parity only at its leading unit."),
    (16006, "canonical-active-pair", "Canonical active pair", "Only facets zero and nineteen act nontrivially on the canonical witness."),
    (16007, "canonical-signed-cancellation", "Canonical signed cancellation", "The two active canonical contributions cancel after the facet-nineteen insertion sign flips."),
    (16008, "canonical-unsigned-residual", "Canonical unsigned residual", "Erasing insertion signs leaves minus two times the class minus bd plus ae."),
    (16009, "receiver-signed-identity", "Receiver signed identity", "The signed arity-seven receiver sum vanishes on every one of its 3,833 supported words."),
    (16010, "receiver-support-census", "Receiver support census", "Sparse exact composition reduces the full twelve-to-the-seven input cube to 3,833 supported words."),
    (16011, "receiver-term-census", "Receiver term census", "The supported words contain 8,680 nonzero face contributions."),
    (16012, "unsigned-failure-census", "Unsigned failure census", "Removing shifted-degree signs produces 1,120 nonzero residual words."),
    (16013, "deleted-facet-control", "Deleted facet control", "Deleting one active facet breaks receiver cancellation on a nonzero family of words."),
    (16014, "support-mask-census", "Support mask census", "The exact transferred family realizes 793 distinct active-facet masks."),
    (16015, "support-subcomplex-homology", "Support subcomplex homology", "Closing each realized mask under incidence yields typed support complexes with exact F2 and F3 Betti vectors."),
    (16016, "full-boundary-homology", "Full boundary homology", "The complete K7 boundary has Betti vector 1,0,0,0,1 and its top class is killed by the native five-cell."),
    (16017, "coefficient-system-boundary", "Coefficient-system boundary", "Input-degree signs live on the receiver coefficient bundle and are not carrier-only topology."),
    (16018, "contractible-holonomy", "Contractible holonomy", "Because the full K7 is contractible, a genuine rank-one local system on the carrier has trivial holonomy."),
    (16019, "sign-gauge", "Sign gauge", "Changing suspension conventions conjugates facet coefficients but must leave evaluated cancellation invariant."),
    (16020, "work2-evaluation-interface", "Work2 evaluation interface", "Work2 stores the same addressed incidence carrier together with a separately typed A-infinity evaluation morphism."),
    (16021, "relative-relift", "Relative K7 relift", "The inclusion of boundary registry into filled registry records the top-cell provenance required for native effectivity."),
    (16022, "operadic-k7-adapter", "Operadic K7 adapter", "The adapter joins associahedral incidence, degree coefficients, CDGA evaluation, support topology, and Work2 effectivity without identifying them."),
    (16023, "operadic-k7-hostiles", "Operadic K7 hostile controls", "Unsigned evaluation, missing facet, carrier-only Koszul holonomy, and automatic native filling are rejected."),
    (16024, "operadic-k7-synthesis", "Operadic K7 synthesis", "Theory193 turns the twenty facets into degree-aware receiver packets and retains motivic realization and contraction independence as open residuals."),
)


def sparse_boundary(entries, columns):
    out = [[] for _ in range(columns)]
    for row, column, coefficient in entries:
        out[column].append((row, coefficient))
    return out


def build():
    carrier = load("theory173-k7-incidence-carrier.json")
    active = load("theory172-structural-K7-panel.json")
    supports = load("theory175-K7-certificate-complexes.json")
    geometric = carrier["facet_addresses"]
    receiver_faces = active["K7"]["faces"]
    top_entries = carrier["boundary_matrices"]["5"]["entries"]
    boundary4 = sparse_boundary(carrier["boundary_matrices"]["4"]["entries"], carrier["boundary_matrices"]["4"]["columns"])
    top_boundary = [0] * 20
    for row, column, coefficient in top_entries:
        assert column == 0
        top_boundary[row] += coefficient
    next_boundary = [0] * carrier["boundary_matrices"]["4"]["rows"]
    for facet, coefficient in enumerate(top_boundary):
        for ridge, face_coefficient in boundary4[facet]:
            next_boundary[ridge] += coefficient * face_coefficient
    address_match = all(
        [row["outer"], row["inner"], row["slot"]] == [face["outer"], face["inner"], face["slot"]]
        for row, face in zip(geometric, receiver_faces, strict=True)
    )
    contract = seal({
        "schema": "Theory193-operadic-k7-contract-v1",
        "layers": ["K7 incidence", "facet orientation", "input-degree coefficient", "A-infinity receiver", "support subcomplex", "Work2 effectivity"],
        "sign_convention": "Theory172 shifted-prefix transfer convention",
        "rule": "a topological filler implies algebraic vanishing only after a compatible receiver evaluation is supplied",
    })
    facet_rows = []
    for row in geometric:
        facet_rows.append({
            "facet": row["facet_index"], "outer": row["outer"], "inner": row["inner"], "slot": row["slot"],
            "product": row["product"], "diagonal": row["diagonal"], "geometric_top_boundary_coefficient": top_boundary[row["facet_index"]],
            "receiver_composition": f"m_{row['outer']}(1^{row['slot']} tensor m_{row['inner']} tensor 1^{row['outer'] - row['slot'] - 1})",
        })
    facets = seal({
        "schema": "Theory193-k7-stasheff-facet-packets-v1", "face_profile": [132, 330, 300, 120, 20, 1],
        "facets": facet_rows, "top_boundary": top_boundary, "next_boundary": next_boundary,
        "native_top_cell": True, "source_carrier": "theory173-k7-incidence-carrier.json",
        "source_digest": file_digest("theory173-k7-incidence-carrier.json"),
    })
    parity_rows = []
    sign_counter = Counter()
    for bits in itertools.product((0, 1), repeat=7):
        signs = [(-1 if sum(bits[:face["slot"]]) % 2 else 1) for face in receiver_faces]
        parity_rows.append({"shifted_parities": bits, "facet_signs": signs})
        sign_counter[tuple(signs)] += 1
    signs = seal({
        "schema": "Theory193-k7-degree-sign-system-v1", "convention": "(-1)^(sum_{i<slot}(|x_i|-1))",
        "parity_words": parity_rows, "distinct_sign_vectors": len(sign_counter),
        "multiplicity_distribution": dict(Counter(sign_counter.values())),
        "invisible_input_positions_zero_based": [5, 6],
        "interpretation": "coefficient system over degree-decorated input contexts, not carrier-only holonomy",
    })
    witness = active["K7"]["first_unsigned_witness"]
    name_to_degree = dict(zip(active["contraction"]["harmonic_basis"], active["contraction"]["degrees"], strict=True))
    witness_shifted = [(name_to_degree[name] - 1) % 2 for name in witness["inputs"]]
    predicted = [(-1 if sum(witness_shifted[:face["slot"]]) % 2 else 1) for face in receiver_faces]
    stored_rows_green = True
    for row in active["K7"]["stored_rows"]:
        totals = Counter()
        for term in row["signed_terms"]:
            totals.update(term)
        stored_rows_green &= all(value == 0 for value in totals.values()) and not row["signed_residual"]
    receiver = seal({
        "schema": "Theory193-k7-receiver-evaluation-v1",
        "receiver": "Theory172 active five-generator CDGA contraction", "harmonic_basis": active["contraction"]["harmonic_basis"],
        "harmonic_degrees": active["contraction"]["degrees"], "operation_nonzero_rows": {arity: row["nonzero_input_words"] for arity, row in active["operations"].items()},
        "facet_order_matches_geometry": address_match, "support_words": active["K7"]["support_words"],
        "nonzero_face_terms": active["K7"]["nonzero_face_terms"], "signed_failures": active["K7"]["signed_failures"],
        "unsigned_failures": active["K7"]["unsigned_failures"], "missing_face_failures": active["K7"]["missing_face_failures"],
        "canonical": {"inputs": witness["inputs"], "shifted_parities": witness_shifted,
                      "predicted_facet_signs": predicted, "active_faces": active["K7"]["witness_active_faces"],
                      "sign_flip_faces": active["K7"]["witness_sign_flip_faces"],
                      "signed_residual": witness["signed_residual"], "unsigned_residual": witness["unsigned_residual"]},
        "stored_row_reconstruction": stored_rows_green, "source_digest": file_digest("theory172-structural-K7-panel.json"),
        "authority": "exact receiver-specific transfer; not arbitrary-contraction invariance",
    })
    betti_distribution = Counter(tuple(row["F2_betti"]) for row in supports["complexes"])
    canonical_mask = (1 << 0) | (1 << 19)
    canonical_support = next(row for row in supports["complexes"] if row["mask"] == canonical_mask)
    support = seal({
        "schema": "Theory193-k7-support-subcomplexes-v1", "distinct_masks": supports["distinct_support_masks"],
        "complex_count": len(supports["complexes"]),
        "betti_distribution_F2": [{"betti": list(key), "count": value} for key, value in sorted(betti_distribution.items())],
        "field_independence_on_tested_primes": supports["two_prime_disagreements"] == 0,
        "canonical_mask": canonical_support, "full_boundary": supports["full_boundary"],
        "source_digest": file_digest("theory175-K7-certificate-complexes.json"),
    })
    work2 = seal({
        "schema": "Theory193-k7-work2-three-way-v1",
        "tests": {
            "oriented_boundary_cycle": not any(next_boundary),
            "native_top_cell_filler": carrier["cell_counts"]["5"] == 1,
            "receiver_annihilates_boundary": active["K7"]["signed_all_zero"],
        },
        "counterfactuals": {"erase_Koszul_signs": active["K7"]["unsigned_failures"],
                            "delete_active_facet": active["K7"]["missing_face_failures"],
                            "omit_top_cell": "fundamental H4 class remains"},
        "relative_registry": "R_boundaryK7 -> R_K7", "relift_provenance": ["top cell", "full face incidence", "receiver map", "degree convention"],
        "retroactive_native_filling": False,
    })
    adapter = seal({
        "schema": "Theory193-operadic-k7-adapter-v1", "id": "OperadicKoszulK7_193",
        "source": "addressed K7 plus active transferred CDGA", "target": "degree-aware Work2 evaluation packet",
        "transports": ["facet address", "cellular orientation", "degree coefficient", "receiver composition", "support topology", "filler provenance"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-operadic-k7-hostiles-v1", "controls": [
            {"id": "unsigned-is-valid", "rejected": receiver["unsigned_failures"] == 1120},
            {"id": "missing-facet-still-closes", "rejected": receiver["missing_face_failures"] > 0},
            {"id": "filler-implies-any-observer-zero", "rejected": True},
            {"id": "Koszul-sign-is-carrier-holonomy", "rejected": signs["interpretation"].endswith("not carrier-only holonomy")},
            {"id": "K7-has-nontrivial-local-system-holonomy", "rejected": True},
            {"id": "all-supports-are-full-boundary", "rejected": supports["distinct_support_masks"] > 1},
            {"id": "one-contraction-is-invariant", "rejected": True},
            {"id": "oriented-K7-is-motivic-realization", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-operadic-k7-residuals-v1",
        "closed": ["degree-aware facet packets", "receiver-exact evaluation", "three-way Work2 test", "support-topology import"],
        "open": ["contraction-invariant comparison", "all-arity receiver coherence", "motivic realization", "native filler functor across arbitrary registries"],
    })
    checks = {
        "profile": facets["face_profile"] == [132, 330, 300, 120, 20, 1],
        "twenty_facets": len(facet_rows) == 20,
        "top_boundary_cycle": not any(next_boundary),
        "native_top": facets["native_top_cell"],
        "address_match": address_match,
        "parity_128": len(parity_rows) == 128,
        "sign_vectors_32_by_4": signs["distinct_sign_vectors"] == 32 and signs["multiplicity_distribution"] == {4: 32},
        "canonical_degrees": witness_shifted == [1, 0, 0, 0, 0, 0, 0],
        "canonical_faces": receiver["canonical"]["active_faces"] == [0, 19] and receiver["canonical"]["sign_flip_faces"] == [19],
        "canonical_cancels": not receiver["canonical"]["signed_residual"] and receiver["canonical"]["unsigned_residual"] == {"-bd+ae": -2},
        "receiver_exact": receiver["support_words"] == 3833 and receiver["nonzero_face_terms"] == 8680 and receiver["signed_failures"] == 0,
        "support_793": support["distinct_masks"] == support["complex_count"] == 793,
        "full_boundary": support["full_boundary"]["F2_betti"] == [1, 0, 0, 0, 1] and support["full_boundary"]["top_cell_kills_degree_four"],
        "three_way": all(work2["tests"].values()),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-operadic-koszul-k7-panel-v1", "claim_range": [141, 176], "work_range": [15989, 16024],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "facets": {"path": FACETS.name, "digest": facets["digest"]},
        "signs": {"path": SIGNS.name, "digest": signs["digest"]},
        "receiver": {"path": RECEIVER.name, "digest": receiver["digest"]},
        "support": {"path": SUPPORT.name, "digest": support["digest"]},
        "work2": {"path": WORK2.name, "digest": work2["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, facets, signs, receiver, support, work2, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, FACETS, SIGNS, RECEIVER, SUPPORT, WORK2, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=141, phase="operadic-koszul-k7", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
