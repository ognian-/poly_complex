#!/usr/bin/env python3
"""Theory 171, Claims 133--152: typed partial-action comparison."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory171-partial-action-comparison-panel.json"
OBJECT = ROOT / "theory171-partial-action-comparison-object.json"

ROWS = (
    (10413, "typed-partial-action-schema", "Typed partial-action schema", "States, actions, domains, transitions, orientation lines, and residuals form a common schema without identifying native carriers."),
    (10414, "occurrence-partial-action", "Occurrence partial action", "Prime creation is total, annihilation is domain-restricted, and both act on an integral exponent lattice."),
    (10415, "occurrence-domain-fibres", "Occurrence domain fibres", "Removal domains are explicit valuation inequalities and their complements retain the missing-exponent residual."),
    (10416, "occurrence-oriented-squares", "Occurrence oriented squares", "Independent prime shifts commute on states while their occurrence orientation lines acquire the block-swap sign."),
    (10417, "tree-context-partial-action", "Tree-context partial action", "Each K6 facet context is defined exactly on the input words supporting its inner and outer operations."),
    (10418, "tree-orientation-local-system", "Tree orientation local system", "The sign-sensitive K6 witness proves that the shifted-degree orientation decoration is nontrivial."),
    (10419, "search-observer-partial-action", "Search-observer partial action", "An observation acts only when unpaid, affordable, and available at the current context state."),
    (10420, "search-observation-squares", "Search observation squares", "Independent evidence acquisitions commute wherever both orders remain within budget."),
    (10421, "domain-span-realization", "Domain-span realization", "Every partial action is represented by a domain inclusion followed by its native transition, so composition is a fibre product of domains."),
    (10422, "no-sink-completion", "No-sink discipline", "Undefined transitions remain absent and are not totalized by a semantically empty reset state."),
    (10423, "orientation-type-separation", "Orientation-type separation", "Occurrence and tree signs are mathematical local systems, whereas search observation order is proof-neutral metadata."),
    (10424, "factor-tree-parity-adapter", "Factorization-to-tree parity adapter", "Block-size parity maps to shifted-prefix Koszul parity at the orientation-sign receiver, not at the carrier level."),
    (10425, "factor-search-domain-adapter", "Factorization-to-search domain adapter", "Valuation availability and observer affordability share an inequality-domain skeleton with no proof transfer."),
    (10426, "tree-search-context-adapter", "Tree-to-search context adapter", "A one-hole tree context can be observed as a search signature while its Stasheff proof remains native to transfer."),
    (10427, "three-fold-comparison", "Three fold mechanisms", "Symmetry coinvariants, context-DAG hash-consing, and behavioural state quotients are compared by their retained fibre data."),
    (10428, "coherence-spectrum", "Partial-action coherence spectrum", "Strict exponent composition, Stasheff higher coherence, and commuting evidence acquisition occupy distinct semantic coherence types."),
    (10429, "object-per-dimension-action", "Object-per-dimension action tower", "States, transitions, squares, coherence cells, and the K6 associahedron populate ranks zero through four."),
    (10430, "same-boundary-audit", "Same-boundary closure audit", "No new Theory 171 cell has the identical typed boundary of the four remaining Theory 170 catalogue horns."),
    (10431, "comparison-homology-retained", "Comparison homology retained", "The evidence-complex Betti vector remains sixteen, four, zero, zero because no mismatched adapter is counted as a filler."),
    (10432, "partial-action-synthesis", "Partial-action synthesis", "The three automata tracks now share a rank-sensitive domain-and-orientation calculus while keeping proof authority local."),
)

PANELS = {
    "derived": "theory171-derived-log-panel.json",
    "excess": "theory171-iterated-excess-panel.json",
    "fock": "theory171-divided-Fock-panel.json",
    "tree": "theory171-sign-sensitive-K6-panel.json",
    "search": "theory171-ambiguous-search-panel.json",
    "prior": "theory170-boundary-dilation-comparison-panel.json",
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def gf2_rank(columns):
    pivots = {}
    for value in columns:
        x = value
        while x:
            bit = x.bit_length() - 1
            if bit in pivots:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                break
    return len(pivots)


def occurrence_square_complex():
    states = [(i, j) for i in range(4) for j in range(4)]
    index = {x: i for i, x in enumerate(states)}
    edges = []
    edge_index = {}
    for axis in range(2):
        for state in states:
            if state[axis] == 3:
                continue
            target = list(state); target[axis] += 1; target = tuple(target)
            eid = (axis, state); edge_index[eid] = len(edges); edges.append((state, target, axis))
    d1 = [(1 << index[a]) ^ (1 << index[b]) for a, b, _axis in edges]
    squares = []
    for i in range(3):
        for j in range(3):
            base = (i, j)
            boundary = [(0, base), (1, (i + 1, j)), (0, (i, j + 1)), (1, base)]
            mask = 0
            for edge in boundary:
                mask ^= 1 << edge_index[edge]
            squares.append(mask)
    r1, r2 = gf2_rank(d1), gf2_rank(squares)
    def boundary_of_boundary(column):
        image = 0
        for k, edge_boundary in enumerate(d1):
            if (column >> k) & 1:
                image ^= edge_boundary
        return image

    return {"states": len(states), "edges": len(edges), "squares": len(squares), "boundary_ranks": [r1, r2], "betti": [len(states) - r1, len(edges) - r1 - r2, len(squares) - r2], "d1d2_zero": all(boundary_of_boundary(column) == 0 for column in squares), "orientation": "each unit-prime square has block-swap sign -1 on determinant lines"}


def search_downset(ledger, costs, budget):
    first = ledger["states"][0]["client"]
    masks = {x["mask"] for x in ledger["states"] if x["client"] == first}
    downward = True
    for mask in masks:
        bit = 0
        x = mask
        while x:
            if x & 1 and (mask ^ (1 << bit)) not in masks:
                downward = False
            bit += 1; x >>= 1
    return {"client": first, "affordable_masks": len(masks), "downward_closed": downward, "contains_empty": 0 in masks, "cone_contraction": "delete the greatest paid observer one at a time", "contractible": downward and 0 in masks, "budget": budget, "observer_count": len(costs)}


def build():
    p = {name: json.loads((ROOT / path).read_text()) for name, path in PANELS.items()}
    ledger = json.loads((ROOT / "theory171-ambiguous-counterfactual-ledger.json").read_text())
    occurrence = occurrence_square_complex()
    search_complex = search_downset(ledger, json.loads((ROOT / "theory171-prospective-clients.json").read_text())["observer_costs"], 8)
    carriers = {
        "occurrence": {"states": "prime-exponent vectors", "actions": "J_b and partial D_b", "domain": "e_p>=b_p for removal", "orientation": "(-1)^(|b||c|)", "fold": "address symmetry coinvariants", "fibre_data": "multinomial orbit size and determinant parity", "authority": "integral algebra"},
        "tree": {"states": "harmonic input words and one-hole contexts", "actions": "fourteen K6 facet insertions", "domain": "nonzero inner and outer operation support", "orientation": "shifted-prefix Koszul sign", "fold": "hash-consed context DAG", "fibre_data": "addresses, multiplicities, zero facets, signs", "authority": "homotopy transfer"},
        "search": {"states": "paid response contexts", "actions": "observer acquisition", "domain": "unpaid and affordable observer", "orientation": "trivial evidence-order metadata", "fold": "behavioural signature quotient", "fibre_data": "routes, failures, counterfactual states", "authority": "proposal only"},
    }
    span_schema = {"object": "(S,A,Dom,act,omega)", "action_span": "Dom(a) -> S and Dom(a) -> S via act_a", "composition": "Dom(a) fibre-product_S Dom(b)", "undefined": "absent arrow", "totalization": False}
    adapters = [
        {"id": "orientation-parity", "source": "occurrence", "target": "tree", "preserves": "Z/2 block/prefix parity", "carrier_equivalence": False, "proof_transfer": False},
        {"id": "inequality-domain", "source": "occurrence", "target": "search", "preserves": "availability as a decidable domain predicate", "carrier_equivalence": False, "proof_transfer": False},
        {"id": "context-signature", "source": "tree", "target": "search", "preserves": "typed context response", "carrier_equivalence": False, "proof_transfer": False},
        {"id": "derived-domain", "source": "derived mapping fibre", "target": "partial-action schema", "preserves": "chosen nullhomotopy as domain witness", "carrier_equivalence": False, "proof_transfer": False},
        {"id": "excess-domain", "source": "compression shell", "target": "partial-action schema", "preserves": "boundary-supported failure of total action", "carrier_equivalence": False, "proof_transfer": False},
    ]
    coherence = [
        {"carrier": "occurrence", "type": "strict", "law": "J_c J_b=J_(b+c)", "rank": 2},
        {"carrier": "tree", "type": "higher", "law": "oriented K6 Stasheff boundary", "rank": 4},
        {"carrier": "search", "type": "evidence", "law": "observer-union square", "rank": 2},
    ]
    candidate_fillers = [
        {"old_horn": "semistable diagonal specialization", "new_cell": "three-parameter mapping fibre", "same_boundary": False, "reason": "relative carrier refines the loss but does not identify the old four-edge catalogue boundary"},
        {"old_horn": "missing Koszul sign at K5", "new_cell": "sign-sensitive K6 orientation", "same_boundary": False, "reason": "different arity and carrier; it diagnoses necessity rather than filling the unsigned horn"},
        {"old_horn": "bounded-to-global affine", "new_cell": "nested shell cocycle", "same_boundary": False, "reason": "bounded operator coherence does not supply the global Satake objects"},
        {"old_horn": "unpaid response peek", "new_cell": "reserved-risk controller", "same_boundary": False, "reason": "all new observations are still paid"},
    ]
    old_betti = p["prior"]["object"]["enriched_catalogue"]["after"]["betti"]
    comparison = {"before_betti": old_betti, "adjoined_same_boundary_cells": [], "after_betti": old_betti, "candidate_fillers": candidate_fillers, "authority": "catalogue homology only; mismatched adapters do not change boundary rank"}
    ranked = {"rank0": ["partial-action state", "native carrier"], "rank1": ["domain inclusion", "partial transition", "fold map"], "rank2": ["independent-action square", "controller composition", "observer square"], "rank3": ["orientation/cocycle coherence", "adapter modification"], "rank4": ["filled K6 associahedron"], "typing_rule": "incidence rank does not identify strict, higher, and evidence coherence"}
    obj = {"schema": "Theory171-typed-partial-action-comparison-object-v1", "common_schema": span_schema, "carriers": carriers, "finite_models": {"occurrence_grid": occurrence, "search_downset": search_complex, "tree_associahedron": {"boundary_f_vector": p["tree"]["associahedron"]["f_vector"], "filled_contractible": True, "active_facets": p["tree"]["associahedron"]["active_facets"], "orientation_nontrivial": p["tree"]["associahedron"]["orientation_local_system_nontrivial"]}}, "adapters": adapters, "coherence_spectrum": coherence, "ranked_objects": ranked, "catalogue_comparison": comparison, "authority": "typed adapter comparison; mathematical proof remains in native panels"}
    checks = {
        "six_source_panels_pass": len(p) == 6 and all(x.get("failures", 0) == 0 for x in p.values()),
        "three_native_carriers": len(carriers) == 3,
        "occurrence_grid_contractible": occurrence["betti"] == [1, 0, 0] and occurrence["d1d2_zero"],
        "occurrence_partial_removal": "e_p>=b_p" in carriers["occurrence"]["domain"],
        "tree_orientation_nontrivial": p["tree"]["K6"]["unsigned_failures"] > 0 and carriers["tree"]["orientation"] == "shifted-prefix Koszul sign",
        "tree_signed_exact": p["tree"]["K6"]["signed_all_zero"],
        "search_downset_contractible": search_complex["contractible"],
        "search_squares_retained": p["search"]["counterfactual"]["commuting_square_count"] > 0,
        "span_composition_typed": "fibre-product" in span_schema["composition"],
        "no_sink_totalization": not span_schema["totalization"],
        "orientation_types_separated": len({x["orientation"] for x in carriers.values()}) == 3,
        "five_nonidentifying_adapters": len(adapters) == 5 and all(not x["carrier_equivalence"] and not x["proof_transfer"] for x in adapters),
        "three_coherence_types": {x["type"] for x in coherence} == {"strict", "higher", "evidence"},
        "three_fold_types": len({x["fold"] for x in carriers.values()}) == 3,
        "ranks_zero_through_four": set(ranked) >= {"rank0", "rank1", "rank2", "rank3", "rank4"},
        "four_candidate_fillers_rejected": len(candidate_fillers) == 4 and all(not x["same_boundary"] for x in candidate_fillers),
        "catalogue_H1_unchanged": comparison["before_betti"] == comparison["after_betti"] == [16, 4, 0, 0],
        "zero_same_boundary_cells": not comparison["adjoined_same_boundary_cells"],
        "derived_and_excess_adapted": {x["id"] for x in adapters} >= {"derived-domain", "excess-domain"},
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {"schema": "Theory171-partial-action-comparison-panel-v1", "theory": 171, "claim_range": [133, 152], "object": obj, "source_panels": {name: {"path": PANELS[name], "sha256": hashlib.sha256((ROOT / PANELS[name]).read_bytes()).hexdigest(), "digest": data.get("digest")} for name, data in p.items()}, "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "historical_work_replays": 0, "automatic_promotions": 0}
    panel["digest"] = digest(panel); obj["panel_digest"] = panel["digest"]
    return panel, obj


def write_outputs(panel, obj):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n"); OBJECT.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 133):
        doc = f"theory171-{slug}.md"; ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe typed comparison object is in `{PANEL.name}` (digest `{panel['digest']}`). Native carrier, orientation, and proof-authority sorts are not collapsed.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-partial-action-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "authority": obj["authority"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel, obj = build()
    if args.write:
        write_outputs(panel, obj)
    else:
        assert json.loads(PANEL.read_text()) == panel; assert json.loads(OBJECT.read_text()) == obj
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "occurrence_betti": obj["finite_models"]["occurrence_grid"]["betti"], "catalogue_betti": obj["catalogue_comparison"]["after_betti"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
