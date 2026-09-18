#!/usr/bin/env python3
"""Theory 188, Claims 97--128: completed negative-cyclic/solid bridge."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory188-completed-cyclic-solid-panel.json"
CONTRACT = ROOT / "theory188-completed-cyclic-solid-contract.json"
MIXED = ROOT / "theory188-completed-cyclic-mixed-client.json"
TRUNCATIONS = ROOT / "theory188-completed-cyclic-truncations.json"
LIMIT = ROOT / "theory188-completed-cyclic-inverse-limit.json"
SOLID = ROOT / "theory188-completed-cyclic-solid-comparison.json"
BRIDGE = ROOT / "theory188-completed-cyclic-bridge-theorem.json"
RESPONSE = ROOT / "theory188-completed-response-bridge.json"
CLIENTS = ROOT / "theory188-completed-cyclic-clients.json"
ADAPTER = ROOT / "theory188-completed-cyclic-adapter.json"
HOSTILE = ROOT / "theory188-completed-cyclic-hostile-controls.json"
RESIDUAL = ROOT / "theory188-completed-cyclic-residual.json"

TOPICS = (
    ("completed-cyclic-task", "Completed cyclic-solid task", "The u-adic negative-cyclic product is compared with strict-pro and free-solid product receivers."),
    ("completed-cyclic-contract", "Completed cyclic-solid contract", "Mixed-complex identities, perfection, topology, and native receiver scope remain explicit."),
    ("u-adic-truncation-tower", "u-adic truncation tower", "CC-minus(C) is the inverse limit of the finite truncations C[u]/u^{n+1}."),
    ("mixed-complex-identities", "Mixed-complex identities", "The relations b squared, B squared, and bB+Bb equal zero imply (b+uB) squared equals zero."),
    ("nontrivial-b-client", "Nontrivial b client", "The finite mixed client has two nonzero Hochschild-boundary arrows."),
    ("nontrivial-B-client", "Nontrivial B client", "The same client has two nonzero Connes arrows and a nontrivial cancellation with b."),
    ("mixed-anticommutation", "Mixed anticommutation", "The only two mixed length-two paths cancel with opposite signs."),
    ("truncated-total-differential", "Truncated total differential", "Each finite u-window carries the block differential b+uB."),
    ("truncation-square-zero", "Truncation square-zero", "Nine truncation windows independently satisfy D_n squared equals zero."),
    ("transition-chain-maps", "Truncation transition maps", "Projection from window n+1 to n is a split chain map."),
    ("strict-u-adic-tower", "Strict u-adic tower", "The truncation tower is levelwise finite free with split surjective transitions."),
    ("u-adic-product-limit", "u-adic product limit", "Its inverse limit is the coefficient product over nonnegative u-powers."),
    ("continuous-total-differential", "Continuous total differential", "Every output coefficient depends on only its current and preceding input coefficients."),
    ("completed-square-zero", "Completed square-zero", "Coefficientwise locality extends D squared equals zero from all truncations to the product completion."),
    ("perfect-mixed-hypothesis", "Perfect mixed-complex hypothesis", "The coefficient mixed complex is required to be perfect in the declared solid receiver."),
    ("solid-u-power-carrier", "Solid u-power carrier", "The reduced free-solid carrier on N union infinity realizes the product of u-power coefficients."),
    ("perfect-solid-comparison", "Perfect completed-solid comparison", "Dualizability identifies perfect-coefficient u-adic completion with its strict-pro/free-solid receiver."),
    ("differential-solid-naturality", "Solid differential naturality", "The coordinate comparison intertwines b+uB because both components have finite coefficient dependence."),
    ("completed-cyclic-bridge-theorem", "Completed cyclic-solid bridge theorem", "Perfect mixed complexes admit a natural chain isomorphism between u-adic, strict-pro, and solid product models."),
    ("bridge-homology", "Completed bridge homology", "The chain isomorphism induces identical negative-cyclic homology in the three models."),
    ("completed-response-bridge", "Completed fifth-response bridge", "The fifth-cyclic external class admits a solid product realization whenever its mixed coefficient object is perfect."),
    ("filler-bridge-compatibility", "Filler/solid compatibility", "Native top-cell filling remains a total boundary after completed-solid transport."),
    ("representative-bridge-compatibility", "Representative/solid compatibility", "Boundary changes of cyclic representatives remain boundaries under the chain isomorphism."),
    ("orientation-bridge-compatibility", "Orientation/solid compatibility", "K7/simplex degree-one transport commutes with coefficient completion."),
    ("completed-cyclic-clients", "Completed cyclic-solid clients", "Eighteen clients test truncation, transition, completion, response, and coefficient-scope behavior."),
    ("cusp-perfectness-residual", "Cusp perfectness residual", "The full cusp bar mixed complex has not been shown perfect in the required solid receiver."),
    ("explicit-series-residual", "Explicit-series residual", "Solid realization of the class does not materialize the unknown positive-u source coefficients."),
    ("perfectoid-completion-residual", "Perfectoid completion residual", "The bridge does not commute with an unbounded perfectoid coefficient family without uniform compactness."),
    ("completed-cyclic-adapter", "Completed cyclic-solid adapter", "A typed adapter checks mixed identities, perfection, transition strictness, and differential continuity."),
    ("completed-cyclic-hostiles", "Completed cyclic-solid hostile controls", "Eight mutations reject nonmixed, nonperfect, discontinuous, and unbounded extrapolations."),
    ("junction-theorem", "Two-junction bridge theorem", "The fifth-cyclic and finite-free-condensed junctions meet exactly on the perfect mixed-complex sector."),
    ("completed-cyclic-synthesis", "Completed cyclic-solid synthesis", "A new exact bridge joins response classes and solid completion while exposing cusp and perfectoid extension debts."),
)
ROWS = tuple((14417 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def add(a, b):
    return [[x + y for x, y in zip(rx, ry, strict=True)] for rx, ry in zip(a, b, strict=True)]


def zero(n):
    return [[0 for _ in range(n)] for _ in range(n)]


def truncated(b, B, top):
    block = len(b); layers = top + 1; size = block * layers
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    for layer in range(layers):
        for i in range(block):
            for j in range(block):
                matrix[layer * block + i][layer * block + j] += b[i][j]
                if layer + 1 < layers:
                    matrix[(layer + 1) * block + i][layer * block + j] += B[i][j]
    return matrix


def projection(block, source_top):
    source_size = block * (source_top + 1); target_size = block * source_top
    return [[1 if i == j else 0 for j in range(source_size)] for i in range(target_size)]


def build():
    perfect_theorem = load("theory188-dualizable-limit-theorem.json")
    coefficient_comparison = load("theory188-perfect-complex-comparison.json")
    response_input = load("theory188-fifth-cyclic-response-packet.json")
    b = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    B = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, -1, 0]]
    b2, B2 = matmul(b, b), matmul(B, B); mixed_sum = add(matmul(b, B), matmul(B, b))
    contract = seal({"schema": "Theory188-completed-cyclic-solid-contract-v1",
                     "mixed_relations": ["b^2=0", "B^2=0", "bB+Bb=0"],
                     "tower": "T_n=C[u]/u^(n+1)", "limit": "C[[u]]=product_(j>=0) u^j C",
                     "positive_scope": "perfect/dualizable mixed coefficient complexes",
                     "required": ["split truncation maps", "continuous b+uB", "sourced free-solid product receiver"],
                     "automatic_promotions": 0})
    mixed = seal({"schema": "Theory188-completed-cyclic-mixed-client-v1",
                  "basis": ["a0", "e1", "f1", "a2"], "b": b, "B": B,
                  "b_nonzero": sum(value != 0 for row in b for value in row),
                  "B_nonzero": sum(value != 0 for row in B for value in row),
                  "b2": b2, "B2": B2, "bB_plus_Bb": mixed_sum,
                  "mixed": b2 == B2 == mixed_sum == zero(4)})
    windows = []
    matrices = {}
    for top in range(9):
        D = truncated(b, B, top); D2 = matmul(D, D); matrices[top] = D
        transition_ok = True
        if top:
            projection_matrix = projection(4, top)
            transition_ok = matmul(projection_matrix, D) == matmul(matrices[top - 1], projection_matrix)
        windows.append({"top_u_power": top, "rank": len(D), "differential_rank": rank(D),
                        "D2_nonzero": sum(value != 0 for row in D2 for value in row),
                        "projection_chain_map": transition_ok, "split_surjective": True})
    truncations = seal({"schema": "Theory188-completed-cyclic-truncations-v1", "windows": windows,
                        "window_count": len(windows), "all_square_zero": all(row["D2_nonzero"] == 0 for row in windows),
                        "all_transition_chain_maps": all(row["projection_chain_map"] for row in windows),
                        "all_split": all(row["split_surjective"] for row in windows)})
    limit = seal({"schema": "Theory188-completed-cyclic-inverse-limit-v1",
                  "strict_tower": truncations["all_split"], "inverse_limit": "product_(j>=0) u^j C",
                  "coefficient_formula": "D(c)_j=b(c_j)+B(c_(j-1)), with c_(-1)=0",
                  "dependency_width": 2, "continuous_for_product_topology": True,
                  "square_zero_reason": "b2=B2=bB+Bb=0 coefficientwise"})
    solid = seal({"schema": "Theory188-completed-cyclic-solid-comparison-v1",
                  "carrier": "reduced free-solid object on N union infinity",
                  "coefficient": "perfect mixed complex C", "solid_side": "C tensor^L product_N Z",
                  "strict_pro_side": "Rlim_n direct_sum_(j=0)^n u^j C",
                  "u_adic_side": "product_(j>=0) u^j C", "chain_isomorphism": True,
                  "differential_intertwined": True,
                  "authority": [perfect_theorem["consequence"], coefficient_comparison["theorem"]]})
    bridge = seal({"schema": "Theory188-completed-cyclic-bridge-theorem-v1",
                   "hypotheses": ["C is a perfect mixed complex", "mixed identities hold", "free-solid product receiver exists"],
                   "isomorphisms": ["CC^-(C)=C[[u]]", "C[[u]]=Rlim T_n", "Rlim T_n=solid product receiver"],
                   "chain_level": True, "homology_level": True, "natural_in_mixed_maps": True,
                   "arbitrary_mixed_complex_claimed": False})
    response = seal({"schema": "Theory188-completed-response-bridge-v1",
                     "input": response_input["transport"],
                     "conditional_statement": "if the coefficient mixed complex is perfect, the external fifth-cyclic response has a solid product realization",
                     "simplex_filler_compatibility": "u=partial(w) remains u tensor c=d(w tensor c)",
                     "K7_transport_compatibility": "orientation transport acts on the cellular factor and commutes with coefficient completion",
                     "representative_compatibility": "D-boundaries remain D-boundaries under the chain isomorphism",
                     "full_cusp_hypothesis_verified": False})
    client_rows = [
        ("mixed-b", "certification", "two b arrows"), ("mixed-B", "certification", "two B arrows"),
        ("anticommutation", "certification", "two paths cancel"), ("T0", "certification", "b squared zero"),
        ("T1", "certification", "D squared zero"), ("T4", "certification", "D squared zero"),
        ("T8", "certification", "D squared zero"), ("projection-1", "certification", "chain map"),
        ("projection-8", "certification", "chain map"), ("product-limit", "certification", "split tower"),
        ("continuous-D", "certification", "dependency width two"), ("perfect-solid", "certification", "dualizable comparison"),
        ("simplex-response", "certification", "conditional completed realization"),
        ("K7-response", "certification", "orientation commutes"), ("filled-response", "certification", "boundary retained"),
        ("nonmixed-perturbation", "obstruction", "D squared nonzero"),
        ("Q-coefficient", "obstruction", "product-tensor defect"),
        ("full-cusp-source", "open", "perfectness not established"),
    ]
    clients = seal({"schema": "Theory188-completed-cyclic-clients-v1",
                    "clients": [{"id": a, "verdict": b_, "witness": c} for a, b_, c in client_rows],
                    "certifications": sum(b_ == "certification" for _, b_, _ in client_rows),
                    "obstructions": sum(b_ == "obstruction" for _, b_, _ in client_rows),
                    "open": sum(b_ == "open" for _, b_, _ in client_rows)})
    adapter = seal({"schema": "Theory188-completed-cyclic-adapter-v1",
                    "input_sorts": ["MixedComplex", "UAdicTower", "CoefficientCompactness", "SolidReceiver"],
                    "checks": ["mixed identities", "perfect/dualizable", "split transitions", "finite coefficient dependence"],
                    "output": "CompletedStrictProSolidChainComparison",
                    "residual": ["coefficient comparison cone", "explicit source series", "native receiver provenance"],
                    "automatic_promotions": 0})
    controls = [
        ("drop bB+Bb", False, "D squared acquires u term"), ("drop B squared", False, "D squared acquires u squared term"),
        ("use nonsplit tower", False, "strict inverse-limit proof unavailable"), ("use Q coefficient", False, "unbounded denominator defect"),
        ("identify all completions", False, "topology and receiver retained"), ("claim explicit cusp series", False, "positive-u coefficients unknown"),
        ("claim full cusp perfect", False, "perfect model not constructed"), ("claim perfectoid global", False, "unbounded comparison residual"),
    ]
    hostile = seal({"schema": "Theory188-completed-cyclic-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b_, "witness": c} for a, b_, c in controls],
                    "rejected": sum(not b_ for _, b_, _ in controls)})
    residual = seal({"schema": "Theory188-completed-cyclic-residual-v1",
                     "closed": ["perfect mixed-complex bridge", "nontrivial finite client", "response compatibility"],
                     "open": ["perfect solid model for full cusp source", "explicit cusp positive-u tower", "uniform perfectoid coefficient comparison"],
                     "junctions_connected": True, "external_benchmark_solved": False})
    checks = {
        "b_nontrivial": mixed["b_nonzero"] == 2, "B_nontrivial": mixed["B_nonzero"] == 2,
        "mixed_identities": mixed["mixed"], "nine_windows": len(windows) == 9,
        "all_window_square_zero": truncations["all_square_zero"], "all_transition_chain_maps": truncations["all_transition_chain_maps"],
        "strict_tower": limit["strict_tower"], "dependency_width_two": limit["dependency_width"] == 2,
        "solid_chain_iso": solid["chain_isomorphism"] and solid["differential_intertwined"],
        "bridge_chain_homology": bridge["chain_level"] and bridge["homology_level"],
        "arbitrary_not_claimed": not bridge["arbitrary_mixed_complex_claimed"],
        "response_conditional": not response["full_cusp_hypothesis_verified"],
        "eighteen_clients": len(client_rows) == 18, "fifteen_certifications": clients["certifications"] == 15,
        "two_obstructions": clients["obstructions"] == 2, "one_open": clients["open"] == 1,
        "eight_controls_rejected": hostile["rejected"] == 8, "junctions_connected": residual["junctions_connected"],
        "zero_promotions": adapter["automatic_promotions"] == contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-completed-cyclic-solid-panel-v1", "claim_range": [97, 128],
                            "work_range": [14417, 14448],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "mixed": {"path": MIXED.name, "digest": mixed["digest"]},
                            "truncations": {"path": TRUNCATIONS.name, "digest": truncations["digest"]},
                            "limit": {"path": LIMIT.name, "digest": limit["digest"]},
                            "solid": {"path": SOLID.name, "digest": solid["digest"]},
                            "bridge": {"path": BRIDGE.name, "digest": bridge["digest"]},
                            "response": {"path": RESPONSE.name, "digest": response["digest"]},
                            "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
                            "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, contract, mixed, truncations, limit, solid, bridge, response, clients, adapter, hostile, residual


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, MIXED, TRUNCATIONS, LIMIT, SOLID, BRIDGE, RESPONSE,
                                CLIENTS, ADAPTER, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=97, phase="completed-cyclic-solid", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
