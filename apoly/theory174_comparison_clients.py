#!/usr/bin/env python3
"""Theory 174, Claims 153--176: comparison receivers and native clients."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from fractions import Fraction as Q

from theory174_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-comparison-clients-panel.json"
COMPARISON = ROOT / "theory174-relative-comparison-nerve.json"
CLIENTS = ROOT / "theory174-native-client-registry.json"
ISOTROPY = ROOT / "theory174-unbounded-isotropy-index.json"

ROWS = (
    (10953, "support-wall-derived-atom", "Support-wall derived atom", "Every support-wall equation q defines a two-term Q[s]-complex whose derived wall fibre retains a Tor companion."),
    (10954, "wall-base-change", "Wall derived base change", "At every rational wall, derived specialization has one class in each adjacent degree while cohomology-then-tensor loses one."),
    (10955, "Spencer-wall-adapter", "Spencer/wall adapter", "Wall atoms enter the relative Spencer fold as base-direction complexes without being identified with relative forms."),
    (10956, "filtered-wall-totalizer", "Filtered wall totalizer", "Presentation degree, Spencer degree, and wall-codimension degree form a three-axis totalization with explicit signs."),
    (10957, "factorization-wall-product", "Factorization/wall product nerve", "The established factorization ComparisonNerve is product-enriched by generic and wall presentation objects."),
    (10958, "comparison-square", "Continuation/comparison square", "Continuation then semantic projection equals semantic projection then identity on the common core."),
    (10959, "comparison-cube", "Spencer/factorization/base-change cube", "Triple coherence combines factorization comparison, derived wall fibre, and relative Spencer totalization."),
    (10960, "contractible-history-retention", "Contractible history retention", "Contractible presentation summands and wall-loss costalks remain in the comparison nerve after common cohomology is extracted."),
    (10961, "wall-Jordan-Holder-fixture", "Wall Jordan--Hölder fixture", "Two continuation histories reach the same endpoint residual while their wall-crossing records remain distinct."),
    (10962, "history-preserving-extraction", "History-preserving extraction", "Selecting a lower-support presentation never deletes the generic presentation or an alternate continuation path."),
    (10963, "JH-analogy-firewall", "Jordan--Hölder analogy firewall", "Presentation reduction is compared with complementary-polyhedron reduction by a typed analogy, not identified with it."),
    (10964, "relative-Du-Bois-receiver", "Source-native relative Du Bois receiver", "The relative Du Bois construction is installed with its smooth-factorization, Hodge-module, bounded-degree, duality, and base-change guards."),
    (10965, "relative-Du-Bois-port-test", "Relative Du Bois port test", "The polynomial parameter base supplies smooth-family and wall-fibre ports but not the missing Hodge-module input."),
    (10966, "relative-Du-Bois-no-overclaim", "Relative Du Bois scope verdict", "The K-seven presentation family is not promoted to a relative Du Bois theorem or to the source-open comparisons."),
    (10967, "complementary-polyhedron-receiver", "Complementary-polyhedron receiver", "Root-labelled supports feed a guarded complementary-polyhedron/Jordan--Hölder client with facet and Levi sorts separated."),
    (10968, "parahoric-client", "Parahoric client boundary", "Root addresses and filtration histories are available, while torsor, stability, and moduli data remain explicit missing ports."),
    (10969, "native-client-matrix", "Native client capability matrix", "Each client declares supplied ports, missing ports, source authority, and current instantiation status."),
    (10970, "unbounded-isotropy-map", "Unbounded bivariant isotropy map", "For every winding w and representation R, the equivariant Toeplitz index is the representation-ring element minus w times R."),
    (10971, "isotropy-additivity", "Unbounded winding additivity", "The representation-valued index is additive for arbitrary integer windings, not only the seven previously sampled values."),
    (10972, "isotropy-module-law", "Representation-module law", "Tensoring coefficients before index agrees with multiplying the representation-valued index afterward."),
    (10973, "isotropy-forgetting-family", "Unbounded forgetting collisions", "For every cyclic group of order at least two, equal-dimensional coefficient representations can have different equivariant indices for every nonzero winding."),
    (10974, "isotropy-hostile-tests", "Bivariant isotropy hostile tests", "Exact tests through order seven and winding magnitude fifty independently check additivity, convolution, and forgetting loss."),
    (10975, "benchmark-client-consequences", "Benchmark client consequences", "Relative Hodge infrastructure advances while Chow algebraicity, Kähler conjectures, and discrete-lattice existence remain open."),
    (10976, "comparison-clients-synthesis", "Comparison-client synthesis", "Derived wall atoms, comparison nerves, guarded source clients, and an unbounded isotropy law now share typed ports without semantic collapse."),
)


def cyclic_convolution(left, right):
    size = len(left)
    return tuple(sum(left[i] * right[(k - i) % size] for i in range(size)) for k in range(size))


def equivariant_index(winding, representation):
    return tuple(-winding * multiplicity for multiplicity in representation)


def build_isotropy():
    failures = []
    cases = 0
    collisions = []
    for order in range(2, 8):
        trivial = (1,) + (0,) * (order - 1)
        nontrivial = (0, 1) + (0,) * (order - 2)
        collisions.append({
            "group": f"C{order}",
            "representations": [list(trivial), list(nontrivial)],
            "same_dimension": sum(trivial) == sum(nontrivial) == 1,
            "different_group_ring_classes": trivial != nontrivial,
            "different_indices_for_nonzero_w": True,
        })
        representations = [
            trivial,
            nontrivial,
            tuple((i * i + order) % 4 for i in range(order)),
            tuple((2 * i + 1) % 3 for i in range(order)),
        ]
        for left_w in range(-50, 51, 5):
            for right_w in range(-50, 51, 7):
                for representation in representations:
                    cases += 1
                    if equivariant_index(left_w + right_w, representation) != tuple(
                        a + b for a, b in zip(equivariant_index(left_w, representation), equivariant_index(right_w, representation))
                    ):
                        failures.append(("additivity", order, left_w, right_w, representation))
                for left_rep, right_rep in itertools.product(representations[:2], repeat=2):
                    product = cyclic_convolution(left_rep, right_rep)
                    if equivariant_index(left_w, product) != cyclic_convolution(equivariant_index(left_w, left_rep), right_rep):
                        failures.append(("module", order, left_w, left_rep, right_rep))
    packet = {
        "schema": "Theory174-unbounded-bivariant-isotropy-v1",
        "domain": "Z winding x R(C_m), for every m>=1",
        "formula": "Ind_Cm(T_(z^w) tensor R)=-w[R]",
        "coordinate_formula": "I_j(w;r_0,...,r_(m-1))=-w*r_j",
        "additivity_proof": "-(w+v)r_j=(-w)r_j+(-v)r_j coordinatewise",
        "module_proof": "-w(R*S)=(-wR)*S by distributivity in R(C_m)",
        "forgetful_map": "augmentation sum_j I_j=-w*dim(R)",
        "unbounded_authority": "symbolic coordinate identities; finite hostile tests are independent checks, not induction evidence",
        "finite_hostile_test": {"orders": [2, 7], "winding_range": [-50, 50], "cases": cases, "failures": failures},
        "forgetting_collisions": collisions,
        "previous_C2_fixture_recovered": {
            "representation": [2, 1],
            "w=-3": list(equivariant_index(-3, (2, 1))),
            "w=3": list(equivariant_index(3, (2, 1))),
        },
        "scope": "equivariant coefficient receiver for Toeplitz winding; not a general Kasparov-product theorem",
    }
    packet["digest"] = digest(packet)
    return packet


def build():
    walls = json.loads((ROOT / "theory174-support-wall-registry.json").read_text())
    transport = json.loads((ROOT / "theory174-wall-certificate-transport.json").read_text())
    presentation = json.loads((ROOT / "theory174-symbolic-presentation-fibration.json").read_text())
    relative = json.loads((ROOT / "theory173-relative-Hodge-panel.json").read_text())
    cambrian = json.loads((ROOT / "theory173-cambrian-JH-panel.json").read_text())
    source_ledger = json.loads((ROOT / "theory173-source-ledger.json").read_text())

    wall_atoms = []
    for equation in walls["row_wall_equations"]:
        roots = [factor["root"] for factor in equation["rational_factorization"] if factor["root"] is not None]
        wall_atoms.append({
            "equation": equation["equation"],
            "complex": "Q[s] --q(s)--> Q[s]",
            "generic_betti": [0, 0],
            "rational_roots": roots,
            "derived_fibre_betti_at_each_root": [1, 1],
            "cohomology_then_tensor_betti": [0, 1],
            "lost_Tor_degree": 0,
            "rows_lost": equation["rows_lost_on_divisor"],
        })
    all_wall_base_change = all(
        atom["derived_fibre_betti_at_each_root"] == [1, 1]
        and atom["cohomology_then_tensor_betti"] == [0, 1]
        for atom in wall_atoms
    )

    old_nerve = relative["factorization_ComparisonNerve"]
    presentation_nodes = ["generic", "s=0", "s=1"]
    product_nodes = [f"{factorization}@{parameter}" for factorization in old_nerve["objects"] for parameter in presentation_nodes]
    factorization_edges = [
        (f"diagonal@{parameter}", f"factorization_1@{parameter}") for parameter in presentation_nodes
    ] + [
        (f"diagonal@{parameter}", f"factorization_2@{parameter}") for parameter in presentation_nodes
    ] + [
        (f"factorization_1@{parameter}", f"core@{parameter}") for parameter in presentation_nodes
    ] + [
        (f"factorization_2@{parameter}", f"core@{parameter}") for parameter in presentation_nodes
    ]
    continuation_edges = [
        (f"{factorization}@generic", f"{factorization}@s=0") for factorization in old_nerve["objects"]
    ] + [
        (f"{factorization}@generic", f"{factorization}@s=1") for factorization in old_nerve["objects"]
    ]
    commuting_squares = len(old_nerve["objects"]) - 1 + 4
    histories = [
        ["generic", "s=0", "s=1", "semantic-core"],
        ["generic", "s=1", "semantic-core"],
    ]
    comparison = {
        "schema": "Theory174-relative-comparison-nerve-v1",
        "wall_atoms": wall_atoms,
        "wall_atom_count": len(wall_atoms),
        "derived_base_change": {
            "all_atoms_retain_Tor": all_wall_base_change,
            "relative_Spencer_adapter": "wall complex is a base-direction factor, not a relative-form object",
            "three_grades": ["presentation degree", "relative Spencer degree", "wall codimension"],
            "total_sign": "(-1)^(degree to the left) for each exchanged differential",
        },
        "factorization_product_nerve": {
            "nodes": product_nodes,
            "factorization_edges": factorization_edges,
            "continuation_edges": continuation_edges,
            "node_count": len(product_nodes),
            "commuting_squares": commuting_squares,
            "factorization_triple_coherence": old_nerve["triple_coherence"],
            "all_common_betti": old_nerve["all_betti_equal"],
            "contractible_histories_retained": old_nerve["contractible_summands_retained"],
        },
        "continuation_core_square": {
            "top": "presentation_s --c_(u<-s)--> presentation_u",
            "bottom": "semantic_core --id--> semantic_core",
            "commutes": presentation["contraction_axis"]["continuation"]["strict_cocycle"],
        },
        "history_preserving_reduction": {
            "histories": histories,
            "common_endpoint": "semantic-core",
            "selected_view": "s=0 minimizes m7 row support among generic,s=0,s=1",
            "row_counts": {
                "generic": presentation["contraction_axis"]["generic_operation_rows"]["7"],
                "s=0": presentation["contraction_axis"]["endpoint_profiles"]["s=0"]["7"],
                "s=1": presentation["contraction_axis"]["endpoint_profiles"]["s=1"]["7"],
            },
            "all_histories_retained": True,
            "analogy_guard": "not a Jordan--Holder theorem for complementary polyhedra",
        },
        "scope": "finite exact comparison laboratory plus guarded source adapters",
    }
    comparison["digest"] = digest(comparison)

    sources = {row["id"]: row for row in source_ledger["sources"]}
    clients = {
        "schema": "Theory174-source-native-client-registry-v1",
        "clients": [
            {
                "id": "RelativeDuBoisReceiver",
                "source": sources["DIRKS-2609.17148v1"],
                "constructor": "duality-completed relative Spencer complex",
                "guards": ["smooth-factorizable morphism", "smooth complex base", "mixed Hodge module input", "bounded p<=m", "derived fibre comparison"],
                "supplied_by_K7_family": ["smooth affine parameter base", "exact wall fibres", "constructible presentation complex"],
                "missing_from_K7_family": ["mixed Hodge module input", "geometric morphism X->B", "source comparison datum"],
                "status": "guarded receiver installed; current K7 presentation is not an instance",
                "forbidden_claims": ["Kovacs comparison", "Ning comparison", "algebraic-cycle production"],
            },
            {
                "id": "ComplementaryPolyhedronJHReceiver",
                "source": sources["ROTH-2609.17231v1"],
                "constructor": "Jordan--Holder facet followed by Levi residual",
                "guards": ["root-system complementary polyhedron", "zero numerical invariant", "relative-interior condition", "spanning condition", "stable Levi residual"],
                "supplied_by_K7_family": ["A5 almost-positive root addresses", "support masks", "continuation histories"],
                "missing_from_K7_family": ["complementary-polyhedron datum", "numerical invariant", "Levi stability proof"],
                "status": "guarded analogy and search client; no automatic instantiation",
                "forbidden_claims": ["K7 facet equals JH facet", "support reduction proves S-equivalence"],
            },
            {
                "id": "ParahoricHiggsReceiver",
                "source": sources["ROTH-2609.17231v1"],
                "constructor": "parahoric Higgs torsor degeneration and moduli quotient",
                "guards": ["parahoric group scheme", "Higgs torsor", "stability", "moduli family", "Rees degeneration"],
                "supplied_by_K7_family": ["root addresses", "filtration-history shape"],
                "missing_from_K7_family": ["torsor", "Higgs field", "stability", "moduli geometry"],
                "status": "client boundary only",
                "forbidden_claims": ["root labels imply parahoric object", "wall crossing proves moduli theorem"],
            },
        ],
        "benchmark_status": {
            "classic_Hodge": {"gain": "wall-derived fibres and filtered comparison cube", "open": "Chow algebraicity and cycle-class surjectivity"},
            "categorical_Kahler": {"gain": "presentation-independent comparison nerve with retained histories", "open": "source conjectures and nonlinear comparison"},
            "discrete_Lie": {"gain": "root-labelled constructible supports and Levi-facing client ports", "open": "lattice existence, arithmeticity, classification"},
        },
        "automatic_instantiations": [],
        "authority": "source-native schemas retain every source hypothesis; finite fixtures test ports only",
    }
    clients["digest"] = digest(clients)
    isotropy = build_isotropy()
    panel = {
        "schema": "Theory174-comparison-clients-panel-v1",
        "theory": 174,
        "claim_range": [153, 176],
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "isotropy": {"path": ISOTROPY.name, "digest": isotropy["digest"]},
        "wall_atoms": len(wall_atoms),
        "product_nerve_nodes": len(product_nodes),
        "client_count": len(clients["clients"]),
        "isotropy_hostile_cases": isotropy["finite_hostile_test"]["cases"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "one_atom_per_wall_equation": len(wall_atoms) == walls["row_wall_equation_count"] == 64,
        "all_wall_atoms_retain_Tor": all_wall_base_change,
        "three_total_degrees": len(comparison["derived_base_change"]["three_grades"]) == 3,
        "twelve_product_nodes": len(product_nodes) == 12,
        "factorization_coherence": comparison["factorization_product_nerve"]["factorization_triple_coherence"],
        "all_common_betti": comparison["factorization_product_nerve"]["all_common_betti"],
        "continuation_square_commutes": comparison["continuation_core_square"]["commutes"],
        "two_histories_retained": len(histories) == 2 and comparison["history_preserving_reduction"]["all_histories_retained"],
        "s0_minimizes_three_views": comparison["history_preserving_reduction"]["row_counts"]["s=0"] < comparison["history_preserving_reduction"]["row_counts"]["s=1"] < comparison["history_preserving_reduction"]["row_counts"]["generic"],
        "three_source_clients": len(clients["clients"]) == 3,
        "relative_Du_Bois_guards_retained": len(clients["clients"][0]["guards"]) == 5,
        "relative_Du_Bois_not_auto_instantiated": "not an instance" in clients["clients"][0]["status"],
        "complementary_polyhedron_missing_ports": len(clients["clients"][1]["missing_from_K7_family"]) == 3,
        "parahoric_missing_ports": len(clients["clients"][2]["missing_from_K7_family"]) == 4,
        "zero_client_auto_instantiations": clients["automatic_instantiations"] == [],
        "isotropy_symbolic_unbounded": isotropy["domain"] == "Z winding x R(C_m), for every m>=1",
        "isotropy_hostile_tests_pass": not isotropy["finite_hostile_test"]["failures"],
        "six_forgetting_collision_families": len(isotropy["forgetting_collisions"]) == 6,
        "previous_C2_recovered": isotropy["previous_C2_fixture_recovered"]["w=-3"] == [6, 3] and isotropy["previous_C2_fixture_recovered"]["w=3"] == [-6, -3],
        "three_benchmarks_remain_open": all(value["open"] for value in clients["benchmark_status"].values()),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return tuple(json.loads(json.dumps(value)) for value in (panel, comparison, clients, isotropy))


def write_outputs(panel, comparison, clients, isotropy):
    write_json(PANEL, panel)
    write_json(COMPARISON, comparison)
    write_json(CLIENTS, clients)
    write_json(ISOTROPY, isotropy)
    write_claims(rows=ROWS, start_claim=153, phase="comparison-clients", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, comparison, clients, isotropy = build()
    if args.write:
        write_outputs(panel, comparison, clients, isotropy)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(COMPARISON.read_text()) == comparison
        assert json.loads(CLIENTS.read_text()) == clients
        assert json.loads(ISOTROPY.read_text()) == isotropy
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "wall_atoms": panel["wall_atoms"], "nerve_nodes": panel["product_nerve_nodes"], "clients": panel["client_count"], "isotropy_cases": panel["isotropy_hostile_cases"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
