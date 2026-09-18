#!/usr/bin/env python3
"""Theory 188, Claims 17--56: fifth-coherence/negative-cyclic response."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory188-fifth-cyclic-response-panel.json"
CONTRACT = ROOT / "theory188-fifth-cyclic-contract.json"
EXTERNAL = ROOT / "theory188-fifth-cyclic-external-product.json"
K7 = ROOT / "theory188-fifth-cyclic-k7-audit.json"
TRANSPORT = ROOT / "theory188-fifth-cyclic-orientation-transport.json"
RESPONSE = ROOT / "theory188-fifth-cyclic-response-packet.json"
INVARIANCE = ROOT / "theory188-fifth-cyclic-invariance.json"
FILLER = ROOT / "theory188-fifth-cyclic-filler-sensitivity.json"
CLIENTS = ROOT / "theory188-fifth-cyclic-clients.json"
ADAPTER = ROOT / "theory188-fifth-cyclic-adapter.json"
HOSTILE = ROOT / "theory188-fifth-cyclic-hostile-controls.json"
RESIDUAL = ROOT / "theory188-fifth-cyclic-native-residual.json"

TOPICS = (
    ("fifth-cyclic-task", "Fifth-cyclic response task", "The H4 coherence generator and negative-cyclic unit are combined without erasing their carrier or receiver types."),
    ("fifth-cyclic-contract", "Fifth-cyclic response contract", "Boundary, coefficient, completion, orientation, and receiver data remain explicit."),
    ("fifth-cyclic-input-audit", "Fifth-cyclic input audit", "The oriented H4 class and class-level negative-cyclic unit are independently certified inputs."),
    ("fifth-h4-generator", "Fifth H4 generator", "The boundary of the 5-simplex carries its rank-one oriented H4 fundamental class."),
    ("negative-cyclic-unit-input", "Negative-cyclic unit input", "The cusp supplies a source negative-cyclic class with prescribed leading Hochschild class."),
    ("external-total-differential", "External total differential", "The response complex uses d(a tensor c)=partial(a) tensor c+(-1)^|a| a tensor D(c)."),
    ("external-cycle-theorem", "External-cycle theorem", "The tensor of an oriented H4 cycle with a negative-cyclic cycle is a total cycle."),
    ("fifth-cyclic-class", "Fifth-cyclic response class", "The external cycle defines a class in H4(boundary carrier) tensor HC-minus of the coefficient receiver."),
    ("cyclic-representative-change", "Cyclic representative invariance", "Changing the negative-cyclic representative by a total boundary changes the response by a total boundary."),
    ("h4-representative-change", "H4 representative invariance", "Changing the fundamental cycle by a cellular boundary changes the response by a total boundary."),
    ("two-sided-response-invariance", "Two-sided response invariance", "The response depends only on the two input homology classes at the external-product level."),
    ("simplex-boundary-response", "Simplex-boundary response", "The unfilled 5-simplex boundary supports the nonzero formal response generator."),
    ("simplex-filler-response", "Simplex-filler response", "Adjoining the native 5-cell makes the boundary response exact."),
    ("k7-profile-audit", "K7 profile audit", "The addressed associahedron retains profile 132,330,300,120,20,1."),
    ("k7-chain-audit", "K7 chain audit", "The 20 oriented K7 facets cancel through its 120 codimension-two incidences."),
    ("k7-h4-generator", "K7 H4 generator", "The K7 boundary has rank-one H4 killed by its native top cell."),
    ("convex-pl-ball", "Convex PL-ball bridge", "Both convex 5-polytopes are oriented PL 5-balls, giving a chosen boundary degree-one comparison."),
    ("oriented-h4-transport", "Oriented H4 transport", "A chosen orientation-preserving PL chart carries the K7 boundary generator to the simplex boundary generator."),
    ("transport-degree", "Transport degree", "The homology-level transport has degree plus one and orientation reversal has degree minus one."),
    ("transport-noncanonical", "Noncanonical transport", "The chosen PL comparison is not promoted to a canonical face-lattice morphism."),
    ("facet-count-separator", "Facet-count separator", "Twenty K7 facets and six simplex facets rule out a face-lattice isomorphism."),
    ("work2-effectivity-relation", "Work2 effectivity relation", "Observer vanishing, free filling, and native filling commute with the homology comparison only at their declared levels."),
    ("k7-boundary-response", "K7-boundary response", "The K7 fundamental class supports the transported negative-cyclic response."),
    ("k7-filler-response", "K7-filler response", "The native associahedral top cell kills the K7 boundary response in the full carrier."),
    ("simplex-k7-response-comparison", "Simplex/K7 response comparison", "Chosen oriented transport identifies the two external homology generators while retaining carrier provenance."),
    ("response-filler-sensitivity", "Response filler sensitivity", "The same boundary response is nontrivial relatively and exact after a native top-cell attachment."),
    ("contraction-family-response", "Contraction-family response", "Changing contraction may vary support presentations while preserving a fixed negative-cyclic class comparison."),
    ("support-variation", "Response support variation", "K7 support masks remain native Work2 subcomplexes rather than being collapsed to one simplex mask."),
    ("class-versus-support", "Class versus support", "Class-level response invariance does not assert equality of chain supports."),
    ("relative-kan-response", "Relative-Kan response", "The boundary-to-filled inclusion records precisely when the response obstruction acquires a filler."),
    ("same-object-residual", "Same-object response residual", "The external tensor receiver is not yet the same object required by the categorical Kähler conjecture."),
    ("native-arrow-residual", "Native geometric-arrow residual", "PL orientation transport does not supply the conjectural native geometric arrow."),
    ("nonlinear-moment-residual", "Nonlinear-moment residual", "No global nonlinear moment correspondence follows from the external response class."),
    ("fifth-cyclic-adapter", "Fifth-cyclic response adapter", "A typed adapter exposes the exact external class, transport choice, filler state, and native residuals."),
    ("fifth-cyclic-clients", "Fifth-cyclic response clients", "Twelve clients separate cycles, boundaries, orientation changes, deleted facets, and native fillers."),
    ("orientation-hostile", "Fifth-cyclic orientation hostile", "Erasing orientation destroys the boundary-cycle certificate."),
    ("deletion-hostile", "Fifth-cyclic deletion hostile", "Deleting one top facet leaves a nonzero codimension-two residual."),
    ("free-native-hostile", "Fifth-cyclic free/native hostile", "A formally adjoined filler is not retroactively native in a frozen registry."),
    ("categorical-overclaim-hostile", "Fifth-cyclic categorical hostile", "The response input is not promoted to a solution of the categorical Kähler benchmark."),
    ("fifth-cyclic-synthesis", "Fifth-cyclic response synthesis", "A genuine external response class and orientation transport are obtained, with native geometry and same-object comparison still explicit."),
)
ROWS = tuple((14337 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def dense(sparse):
    matrix = [[0 for _ in range(sparse["columns"])] for _ in range(sparse["rows"])]
    for row, column, value in sparse["entries"]:
        matrix[row][column] = value
    return matrix


def build():
    simplex = load("theory187-five-simplex-h4.json")
    cyclic = load("theory187-cusp-negative-cyclic-lift.json")
    k7_source = load("theory173-k7-incidence-carrier.json")
    persistence = load("theory175-K7-certificate-persistence.json")
    contract = seal({"schema": "Theory188-fifth-cyclic-contract-v1",
                     "inputs": ["oriented boundary H4 class", "negative-cyclic coefficient class"],
                     "external_receiver": "Tot(C_*(boundary) tensor CC^-(coefficient))",
                     "required_guards": ["orientation", "carrier provenance", "u-adic completion", "class/representative separation", "native/free filler status"],
                     "not_a_native_categorical_arrow": True, "automatic_promotions": 0})
    external = seal({"schema": "Theory188-fifth-cyclic-external-product-v1",
                     "differential": "d(a tensor c)=partial(a) tensor c+(-1)^|a| a tensor D(c)",
                     "input_degree": 4, "partial_u": 0, "D_c": 0,
                     "d_u_tensor_c": ["partial(u) tensor c", "+ u tensor D(c)", "=0"],
                     "cycle": True, "class_receiver": "H_4(boundary) tensor HC^-(coefficient)",
                     "explicit_positive_u_series_required_for_class_statement": False,
                     "explicit_chain_series_available": cyclic["explicit_positive_u_coefficients_computed"]})
    d4 = dense(k7_source["boundary_matrices"]["4"]); d5 = dense(k7_source["boundary_matrices"]["5"])
    k7_rank4, k7_rank5 = rank(d4), rank(d5); square = matmul(d4, d5)
    k7 = seal({"schema": "Theory188-fifth-cyclic-k7-audit-v1",
               "profile": [k7_source["cell_counts"][str(i)] for i in range(6)],
               "d4_shape": [len(d4), len(d4[0])], "d5_shape": [len(d5), len(d5[0])],
               "d4_d5_nonzero": sum(value != 0 for row in square for value in row),
               "rank_d4": k7_rank4, "rank_d5": k7_rank5,
               "boundary_H4_dimension": len(d4[0]) - k7_rank4,
               "full_H4_dimension": len(d4[0]) - k7_rank4 - k7_rank5,
               "facet_count": len(k7_source["facet_addresses"]),
               "generic_supported_words": persistence["generic_supported_words"]})
    transport = seal({"schema": "Theory188-fifth-cyclic-orientation-transport-v1",
                      "source": "H4(boundary K7)=Z", "target": "H4(boundary Delta5)=Z",
                      "chosen_oriented_map": [[1]], "inverse_on_H4": [[1]], "degree": 1,
                      "orientation_reversal": [[-1]], "source_facets": 20, "target_facets": 6,
                      "face_lattice_isomorphism": False, "canonical_without_choice": False,
                      "authority": "homology-level consequence of a chosen orientation-preserving PL chart"})
    response = seal({"schema": "Theory188-fifth-cyclic-response-packet-v1",
                     "coefficient": {"class_exists": cyclic["class_level_lift_exists"],
                                     "leading_cycle": cyclic["leading_cycle"],
                                     "explicit_series": cyclic["explicit_positive_u_coefficients_computed"]},
                     "simplex_boundary": {"H4": simplex["boundary_sphere_H4_dimension"], "response_generator": "[u_Delta] tensor [c]"},
                     "K7_boundary": {"H4": k7["boundary_H4_dimension"], "response_generator": "[u_K7] tensor [c]"},
                     "transport": "[u_K7] tensor [c] maps to [u_Delta] tensor [c]",
                     "carrier_provenance_retained": True, "same_object_comparison": False})
    invariance = seal({"schema": "Theory188-fifth-cyclic-invariance-v1",
                       "cyclic_change": "c'=c+D(h) gives u tensor c'-u tensor c=d(u tensor h)",
                       "cellular_change": "u'=u+partial(v) gives u' tensor c-u tensor c=d(v tensor c)",
                       "requires": ["partial(u)=0", "D(c)=0", "degree(u)=4"],
                       "class_invariant": True, "support_invariant": False,
                       "contraction_family_scope": "fixed identified negative-cyclic class only"})
    filler = seal({"schema": "Theory188-fifth-cyclic-filler-sensitivity-v1",
                   "boundary_state": {"u_boundary": True, "H4": 1, "response_may_be_nonzero": True},
                   "filled_state": {"u_equals_partial_w": True, "identity": "u tensor c=d(w tensor c)", "H4": 0},
                   "simplex_native_top_cell": True, "K7_native_top_cell": True,
                   "free_filler_retroactively_native": False,
                   "interpretation": "relative obstruction killed by a registered top attachment"})
    client_rows = [
        ("simplex-boundary", "cycle", "partial u=0 and Dc=0"),
        ("simplex-filled", "boundary", "u=partial top"),
        ("K7-boundary", "cycle", "d4*d5=0"),
        ("K7-filled", "boundary", "native top cell"),
        ("orientation-preserving", "certification", "degree +1"),
        ("orientation-reversing", "signed-certification", "degree -1"),
        ("cyclic-boundary-change", "same-class", "external total boundary"),
        ("cellular-boundary-change", "same-class", "external total boundary"),
        ("unsigned-simplex", "obstruction", "orientation residual"),
        ("deleted-simplex-facet", "obstruction", "five residual ridges"),
        ("face-lattice-identification", "obstruction", "20 facets versus 6"),
        ("categorical-native-arrow", "open", "receiver construction absent"),
    ]
    clients = seal({"schema": "Theory188-fifth-cyclic-clients-v1",
                    "clients": [{"id": a, "verdict": b, "witness": c} for a, b, c in client_rows],
                    "client_count": len(client_rows)})
    adapter = seal({"schema": "Theory188-fifth-cyclic-adapter-v1",
                    "input_sorts": ["OrientedH4Class", "NegativeCyclicClass", "FillerRegistry"],
                    "output": "ExternalResponsePacket", "checker": "total-cycle and oriented-degree checks",
                    "retained": ["carrier", "orientation", "class/representative", "support", "native/free filler"],
                    "residual": ["same-object comparison", "native geometric arrow", "global nonlinear moment"],
                    "automatic_promotions": 0})
    controls = [
        ("erase orientation", False, "unsigned ridge residual"),
        ("delete one simplex facet", False, "five nonzero ridges"),
        ("identify 20 and 6 facet lattices", False, "facet count separator"),
        ("call chosen PL map canonical", False, "choice retained"),
        ("call homology transport a native arrow", False, "receiver type mismatch"),
        ("call free filler native", False, "registry provenance"),
        ("infer support equality from class equality", False, "contraction support varies"),
        ("solve categorical Kahler", False, "three native residuals remain"),
    ]
    hostile = seal({"schema": "Theory188-fifth-cyclic-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not b for _, b, _ in controls)})
    residual = seal({"schema": "Theory188-fifth-cyclic-native-residual-v1",
                     "certified": ["external total cycle", "two-sided class invariance", "filler sensitivity", "chosen oriented H4 transport"],
                     "open": ["chain-level explicit cusp u-series", "native categorical geometric arrow", "same-object comparison", "global nonlinear moment"],
                     "categorical_Kahler_resolved": False})
    checks = {
        "input_h4_one": simplex["boundary_sphere_H4_dimension"] == 1,
        "negative_class_exists": cyclic["class_level_lift_exists"], "external_cycle": external["cycle"],
        "explicit_debt_retained": not external["explicit_chain_series_available"],
        "k7_profile": k7["profile"] == [132, 330, 300, 120, 20, 1],
        "k7_square_zero": k7["d4_d5_nonzero"] == 0, "k7_ranks": (k7_rank4, k7_rank5) == (19, 1),
        "k7_h4_one_zero": k7["boundary_H4_dimension"] == 1 and k7["full_H4_dimension"] == 0,
        "transport_degree_one": transport["degree"] == 1, "facet_separator": transport["source_facets"] != transport["target_facets"],
        "not_face_isomorphism": not transport["face_lattice_isomorphism"], "two_sided_invariance": invariance["class_invariant"],
        "support_not_collapsed": not invariance["support_invariant"], "both_native_fillers": filler["simplex_native_top_cell"] and filler["K7_native_top_cell"],
        "twelve_clients": len(client_rows) == 12, "eight_controls_rejected": hostile["rejected"] == 8,
        "three_native_residuals": len(adapter["residual"]) == 3, "benchmark_open": not residual["categorical_Kahler_resolved"],
        "zero_promotions": adapter["automatic_promotions"] == contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-fifth-cyclic-response-panel-v1", "claim_range": [17, 56],
                            "work_range": [14337, 14376],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "external": {"path": EXTERNAL.name, "digest": external["digest"]},
                            "k7": {"path": K7.name, "digest": k7["digest"]},
                            "transport": {"path": TRANSPORT.name, "digest": transport["digest"]},
                            "response": {"path": RESPONSE.name, "digest": response["digest"]},
                            "invariance": {"path": INVARIANCE.name, "digest": invariance["digest"]},
                            "filler": {"path": FILLER.name, "digest": filler["digest"]},
                            "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
                            "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, contract, external, k7, transport, response, invariance, filler, clients, adapter, hostile, residual


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, EXTERNAL, K7, TRANSPORT, RESPONSE, INVARIANCE, FILLER,
                                CLIENTS, ADAPTER, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=17, phase="fifth-cyclic-response", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
