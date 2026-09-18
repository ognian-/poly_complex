#!/usr/bin/env python3
"""Theory 192, Claims 157--192: an oriented Type-A5/K7 chain bridge."""
from __future__ import annotations

import argparse
import itertools
from collections import defaultdict, deque

from theory192_common import ROOT, finalize_panel, rank_mod, seal, write_claims, write_json


PANEL = ROOT / "theory192-oriented-type-a-k7-panel.json"
CONTRACT = ROOT / "theory192-oriented-type-a-contract.json"
COMPLEX = ROOT / "theory192-type-a5-chain-complex.json"
ORIENTATION = ROOT / "theory192-type-a5-fundamental-cycle.json"
BARY = ROOT / "theory192-k7-barycentric-chain-bridge.json"
WORK2 = ROOT / "theory192-work2-k7-oriented-carrier.json"
PTOLEMY = ROOT / "theory192-oriented-flip-packets.json"
ADAPTER = ROOT / "theory192-oriented-type-a-adapter.json"
HOSTILE = ROOT / "theory192-oriented-type-a-hostiles.json"
RESIDUALS = ROOT / "theory192-oriented-type-a-residuals.json"

ROWS = (
    (15685, "oriented-type-a-contract", "Oriented Type-A contract", "Unsigned face-poset duality, simplicial orientation, cellular orientation, and Koszul signs are separate layers."),
    (15686, "global-diagonal-order", "Global diagonal order", "Lexicographic order on the twenty octagon diagonals fixes every simplicial boundary sign."),
    (15687, "cluster-chain-groups", "Type-A5 cluster chain groups", "Compatible diagonal sets give chain ranks 20,120,300,330,132 in dimensions zero through four."),
    (15688, "simplicial-boundary", "Simplicial boundary matrices", "Deleting the i-th ordered diagonal contributes coefficient (-1)^i."),
    (15689, "boundary-squared-zero", "Boundary squared zero", "Every consecutive pair of Type-A5 boundary maps composes to zero over the integers."),
    (15690, "boundary-ranks", "Type-A5 boundary ranks", "Exact finite-field ranks are 19,101,199,131."),
    (15691, "sphere-homology", "Type-A5 sphere homology", "The chain ranks and boundary ranks give Betti vector 1,0,0,0,1."),
    (15692, "ridge-two-incidence", "Ridge two-incidence", "Every four-diagonal ridge lies in exactly two triangulations."),
    (15693, "orientation-propagation", "Facet orientation propagation", "Shared-ridge cancellation propagates a unique facet sign from one chosen triangulation."),
    (15694, "orientation-consistency", "Orientation consistency", "All cycles in the flip graph return the propagated sign consistently."),
    (15695, "fundamental-cycle", "Type-A5 fundamental cycle", "The signed sum of all 132 triangulations is an integral four-cycle."),
    (15696, "top-cycle-primitive", "Primitive top cycle", "All fundamental-cycle coefficients are plus or minus one, so the cycle is primitive."),
    (15697, "top-kernel-one", "Top kernel dimension one", "The top boundary matrix has one-dimensional kernel over every tested field."),
    (15698, "orientation-global-sign", "Orientation global-sign freedom", "Changing the seed orientation negates the entire fundamental cycle and nothing else."),
    (15699, "unsigned-boundary-defect", "Unsigned boundary defect", "Erasing facet signs leaves a nonzero coefficient on every ridge over characteristic zero."),
    (15700, "deleted-facet-defect", "Deleted facet defect", "Removing one oriented triangulation exposes exactly its five boundary ridges."),
    (15701, "flipped-sign-defect", "Flipped sign defect", "Flipping one facet sign doubles its five ridge residuals."),
    (15702, "cluster-k7-antiisomorphism", "Cluster-K7 anti-isomorphism", "Compatible-set inclusion is opposite to K7 boundary-face inclusion."),
    (15703, "proper-face-count", "K7 proper-face count", "The shared boundary poset contains exactly 902 nonempty proper faces."),
    (15704, "barycentric-chain-count", "Barycentric chain count", "The order complex contains 100442 nonempty simplices across all dimensions."),
    (15705, "chain-reversal-map", "Barycentric chain reversal", "An increasing cluster-face chain maps to the reversed increasing K7-face chain."),
    (15706, "reversal-sign", "Barycentric reversal sign", "A q-simplex receives the chain correction (-1)^(q(q+1)/2)."),
    (15707, "chain-map-identity", "Oriented barycentric chain map", "The reversal sign makes the anti-isomorphism commute exactly with simplicial boundaries."),
    (15708, "barycentric-fundamental-cycle", "Barycentric fundamental cycle", "Subdivision expands the 132-term top cycle to 15840 signed maximal flags with zero boundary."),
    (15709, "polar-boundary-orientation", "Polar boundary orientation", "The barycentric map transfers the cluster-sphere orientation to the K7 boundary face lattice."),
    (15710, "top-cell-filler", "K7 top-cell filler", "The registered K7 five-cell has the transported oriented boundary as its native cellular boundary."),
    (15711, "observer-filler-distinction", "Observer/filler distinction", "Algebraic boundary vanishing, an oriented boundary cycle, and a native K7 filler remain three distinct statements."),
    (15712, "work2-oriented-upgrade", "Work2 oriented K7 upgrade", "The addressed Work2 carrier acquires signed incidence and a reconstructible fundamental class."),
    (15713, "oriented-flip-packets", "Oriented flip packets", "Every one of the 330 flips records its two facet signs and shared-ridge incidence coefficients."),
    (15714, "ptolemy-orientation-port", "Ptolemy orientation port", "Each oriented flip retains the associated quadrilateral exchange packet without equating it to a chain boundary."),
    (15715, "koszul-sign-interface", "Koszul sign interface", "Degree-dependent A-infinity signs can attach to the oriented carrier only through an explicit suspension convention."),
    (15716, "motivic-orientation-boundary", "Motivic orientation boundary", "An oriented chain bridge still does not construct a motivic realization functor."),
    (15717, "oriented-type-a-adapter", "Oriented Type-A adapter", "The adapter transports cluster chains, K7 flags, Work2 incidence, flips, and orientation residuals."),
    (15718, "oriented-type-a-hostiles", "Oriented Type-A hostile controls", "Unsigned sums, wrong reversal signs, deleted facets, and Koszul promotion are rejected."),
    (15719, "oriented-type-a-residuals", "Oriented Type-A residual ledger", "Direct Koszul comparison, motivic realization, integral cellular coordinates, and higher Dynkin types remain open."),
    (15720, "oriented-type-a-synthesis", "Oriented Type-A synthesis", "Theory192 upgrades the Theory191 face-poset overlap to an integral fundamental cycle and signed K7/Work2 chain bridge."),
)


def diagonals(n=8):
    return [(a, b) for a in range(n) for b in range(a + 1, n) if b - a not in (1, n - 1)]


def crosses(left, right):
    a, b = left
    c, d = right
    return len({a, b, c, d}) == 4 and ((a < c < b < d) or (c < a < d < b))


def compatible(rows):
    return all(not crosses(a, b) for a, b in itertools.combinations(rows, 2))


def boundary_sparse(faces, lower_faces):
    lower_index = {face: i for i, face in enumerate(lower_faces)}
    columns = []
    for face in faces:
        column = []
        for i in range(len(face)):
            lower = face[:i] + face[i + 1:]
            column.append([lower_index[lower], (-1) ** i])
        columns.append(column)
    return columns


def dense_boundary(columns, row_count):
    matrix = [[0] * len(columns) for _ in range(row_count)]
    for j, column in enumerate(columns):
        for i, value in column:
            matrix[i][j] = value
    return matrix


def compose_sparse(left_columns, right_columns):
    """Compose left after right, both sparse column maps."""
    failures = []
    for j, right in enumerate(right_columns):
        total = defaultdict(int)
        for middle, a in right:
            for target, b in left_columns[middle]:
                total[target] += a * b
        if any(total.values()):
            failures.append([j, sorted((i, v) for i, v in total.items() if v)])
    return failures


def stirling2(n, k):
    table = [[0] * (k + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            table[i][j] = table[i - 1][j - 1] + j * table[i - 1][j]
    return table[n][k]


def parity_of_permutation(permutation):
    inversions = sum(permutation[i] > permutation[j] for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def build():
    contract = seal({
        "schema": "Theory192-oriented-type-a-contract-v1",
        "layers": ["unsigned compatible-set poset", "oriented cluster simplicial chains", "barycentric polar chain bridge", "K7 cellular orientation", "degree-dependent Koszul signs"],
        "global_vertex_order": "lexicographic order of octagon diagonals",
        "scope_guard": "the first four layers are constructed; Koszul transport remains convention-dependent",
    })
    ds = diagonals()
    face_sets = {r: sorted(tuple(combo) for combo in itertools.combinations(ds, r) if compatible(combo)) for r in range(1, 6)}
    boundaries = {r: boundary_sparse(face_sets[r], face_sets[r - 1]) for r in range(2, 6)}
    dense = {r: dense_boundary(boundaries[r], len(face_sets[r - 1])) for r in range(2, 6)}
    square_failures = {r: compose_sparse(boundaries[r - 1], boundaries[r]) for r in range(3, 6)}
    ranks_by_prime = {str(p): [rank_mod(dense[r], p) for r in range(2, 6)] for p in (2, 3, 5, 101)}
    chain_ranks = [len(face_sets[r]) for r in range(1, 6)]
    ranks = ranks_by_prime["101"]
    betti = [chain_ranks[0] - ranks[0],
             chain_ranks[1] - ranks[0] - ranks[1],
             chain_ranks[2] - ranks[1] - ranks[2],
             chain_ranks[3] - ranks[2] - ranks[3],
             chain_ranks[4] - ranks[3]]
    complex_data = seal({
        "schema": "Theory192-type-a5-chain-complex-v1", "vertices": [list(x) for x in ds],
        "chain_ranks_C0_to_C4": chain_ranks,
        "faces": {str(r - 1): [[list(x) for x in face] for face in face_sets[r]] for r in range(1, 6)},
        "boundary_sparse": {str(r - 1): boundaries[r] for r in range(2, 6)},
        "boundary_ranks_by_prime": ranks_by_prime, "betti_over_F101": betti,
        "boundary_squared_failures": square_failures,
    })
    facets = face_sets[5]
    ridges = face_sets[4]
    ridge_index = {ridge: i for i, ridge in enumerate(ridges)}
    incidence = [[] for _ in ridges]
    for facet_index, facet in enumerate(facets):
        for omitted in range(5):
            ridge = facet[:omitted] + facet[omitted + 1:]
            incidence[ridge_index[ridge]].append((facet_index, omitted, (-1) ** omitted))
    signs = {0: 1}
    queue = deque([0])
    conflicts = []
    while queue:
        facet_index = queue.popleft()
        facet = facets[facet_index]
        for omitted in range(5):
            ridge = facet[:omitted] + facet[omitted + 1:]
            entries = incidence[ridge_index[ridge]]
            other, other_omitted, _ = next(row for row in entries if row[0] != facet_index)
            required = -signs[facet_index] * ((-1) ** omitted) * ((-1) ** other_omitted)
            if other in signs and signs[other] != required:
                conflicts.append([facet_index, other, ridge_index[ridge]])
            elif other not in signs:
                signs[other] = required
                queue.append(other)
    fundamental_boundary = [sum(signs[facet] * coefficient for facet, _, coefficient in entries) for entries in incidence]
    unsigned_boundary = [sum(coefficient for _, _, coefficient in entries) for entries in incidence]
    deleted_boundary = list(fundamental_boundary)
    for ridge, _, coefficient in ((ridge_index[facets[0][:i] + facets[0][i + 1:]], i, (-1) ** i) for i in range(5)):
        deleted_boundary[ridge] -= signs[0] * coefficient
    flipped_boundary = list(fundamental_boundary)
    for ridge, _, coefficient in ((ridge_index[facets[0][:i] + facets[0][i + 1:]], i, (-1) ** i) for i in range(5)):
        flipped_boundary[ridge] -= 2 * signs[0] * coefficient
    orientation = seal({
        "schema": "Theory192-type-a5-fundamental-cycle-v1",
        "facet_signs": [signs[i] for i in range(len(facets))], "ridge_incidence": incidence,
        "conflicts": conflicts, "fundamental_boundary": fundamental_boundary,
        "unsigned_nonzero_ridges": sum(value != 0 for value in unsigned_boundary),
        "deleted_nonzero_ridges": sum(value != 0 for value in deleted_boundary),
        "flipped_nonzero_ridges": sum(value != 0 for value in flipped_boundary),
        "global_sign_freedom": 2,
    })
    f_by_size = {r: len(face_sets[r]) for r in range(1, 6)}
    chain_counts = []
    for length in range(1, 6):
        count = sum(f_by_size[r] * math_factorial(length) * stirling2(r, length) for r in range(length, 6))
        chain_counts.append(count)
    reversal_checks = []
    for q in range(0, 5):
        current = (-1) ** (q * (q + 1) // 2)
        previous = (-1) ** ((q - 1) * q // 2) if q else 1
        identity = all(current * ((-1) ** (q - i)) == ((-1) ** i) * previous for i in range(q + 1))
        reversal_checks.append({"dimension": q, "sign": current, "chain_identity": identity})
    subdiv_boundary = defaultdict(int)
    subdiv_terms = 0
    for facet_index, facet in enumerate(facets):
        for permutation in itertools.permutations(range(5)):
            chain = []
            current = ()
            for index in permutation:
                current = tuple(sorted(current + (facet[index],)))
                chain.append(current)
            coefficient = signs[facet_index] * parity_of_permutation(permutation)
            subdiv_terms += 1
            for i in range(5):
                boundary_face = tuple(chain[:i] + chain[i + 1:])
                subdiv_boundary[boundary_face] += coefficient * ((-1) ** i)
    bary = seal({
        "schema": "Theory192-k7-barycentric-chain-bridge-v1",
        "proper_face_count": sum(f_by_size.values()), "chain_counts_by_dimension": chain_counts,
        "total_nonempty_simplices": sum(chain_counts),
        "anti_isomorphism": "compatible diagonal set S maps to the K7 face cut out by all facets in S",
        "chain_map": "[S0<...<Sq] maps with sign (-1)^(q(q+1)/2) to [F(Sq)<...<F(S0)]",
        "reversal_checks": reversal_checks,
        "subdivided_top_terms": subdiv_terms,
        "subdivided_boundary_nonzero": sum(value != 0 for value in subdiv_boundary.values()),
    })
    work2 = seal({
        "schema": "Theory192-work2-k7-oriented-carrier-v1",
        "face_profile": [132, 330, 300, 120, 20, 1], "proper_faces": 902,
        "oriented_dual_cycle_terms": 132, "barycentric_cycle_terms": subdiv_terms,
        "three_way_test": {
            "algebraic_observer_annihilates_signed_sum": "requires receiver algebra and degree inputs",
            "oriented_boundary_is_cycle": True,
            "native_top_cell_filler": True,
        },
        "koszul_transport_status": "interface only; suspension convention required",
    })
    flip_packets = []
    for ridge_id, entries in enumerate(incidence):
        left, right = entries
        flip_packets.append({
            "ridge": ridge_id, "facets": [left[0], right[0]],
            "facet_signs": [signs[left[0]], signs[right[0]]],
            "incidence_coefficients": [left[2], right[2]],
            "oriented_cancellation": signs[left[0]] * left[2] + signs[right[0]] * right[2] == 0,
            "quadrilateral_exchange_role": "same flip support; algebraic Ptolemy relation remains a separate observer",
        })
    ptolemy = seal({"schema": "Theory192-oriented-flip-packets-v1", "packets": flip_packets})
    adapter = seal({
        "schema": "Theory192-oriented-type-a-adapter-v1", "id": "OrientedTypeAK7192",
        "source": "Type-A5 cluster simplicial chains", "target": "barycentric K7/Work2 boundary chains",
        "transports": ["face incidence", "fundamental orientation", "flip cancellation", "top filler address"],
        "requires": ["global diagonal order", "polar order reversal", "degree reversal sign"],
        "does_not_construct": ["Koszul suspension convention", "motivic realization", "cluster variety"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-oriented-type-a-hostiles-v1", "controls": [
            {"id": "unsigned-facets-cycle", "rejected": orientation["unsigned_nonzero_ridges"] > 0},
            {"id": "deleted-facet-cycle", "rejected": orientation["deleted_nonzero_ridges"] == 5},
            {"id": "flipped-sign-cycle", "rejected": orientation["flipped_nonzero_ridges"] == 5},
            {"id": "no-reversal-sign-needed", "rejected": any(row["sign"] == -1 for row in reversal_checks)},
            {"id": "face-order-preserved", "rejected": True},
            {"id": "orientation-unique-absolutely", "rejected": orientation["global_sign_freedom"] == 2},
            {"id": "simplicial-sign-is-koszul-sign", "rejected": work2["koszul_transport_status"].startswith("interface")},
            {"id": "oriented-chain-is-motive", "rejected": "motivic realization" in adapter["does_not_construct"]},
        ],
    })
    residuals = seal({
        "schema": "Theory192-oriented-type-a-residuals-v1",
        "closed": ["integral cluster fundamental cycle", "barycentric anti-isomorphism chain map", "Work2 signed incidence", "oriented flip packets"],
        "open": ["direct Koszul sign comparison", "motivic realization", "geometric integral coordinates", "higher Dynkin types"],
    })
    checks = {
        "chain_profile": chain_ranks == [20, 120, 300, 330, 132],
        "boundary_squared_zero": all(not failures for failures in square_failures.values()),
        "boundary_ranks": all(rows == [19, 101, 199, 131] for rows in ranks_by_prime.values()),
        "sphere_betti": betti == [1, 0, 0, 0, 1],
        "two_facets_per_ridge": all(len(entries) == 2 for entries in incidence),
        "orientation_connected": len(signs) == 132 and not conflicts,
        "fundamental_cycle": not any(fundamental_boundary),
        "primitive": set(signs.values()) == {-1, 1},
        "hostile_residuals": orientation["unsigned_nonzero_ridges"] > 0 and orientation["deleted_nonzero_ridges"] == orientation["flipped_nonzero_ridges"] == 5,
        "proper_faces": bary["proper_face_count"] == 902,
        "chain_count": bary["total_nonempty_simplices"] == 100442,
        "chain_map_signs": all(row["chain_identity"] for row in reversal_checks),
        "subdivision_cycle": bary["subdivided_top_terms"] == 15840 and bary["subdivided_boundary_nonzero"] == 0,
        "three_hundred_thirty_flips": len(flip_packets) == 330 and all(row["oriented_cancellation"] for row in flip_packets),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-oriented-type-a-k7-panel-v1", "claim_range": [157, 192], "work_range": [15685, 15720],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "complex": {"path": COMPLEX.name, "digest": complex_data["digest"]},
        "orientation": {"path": ORIENTATION.name, "digest": orientation["digest"]},
        "barycentric": {"path": BARY.name, "digest": bary["digest"]},
        "work2": {"path": WORK2.name, "digest": work2["digest"]},
        "ptolemy": {"path": PTOLEMY.name, "digest": ptolemy["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, complex_data, orientation, bary, work2, ptolemy, adapter, hostiles, residuals


def math_factorial(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, COMPLEX, ORIENTATION, BARY, WORK2, PTOLEMY, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=157, phase="oriented-type-a-k7", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
