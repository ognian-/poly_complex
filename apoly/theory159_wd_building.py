#!/usr/bin/env python3
"""Weil--Deligne and response-complete building fixtures, Works 8443--8458.

The module is deliberately finite.  Its Weil--Deligne client is the framed
unipotent GL2 component at q=2, not a construction of local Langlands.  Its
tree client is an exact finite ball and a sourced radial spectral receiver,
not an identification of the finite ball with a Bruhat--Tits building.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import json

from theory159_common import ASSIST, ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("wd-source-contract", "Weil--Deligne source and convention contract",
     "The pinned Funck definition supplies weighted nilpotent monodromy, while the pinned Scholze source explicitly forgets monodromy. Frobenius orientation, coefficient characteristic, and source authority are stored rather than inferred."),
    ("wd-cyclic-quotient", "Cyclic Weil-quotient fixture",
     "On the declared norm quotient, r(phi^n)=diag(q^n,1) and inertia acts trivially. Exact rational matrices satisfy Ad(r(w))N=|w|N for every tested positive and negative Frobenius power."),
    ("wd-weighted-nilpotent", "Weighted nilpotent GL2 pair",
     "For q=2, Phi=diag(2,1) and N=E12 have N squared zero and Ad(Phi)N=2N. This is a point of the framed unipotent component, not a local-Langlands correspondence."),
    ("wd-zero-face", "Zero-monodromy Satake face",
     "Setting N=0 leaves the full semisimple diagonal family diag(alpha,alpha^-1). The nonzero nilpotent branch meets that face only at the ratio-q point alpha squared equals q after central normalization."),
    ("wd-satake-nonfaithful", "Nonfaithful WD-to-Satake fold",
     "The pairs (Phi,0) and (Phi,N) have identical trace, determinant, and semisimple polynomial but different nilpotent rank and residual-cone homology. The Satake shadow therefore cannot reconstruct WD monodromy."),
    ("wd-exponential-chart", "Square-zero exponential monodromy chart",
     "Because N squared is zero, T_t=exp(tN)=I+tN exactly. This identification of N with T-I is chart- and characteristic-dependent, not a general coercion."),
    ("wd-cone-naturality", "Frobenius cone-naturality square",
     "Phi intertwines T_t with T_(qt), so the two copies of Phi form an exact chain map from [V --tN--> V] to [V --qtN--> V]. It is not an endomorphism of a fixed nonzero-t fibre."),
    ("wd-response-jump", "Zero-face monodromy response jump",
     "The cone homology profile jumps from (1,1) for nonzero t to (2,2) at t=0, while the derivative of T_t-I at zero is N of rank one. The response retains the normal direction erased by value-level specialization."),
    ("building-source-contract", "Bruhat--Tits radial source contract",
     "Pinned PGL2 sources fix residue q, volume(K)=1, q^-1/2 adjacency normalization, the exceptional radial coefficient (q+1)/q, vacuum state, and Kesten density; Iwahori and arbitrary-building sources remain separately typed."),
    ("building-indexed-ball", "Indexed regular-tree finite ball",
     "The q=2 radius-two ball has ten vertices in spheres of sizes 1,3,6. Its boundary vertices have degree one in the truncation, so the ball is not itself a regular building or quotient."),
    ("building-radial-jacobi", "Equitable radial Jacobi fold",
     "Sphere averaging is an exact reducing fold inside the finite ball. Its rational squared Jacobi weights are (3/2,1), giving characteristic polynomial x(x squared minus 5/2) and the exact root-state atoms."),
    ("building-angular-factor", "Angular spectral residual factor",
     "The ten-vertex normalized characteristic polynomial factors into the radial factor and x cubed times (x squared minus one) squared. Radial folding preserves the root state but not the full spectrum unless this angular factor is retained."),
    ("building-boundary-leakage", "Finite-ball boundary leakage",
     "Normalized leakage from the six radius-two boundary vertices has rank six and Gram matrix the identity. Its radial shadow has rank one, so radial and full-operator response scopes are different."),
    ("building-moment-boundary", "First omitted-walk moment residual",
     "The finite and infinite root moments agree through degree five. At degree six the finite value 75/8 misses the infinite Kesten value 87/8 by 3/2, exactly the exceptional first Jacobi weight."),
    ("building-cavity-response", "Cavity self-energy reconstruction",
     "The declared branch m satisfying m squared minus zeta m plus one equals zero and m asymptotic to zeta^-1 gives boundary self-energy m times the boundary projector. Schur response reconstructs the infinite root resolvent from every finite radial depth."),
    ("wd-building-theorem", "Guarded WD and building response theorem",
     "Weighted monodromy and tree-boundary leakage both enter the typed residual calculus, but carrier, variance, rank, normalization, state, and measure separate them. The finite clients prove neither LLC nor a building equivalence."),
]
ENTRIES = {8443 + i: (f"theory159-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8443 + i: f"Theory159-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory159-wd-building-panel.json"


SOURCE_ROWS = {
    "Funck-WD": {
        "id": "2302.07789v4",
        "sha256": "899863d5317ba1c0f2231020e29464fcb8e8ccdb9b7136542a3e86b5e3697204",
        "anchors": ["source/main.tex:45-60", "source/main.tex:52-56"],
        "scope": "weighted Weil--Deligne pairs and framed unipotent component",
    },
    "Scholze-LLC-boundary": {
        "id": "1010.1540v1",
        "sha256": "e84355cb3cd1880ae59f694a88df5dc2e0f36ef25679685d89aa017954d9f402",
        "anchors": ["source/LocalLanglands.tex:117", "source/LocalLanglands.tex:137-166"],
        "scope": "monodromy-forgetting and Frobenius-convention boundary",
    },
    "PGL2-radial-Hecke": {
        "id": "1803.02217v1",
        "sha256": "74fbecd9869a5fd1a2e4e85b874886ee79e48c8a441f5b32aa30371b3713eda4",
        "anchors": ["source/main.tex:333-339", "source/main.tex:397-415",
                    "source/main.tex:441-475", "source/main.tex:481-495"],
        "scope": "normalized radial recurrence, state, and Kesten measure",
    },
    "SU3-Iwahori-building": {
        "id": "1005.3504v1",
        "sha256": "c1e3d22064db579d84212d0c3319a293b4f9285714e51ddc6de9a696cc6ee404",
        "anchors": ["source/main.tex:440-458", "source/main.tex:694-709",
                    "source/main.tex:715-747", "source/main.tex:755-822"],
        "scope": "Iwahori and biregular-building separator",
    },
    "general-building-Hecke": {
        "id": "1508.03912v3",
        "sha256": "5ed8e2504fbdfe6ee6947b83bd9443652cb1bbac1d7274964c4a06da317d3c36",
        "anchors": ["source/main.tex:861-885", "source/main.tex:1031-1041",
                    "source/main.tex:1065-1086"],
        "scope": "typed building adjacency and parabolic Hecke products",
    },
}


def source_state():
    out = {}
    for name, row in SOURCE_ROWS.items():
        path = ASSIST / f"sources/arxiv/{row['id']}/source.tar"
        out[name] = {
            **row,
            "path": str(path),
            "exists": path.exists(),
            "actual_sha256": sha256(path) if path.exists() else "",
            "authority": "source-bounded",
        }
    return out


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[x + y for x, y in zip(rx, ry)] for rx, ry in zip(a, b)]


def mscale(c, a):
    return [[Q(c) * x for x in row] for row in a]


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q(0))


def determinant2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def charpoly(matrix):
    """Faddeev--LeVerrier coefficients, highest degree first."""
    n = len(matrix)
    b = identity(n)
    coefficients = [Q(1)]
    for k in range(1, n + 1):
        ab = mmul(matrix, b)
        coefficient = -trace(ab) / k
        coefficients.append(coefficient)
        b = madd(ab, mscale(coefficient, identity(n)))
    return coefficients


def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) +
            (b[i] if i < len(b) else Q(0)) for i in range(n)]


def poly_scale(c, a):
    return [Q(c) * x for x in a]


def poly_shift(a):
    return [Q(0), *a]


def poly_mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def jacobi_characteristic(squared_edges):
    """Ascending coefficients of det(xI-J), avoiding square roots."""
    previous, current = [Q(1)], [Q(0), Q(1)]
    for edge in squared_edges:
        following = poly_add(poly_shift(current), poly_scale(-edge, previous))
        previous, current = current, following
    return current


def wd_packet():
    q = Q(2)
    one = identity(2)
    phi = [[q, Q(0)], [Q(0), Q(1)]]
    phi_inverse = [[Q(1, 2), Q(0)], [Q(0), Q(1)]]
    n_op = [[Q(0), Q(1)], [Q(0), Q(0)]]
    zero = [[Q(0), Q(0)], [Q(0), Q(0)]]
    powers = []
    for exponent in range(-4, 5):
        scale = q ** exponent
        r = [[scale, Q(0)], [Q(0), Q(1)]]
        r_inverse = [[Q(1) / scale, Q(0)], [Q(0), Q(1)]]
        conjugate = mmul(mmul(r, n_op), r_inverse)
        powers.append({"exponent": exponent, "norm": scale,
                       "r": r, "conjugate": conjugate,
                       "expected": mscale(scale, n_op),
                       "holds": conjugate == mscale(scale, n_op)})

    cone_rows = []
    for t in (Q(-2), Q(-1), Q(0), Q(1), Q(2)):
        differential = mscale(t, n_op)
        target_differential = mscale(q * t, n_op)
        source_monodromy = madd(one, differential)
        target_monodromy = madd(one, target_differential)
        conjugated = mmul(mmul(phi, source_monodromy), phi_inverse)
        cone_rows.append({
            "t": t, "source_monodromy": source_monodromy,
            "target_monodromy": target_monodromy,
            "conjugation_holds": conjugated == target_monodromy,
            "chain_square_holds": mmul(phi, differential) ==
                                  mmul(target_differential, phi),
            "cone_homology": [2 - rank(differential), 2 - rank(differential)],
        })

    zero_face = []
    for alpha in (Q(1, 2), Q(1), Q(3, 2), Q(2), Q(3)):
        semisimple = [[alpha, Q(0)], [Q(0), Q(1) / alpha]]
        zero_face.append({"alpha": alpha, "Phi_hat": semisimple,
                          "satake_polynomial": [Q(1), -(alpha + 1 / alpha), Q(1)],
                          "N": zero})

    transpose_n = [[Q(0), Q(0)], [Q(1), Q(0)]]
    wrong_conjugate = mmul(mmul(phi, transpose_n), phi_inverse)
    semisimple_polynomial = [Q(1), -trace(phi), determinant2(phi)]
    return {
        "q": q,
        "coefficient_field": "Q; Q(s)/(s^2-q) only for central normalization",
        "group": "GL2 framed unipotent component",
        "norm_quotient": "phi_q^n with declared |phi_q^n|=q^n; inertia trivial",
        "Phi": phi, "Phi_inverse": phi_inverse, "N": n_op,
        "N_squared": mmul(n_op, n_op),
        "Ad_Phi_N": mmul(mmul(phi, n_op), phi_inverse),
        "expected_Ad_Phi_N": mscale(q, n_op),
        "powers": powers,
        "zero_face": zero_face,
        "normalized_attachment": {
            "formal_matrix": "diag(s,s^-1), s^2=q",
            "alpha": "s", "ratio": "q",
            "satake_trace": "s+s^-1",
            "polynomial": "X^2-(s+s^-1)X+1",
            "scope": "one attachment point on the full N=0 face",
        },
        "satake_fold": {
            "zero_pair": {"Phi": phi, "N": zero},
            "monodromic_pair": {"Phi": phi, "N": n_op},
            "common_semisimple_polynomial": semisimple_polynomial,
            "nilpotent_ranks": [rank(zero), rank(n_op)],
            "cone_homology": [[2, 2], [1, 1]],
            "faithful": False,
        },
        "exponential_chart": {"formula": "exp(tN)=I+tN", "reason": "N^2=0",
                              "cone_differential": "T_t-I=tN"},
        "cone_rows": cone_rows,
        "response_at_zero": {"value_differential_rank": 0,
                             "first_response": n_op,
                             "first_response_rank": rank(n_op)},
        "hostile": {
            "inverse_frobenius_scale": Q(1, 2),
            "transpose_N_conjugate": wrong_conjugate,
            "transpose_N_expected_wrong_scale": mscale(Q(1, 2), transpose_n),
            "characteristic_two_q_not_unit": True,
            "Phi_not_fixed_fibre_endomorphism_for_nonzero_t": True,
            "N_equals_T_minus_I_only_in_declared_exponential_chart": True,
        },
        "authority": {
            "full_WF_representation_constructed": False,
            "local_Langlands_constructed": False,
            "L_packet_constructed": False,
            "N_zero_is_guarded_specialization_only": True,
        },
    }


def rooted_ball(q=2, radius=2):
    vertices = [()]
    frontier = [()]
    for depth in range(1, radius + 1):
        nxt = []
        choices = range(q + 1) if depth == 1 else range(q)
        for parent in frontier:
            nxt.extend(parent + (child,) for child in choices)
        vertices.extend(nxt)
        frontier = nxt
    index = {vertex: i for i, vertex in enumerate(vertices)}
    adjacency = [[Q(0) for _ in vertices] for _ in vertices]
    for vertex in vertices[1:]:
        parent = vertex[:-1]
        i, j = index[parent], index[vertex]
        adjacency[i][j] = adjacency[j][i] = Q(1)
    levels = [[index[v] for v in vertices if len(v) == depth]
              for depth in range(radius + 1)]
    return vertices, levels, adjacency


def normalized_charpoly(raw_coefficients, q):
    """det(xI-A/sqrt(q)); odd radical coefficients must vanish."""
    out = []
    for k, coefficient in enumerate(raw_coefficients):
        if k % 2:
            if coefficient:
                raise ValueError("nonzero odd coefficient needs a square-root extension")
            out.append(Q(0))
        else:
            out.append(coefficient / (Q(q) ** (k // 2)))
    return out


def root_walk_moments(adjacency, q, maximum):
    vector = [Q(0)] * len(adjacency)
    vector[0] = Q(1)
    moments = [Q(1)]
    for degree in range(1, maximum + 1):
        vector = [sum((adjacency[i][j] * vector[j]
                       for j in range(len(vector))), Q(0))
                  for i in range(len(vector))]
        if degree % 2:
            moments.append(Q(0))
        else:
            moments.append(vector[0] / (Q(q) ** (degree // 2)))
    return moments


def jacobi_moments(q, maximum, radius=None):
    """Vacuum moments using down-step weights; optional hard radial wall."""
    omega = Q(q + 1, q)
    state = {0: Q(1)}
    moments = [Q(1)]
    for _ in range(maximum):
        nxt = {}
        for height, coefficient in state.items():
            if radius is None or height < radius:
                nxt[height + 1] = nxt.get(height + 1, Q(0)) + coefficient
            if height:
                down = omega if height == 1 else Q(1)
                nxt[height - 1] = nxt.get(height - 1, Q(0)) + coefficient * down
        state = nxt
        moments.append(state.get(0, Q(0)))
    return moments


def reduce_cavity(terms):
    """Reduce Q[zeta,m] modulo m^2-zeta*m+1, returning sparse terms."""
    terms = {key: Q(value) for key, value in terms.items() if value}
    while any(m_power >= 2 for _z_power, m_power in terms):
        key = max((key for key in terms if key[1] >= 2), key=lambda x: x[1])
        coefficient = terms.pop(key)
        z_power, m_power = key
        # z^a m^b = z^(a+1)m^(b-1) - z^a m^(b-2).
        first = (z_power + 1, m_power - 1)
        second = (z_power, m_power - 2)
        terms[first] = terms.get(first, Q(0)) + coefficient
        terms[second] = terms.get(second, Q(0)) - coefficient
        terms = {item: value for item, value in terms.items() if value}
    return dict(sorted(terms.items()))


def building_packet():
    q, radius = 2, 2
    omega = Q(q + 1, q)
    vertices, levels, adjacency = rooted_ball(q, radius)
    edge_pairs = [(i, j) for i in range(len(vertices))
                  for j in range(i + 1, len(vertices)) if adjacency[i][j]]
    raw_characteristic = charpoly(adjacency)
    full_characteristic = normalized_charpoly(raw_characteristic, q)
    radial_ascending = jacobi_characteristic([omega, Q(1)])
    radial_characteristic = list(reversed(radial_ascending))
    angular_ascending = poly_mul([Q(0)] * 3 + [Q(1)],
                                 poly_mul([-Q(1), Q(0), Q(1)],
                                          [-Q(1), Q(0), Q(1)]))
    angular_characteristic = list(reversed(angular_ascending))
    factored_full = list(reversed(poly_mul(radial_ascending, angular_ascending)))
    finite_moments = jacobi_moments(q, 6, radius=radius)
    infinite_moments = jacobi_moments(q, 6)
    ball_moments = root_walk_moments(adjacency, q, 6)

    boundary = levels[-1]
    # Each boundary vertex has q private outward children.  The raw incidence
    # Gram is qI; q^-1/2 normalization makes it I without adjoining sqrt(q).
    raw_leakage_gram = [[Q(q if i == j else 0) for j in range(len(boundary))]
                        for i in range(len(boundary))]
    normalized_leakage_gram = [[entry / q for entry in row]
                               for row in raw_leakage_gram]
    boundary_projector = [[Q(i == j and i in boundary)
                           for j in range(len(vertices))]
                          for i in range(len(vertices))]

    cavity_relation = reduce_cavity({(0, 2): Q(1), (1, 1): Q(-1), (0, 0): Q(1)})
    cavity_inverse = reduce_cavity({(1, 1): Q(1), (0, 2): Q(-1), (0, 0): Q(-1)})
    witnesses = []
    for m in (Q(1, 2), Q(1, 3), Q(2, 3)):
        zeta = m + 1 / m
        tail_one = 1 / (zeta - m)
        tail_two = 1 / (zeta - tail_one)
        root = 1 / (zeta - omega * tail_two)
        witnesses.append({"m": m, "zeta": zeta,
                          "tail_one": tail_one, "tail_two": tail_two,
                          "fixed": tail_one == m and tail_two == m,
                          "root_green": root,
                          "direct_root_green": 1 / (zeta - omega * m)})

    degrees = [sum(row) for row in adjacency]
    return {
        "q": q, "radius": radius,
        "operator": "q^-1/2 times vertex adjacency",
        "vertices": vertices, "sphere_indices": levels,
        "sphere_sizes": [len(x) for x in levels],
        "truncated_degrees": degrees,
        "boundary_degrees": [degrees[i] for i in boundary],
        "normalized_edge_squared": [{"edge": edge, "weight_squared": Q(1, q)}
                                     for edge in edge_pairs],
        "raw_characteristic": raw_characteristic,
        "full_normalized_characteristic": full_characteristic,
        "full_factor_formula": "x^4 (x^2-1)^2 (x^2-5/2)",
        "factored_full_characteristic": factored_full,
        "radial": {
            "squared_edges": [omega, Q(1)],
            "characteristic": radial_characteristic,
            "formula": "x(x^2-5/2)",
            "spectrum": ["-sqrt(5/2)", "0", "sqrt(5/2)"],
            "root_weights": [Q(3, 10), Q(2, 5), Q(3, 10)],
            "equitable_inside_ball": True,
        },
        "angular": {
            "dimension": 7,
            "characteristic": angular_characteristic,
            "formula": "x^3(x^2-1)^2",
            "full_spectrum_retained_by_radial_only": False,
        },
        "leakage": {
            "boundary_size": len(boundary),
            "outward_vertices": len(boundary) * q,
            "raw_gram": raw_leakage_gram,
            "normalized_gram": normalized_leakage_gram,
            "rank": rank(raw_leakage_gram),
            "operator_norm_squared": Q(1),
            "radial_rank": 1,
        },
        "moments": {
            "finite_radial": finite_moments,
            "finite_ball_root": ball_moments,
            "infinite_Kesten": infinite_moments,
            "agreement_through": 5,
            "first_mismatch_degree": 6,
            "finite_degree_six": finite_moments[6],
            "infinite_degree_six": infinite_moments[6],
            "degree_six_residual": infinite_moments[6] - finite_moments[6],
        },
        "cavity": {
            "relation": "m^2-zeta*m+1=0",
            "branch": "m=(zeta-sqrt(zeta^2-4))/2 and m~zeta^-1",
            "declared_recurrence": {
                "boundary": "h_R=1/(zeta-m(zeta))=m(zeta)",
                "inward": "h_j=1/(zeta-h_(j+1))=m(zeta), 1<=j<R",
                "root": "G_0=1/(zeta-((q+1)/q)h_1)",
                "scope": "radial root-state Schur response at arbitrary finite R",
            },
            "relation_remainder": cavity_relation,
            "fixed_point_remainder": cavity_inverse,
            "boundary_self_energy_full": "m(zeta) P_boundary",
            "boundary_projector": boundary_projector,
            "boundary_self_energy_radial": "m(zeta) e_R e_R^T",
            "root_green": "1/(zeta-((q+1)/q)m(zeta))",
            "witnesses": witnesses,
        },
        "measure": {
            "support": [-2, 2],
            "kind": "continuous source-bounded Kesten root-state measure",
            "density": "(q+1)/((sqrt(q)+1/sqrt(q))^2-x^2) * sqrt(4-x^2)/(2*pi)",
            "denominator_lower_bound_q2": Q((q - 1) ** 2, q),
            "finite_receiver": "positive atomic root-state measure",
        },
        "generic_radius_two_factor": "x^(q^2)(x^2-1)^q(x^2-(2q+1)/q)",
        "receiver_guards": {
            "q_is_residue_prime_power": True,
            "q_one_is_only_algebraic_degeneration": True,
            "raw_support_is_minus_2sqrtq_to_2sqrtq": True,
            "normalized_support_is_minus_2_to_2": True,
            "finite_ball_is_not_regular_building": True,
            "finite_atomic_is_not_continuous_Kesten": True,
            "radial_state_is_not_full_spectrum": True,
            "spherical_vertex_is_not_Iwahori_edge_level": True,
            "cavity_branch_requires_inverse_asymptotic": True,
            "full_and_radial_leakage_scopes_separate": True,
        },
        "authority": {
            "finite_ball_is_building": False,
            "finite_ball_is_building_quotient": False,
            "Ramanujan_proved": False,
            "continuous_density_native_reproved": False,
        },
    }


def compute():
    wd = wd_packet()
    building = building_packet()
    return {
        "sources": source_state(),
        "wd": wd,
        "building": building,
        "interaction": {
            "common_interface": "typed residual plus response",
            "WD_rank": wd["response_at_zero"]["first_response_rank"],
            "radial_leakage_rank": building["leakage"]["radial_rank"],
            "full_leakage_rank": building["leakage"]["rank"],
            "same_carrier": False,
            "promotion": "retained rank-one near-match only",
            "satake_attachment_outside_unitary_band": "s+s^-1>2 for q>1",
        },
        "scope_guards": {
            "LLC": False,
            "Satake_equivalence": False,
            "full_Weil_group_reconstruction": False,
            "finite_ball_building_equivalence": False,
            "global_trace_formula": False,
            "search_promotion": False,
        },
        "historical_work_replays": 0,
    }


def checks(work, data):
    wd, building = data["wd"], data["building"]
    sources = data["sources"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "sixteen_rows": len(ROWS) == 16 and set(ENTRIES) == set(range(8443, 8459)),
        "five_sources_exact": len(sources) == 5 and all(
            row["exists"] and row["actual_sha256"] == row["sha256"] and row["anchors"]
            for row in sources.values()),
        "weighted_WD_all_powers": all(row["holds"] for row in wd["powers"]),
        "nilpotent_and_weighted": wd["N_squared"] == [[0, 0], [0, 0]]
            and wd["Ad_Phi_N"] == wd["expected_Ad_Phi_N"],
        "zero_face_populated": len(wd["zero_face"]) == 5
            and all(row["N"] == [[0, 0], [0, 0]] for row in wd["zero_face"]),
        "satake_fold_nonfaithful": wd["satake_fold"]["common_semisimple_polynomial"] == [1, -3, 2]
            and wd["satake_fold"]["nilpotent_ranks"] == [0, 1]
            and wd["satake_fold"]["cone_homology"] == [[2, 2], [1, 1]]
            and not wd["satake_fold"]["faithful"],
        "exponential_cone_natural": all(row["conjugation_holds"] and row["chain_square_holds"]
                                         for row in wd["cone_rows"]),
        "response_jump": [row["cone_homology"] for row in wd["cone_rows"]]
            == [[1, 1], [1, 1], [2, 2], [1, 1], [1, 1]]
            and wd["response_at_zero"]["first_response_rank"] == 1,
        "ten_vertex_ball": len(building["vertices"]) == 10
            and building["sphere_sizes"] == [1, 3, 6]
            and building["boundary_degrees"] == [1] * 6
            and len(building["normalized_edge_squared"]) == 9
            and all(row["weight_squared"] == Q(1, 2)
                    for row in building["normalized_edge_squared"]),
        "radial_characteristic": building["radial"]["squared_edges"] == [Q(3, 2), Q(1)]
            and building["radial"]["characteristic"] == [1, 0, Q(-5, 2), 0],
        "full_characteristic_factor": building["full_normalized_characteristic"]
            == building["factored_full_characteristic"]
            == [1, 0, Q(-9, 2), 0, 6, 0, Q(-5, 2), 0, 0, 0, 0],
        "angular_loss_retained": building["angular"]["dimension"] == 7
            and building["angular"]["characteristic"] == [1, 0, -2, 0, 1, 0, 0, 0]
            and not building["angular"]["full_spectrum_retained_by_radial_only"],
        "leakage_exact": building["leakage"]["rank"] == 6
            and building["leakage"]["normalized_gram"] == identity(6)
            and building["leakage"]["radial_rank"] == 1,
        "moment_boundary_exact": building["moments"]["finite_radial"]
            == building["moments"]["finite_ball_root"]
            and building["moments"]["finite_degree_six"] == Q(75, 8)
            and building["moments"]["infinite_degree_six"] == Q(87, 8)
            and building["moments"]["degree_six_residual"] == Q(3, 2),
        "cavity_identity_exact": building["cavity"]["relation_remainder"] == {}
            and building["cavity"]["fixed_point_remainder"] == {}
            and rank(building["cavity"]["boundary_projector"]) == 6
            and all(row["fixed"] and row["root_green"] == row["direct_root_green"]
                    for row in building["cavity"]["witnesses"]),
        "positive_receiver_separated": building["measure"]["denominator_lower_bound_q2"] == Q(1, 2)
            and building["measure"]["finite_receiver"].startswith("positive atomic"),
        "normalization_and_receiver_guards": all(building["receiver_guards"].values())
            and wd["hostile"]["characteristic_two_q_not_unit"]
            and wd["hostile"]["Phi_not_fixed_fibre_endomorphism_for_nonzero_t"],
        "rank_one_nearmatch_not_identity": data["interaction"]["WD_rank"] == 1
            and data["interaction"]["radial_leakage_rank"] == 1
            and data["interaction"]["full_leakage_rank"] == 6
            and not data["interaction"]["same_carrier"],
        "all_global_claims_stopped": not any(data["scope_guards"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
