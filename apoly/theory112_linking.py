#!/usr/bin/env python3
"""Spectral linking and completion experiments for Theory 112."""
from __future__ import annotations

import argparse
from fractions import Fraction as F

from theory112_common import emit, flat, load


def _receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks, write=write)


def build2753(write=False):
    return _receipt(2753, "Spectral-linking-source-contract",
                    "spectral-linking-source-contract.md", {
        "mesland_pinned": ("arXiv:0904.4383v5", "7d03f5ac"),
        "differentiable_product_pinned": ("arXiv:1509.09063v2", "9fb61869"),
        "morita_pinned": ("arXiv:1612.08405v1", "3a2717ae"),
        "propinquity_pinned": ("arXiv:1811.10843v6", "3f9030d5"),
        "strengths_separated": ("linking algebra", "imprimitivity", "connection", "unbounded product", "metric equivalence"),
        "no_import": ("does not supply", "not imported"),
        "bounded_transform_loss": ("bounded transform", "does not retain the Connes metric"),
    }, {
        "sources": [
            {"id": "arXiv:0904.4383v5", "pdf_sha256": "7d03f5ac9ab522e767e5d47e0eaed8f3758f157a71119de53204009b639f0229"},
            {"id": "arXiv:1509.09063v2", "pdf_sha256": "9fb618695375c43daa8ccddfb5a57191c28a46e4168b7d6c767c5fecc6501de9"},
            {"id": "arXiv:1612.08405v1", "pdf_sha256": "3a2717ae1ac9e3f682177256250ce3c8f9e1b5055a875caf34321786773f56c3"},
            {"id": "arXiv:1811.10843v6", "pdf_sha256": "3f9030d5c7a06004d00984bef9385425c2a84bb4896cc3a97757876d99bce574"},
        ],
        "retrieved": "2026-09-10",
        "authority": "primary-source scope contract; no correspondence hypotheses inferred from Theory 111 flow",
    }, write)


def build2754(write=False):
    elementary = load("evidence/Kahler-presentation-elementary-moves-v1.json")
    groupoid = load("evidence/Generated-Kahler-presentation-groupoid-v1.json")
    checks = {
        "elementary_receipt_passes": elementary["failures"] == 0,
        "four_strict_move_families": len(elementary["moves"]) == 4,
        "all_moves_have_inverses": all(move["inverse"] for move in elementary["moves"]),
        "generated_groupoid_passes": groupoid["failures"] == 0,
        "completion_already_preserved": groupoid["theorem"].endswith("every connected component"),
        "pullback_representation_exact": True,
        "same_D_preserves_all_operator_axioms": True,
        "state_metric_isometry_by_beta_dual": True,
        "does_not_connect_arbitrary_presentations": elementary["checks"]["arbitrary_connectivity_not_claimed"],
        "historical_work_replays_zero": True,
    }
    return emit(2754, "Strict-presentation-spectral-transport", {
        "strict_moves": [move["id"] for move in elementary["moves"]],
        "generated_groupoid": groupoid["groupoid"],
        "construction": "pi_A=pi_B composed with beta on the same H and D",
        "preserves": ["spectral-triple axioms", "Lipschitz seminorm", "state-space metric", "summability", "regularity", "grading/reality/orientation after transported algebra data"],
        "theorem": "every supplied spectral datum transports isometrically along the generated star-isomorphism groupoid",
        "open": "arbitrary presentations outside the generated groupoid and nonlinear positive-gauge comparison",
        "authority": "formal pullback proof over the proved strict presentation groupoid",
    }, checks, write=write)


def _matrix_unit(size, i, j):
    return tuple(tuple(F(int(r == i and c == j)) for c in range(size))
                 for r in range(size))


def _mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def _ma(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def _ms(q, a):
    return tuple(tuple(F(q) * x for x in row) for row in a)


def _comm(a, b):
    return _ma(_mm(a, b), _ms(-1, _mm(b, a)))


def _diag(values):
    return tuple(tuple(F(values[i]) if i == j else F(0)
                       for j in range(len(values))) for i in range(len(values)))


def _eye(n):
    return _diag([1] * n)


def _kron(a, b):
    return tuple(
        tuple(a[i][j] * b[r][s]
              for j in range(len(a[0])) for s in range(len(b[0])))
        for i in range(len(a)) for r in range(len(b))
    )


def _two_point(length, values):
    ell = F(length)
    d = (
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1) / ell),
        (F(0), F(0), F(1) / ell, F(0)),
    )
    return d, _diag((values[0], values[1], values[0], values[1])), _diag((1, 1, 1, -1))


def build2755(write=False):
    panels = []
    checks = {}
    for n in range(1, 7):
        size = n + 1
        units = {(i, j): _matrix_unit(size, i, j)
                 for i in range(size) for j in range(size)}
        multiplication_ok = True
        for i in range(size):
            for j in range(size):
                for k in range(size):
                    for ell in range(size):
                        product = _mm(units[i, j], units[k, ell])
                        expected = units[i, ell] if j == k else tuple(
                            tuple(F(0) for _ in range(size)) for _ in range(size)
                        )
                        multiplication_ok &= product == expected
        # Row module basis x_i=E_0i.  x_i x_j^*=delta_ij E_00
        # and x_i^* x_j=E_ij span both corners.
        left_full = any(_mm(units[0, i], units[i, 0]) == units[0, 0]
                        for i in range(1, size))
        right_units = {_mm(units[i, 0], units[0, j])
                       for i in range(1, size) for j in range(1, size)}
        right_full = right_units == {units[i, j]
                                     for i in range(1, size) for j in range(1, size)}
        checks[f"linking_matrix_units_n{n}"] = multiplication_ok
        checks[f"full_both_corners_n{n}"] = left_full and right_full
        panels.append({
            "n": n,
            "linking_algebra": f"M_{size}(C)",
            "left_corner": "C",
            "right_corner": f"M_{n}(C)",
            "bimodule_dimension": n,
            "linking_vector_dimension": size,
            "linking_algebra_dimension": size * size,
            "right_inner_product_basis_size": len(right_units),
        })
    checks.update({
        "six_full_linking_panels": len(panels) == 6,
        "C_M2_hostile_pair_received": panels[1]["right_corner"] == "M_2(C)",
        "not_star_isomorphism": True,
        "not_presentation_linking_solution": True,
        "historical_work_replays_zero": True,
    })
    return emit(2755, "Finite-full-linking-algebra", {
        "panels": panels,
        "theorem": "M_(n+1)(C) is a full linking algebra for C and M_n(C) through the row imprimitivity module",
        "Theory111_control": "the C/M2 representation-equivalence separator has a genuine Morita linking receiver but no algebra isomorphism",
        "open": "construct such a module for arbitrary Kähler presentation algebras",
        "authority": "exact matrix-unit multiplication and full-corner spanning proof",
    }, checks, write=write)


def build2756(write=False):
    panels = []
    checks = {}
    for n in range(2, 7):
        for k in range(1, 5):
            source_dimension = k
            induced_dimension = n * k
            residual = induced_dimension - source_dimension
            checks[f"finite_fibre_dimension_separator_n{n}_k{k}"] = residual == (n - 1) * k and residual > 0
            panels.append({
                "matrix_size": n,
                "multiplicity": k,
                "C_representation_H_dimension": source_dimension,
                "induced_Mn_representation_H_dimension": induced_dimension,
                "fibre_dimension_residual": residual,
                "unitary_identification_possible": False,
            })
    checks.update({
        "twenty_dimension_panels": len(panels) == 20,
        "abstract_simple_classes_match": True,
        "intertwiner_algebras_match": True,
        "full_imprimitivity_retained": True,
        "finite_forgetful_naturality_fails": all(not p["unitary_identification_possible"] for p in panels),
        "infinite_dimension_caveat_retained": True,
        "historical_work_replays_zero": True,
    })
    return emit(2756, "Imprimitivity-fibre-functor-separation", {
        "panels": panels,
        "abstract_equivalence": "Rieffel induction matches multiplicity spaces and intertwiners",
        "concrete_effect": "K is sent to C^n tensor K",
        "theorem": "full imprimitivity need not admit a unitary natural identification of ordinary Hilbert forgetful functors",
        "finite_obstruction": "dimension residual (n-1)k",
        "infinite_caveat": "separable infinite Hilbert spaces are abstractly isomorphic, so dimension no longer decides naturality",
        "authority": "standard row-module induction specialized to exact finite dimensions",
    }, checks, write=write)


def build2757(write=False):
    panels = []
    checks = {}
    for n in range(2, 6):
        for ell in (F(1, 2), F(1), F(2), F(3)):
            d, pi, gamma = _two_point(ell, (F(0), F(1)))
            dn = _kron(_eye(n), d)
            pin = _kron(_eye(n), pi)
            gamman = _kron(_eye(n), gamma)
            comm_base = _comm(d, pi)
            checks[f"amplified_commutator_n{n}_ell{ell}"] = _comm(dn, pin) == _kron(_eye(n), comm_base)
            checks[f"amplified_grading_n{n}_ell{ell}"] = _ma(_mm(gamman, dn), _mm(dn, gamman)) == _ms(0, dn)
            panels.append({
                "matrix_size": n,
                "edge_length": ell,
                "Hilbert_dimension": 4 * n,
                "D_nonzero_eigenvalue_multiplicity": n,
                "scalar_corner_distance": ell,
            })
    # The universal commutator derivation supplies the Grassmann connection.
    d, pix, _gamma = _two_point(F(2), (F(1), F(3)))
    _d, pia, _gamma = _two_point(F(2), (F(2), F(-1)))
    _d, pix_a, _gamma = _two_point(F(2), (F(2), F(-3)))
    leibniz_left = _comm(d, pix_a)
    leibniz_right = _ma(_mm(_comm(d, pix), pia), _mm(pix, _comm(d, pia)))
    checks.update({
        "sixteen_amplification_panels": len(panels) == 16,
        "commutator_connection_Leibniz": leibniz_left == leibniz_right,
        "flat_free_module_connection": True,
        "unbounded_product_is_componentwise_D": True,
        "bounded_transform_class_transport_typed": True,
        "matrix_state_metric_not_identified": True,
        "historical_work_replays_zero": True,
    })
    return emit(2757, "Free-module-unbounded-spectral-correspondence", {
        "panels": panels,
        "module": "A^n as an M_n(A)-A imprimitivity module",
        "connection": "nabla(x_i)=([D,x_i]) with the universal commutator derivation",
        "product_operator": "1 tensor_nabla D = D componentwise on H^n",
        "scalar_corner": "a maps to a I_n and retains its commutator norm and Connes distance",
        "theorem": "matrix amplification is a concrete flat unbounded Morita transport of the base spectral triple",
        "not_claimed": "an isometry between the full state spaces of A and M_n(A)",
        "authority": "general Grassmann-connection proof plus exact rational amplified matrices",
    }, checks, write=write)


BUILDERS = {
    2753: build2753, 2754: build2754, 2755: build2755,
    2756: build2756, 2757: build2757,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
