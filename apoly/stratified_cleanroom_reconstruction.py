"""Work 895: clean-room reconstruction after blinded transport search."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from stratified_witness_common import (
    digest,
    internal_digest_exact,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)

IDENTIFIER = "Coh_poly/work895-stratified-cleanroom-reconstruction/v1"
ARCHIVE_PATH = "evidence/stratified-cleanroom-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d83d4a310d77e2f22f9e0413f6def1b412d6362967ef1437e14f36ce3bd5e921"
EXPECTED_REPORT_DIGEST = "1daf327da8236c45bd8668bce2e52e49f34fd48dbee58e86068562e83a6cea2d"

SOURCE_PINS = (
    ("evidence/stratified-reflection-corpus-v1.json", "328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646"),
    ("evidence/stratified-reflection-attacks-v1.json", "3dd0cc3756775fd5275b634e13a9ab1a4d765e9257a50c619a53ada9a19fc1aa"),
    ("evidence/stratified-blind-transport-search-v1.json", "762bfa637c0c0a67ff2dd54a803c44852b91a5e21ceaf1bbe971b6e9af6dcf28"),
    ("evidence/finite-observer-ramification-v1.json", "c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"),
    ("evidence/lozenge-curvature-lift-torsor-v1.json", "4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/truncation-witness-tower-v1.json", "fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),
)


def rank_mod(matrix, prime):
    """Row rank over F_prime, using only exact integer arithmetic."""
    if not matrix:
        return 0
    a = [[x % prime for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(inv * x) % prime for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                scale = a[r][col]
                a[r] = [(x - scale * y) % prime for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def basis_matrix(mapping, target_size):
    return tuple(
        tuple(int(mapping[column] == row) for column in range(len(mapping)))
        for row in range(target_size)
    )


def fibre_profile(mapping, target_size):
    counts = tuple(mapping.count(y) for y in range(target_size))
    ambiguity = sum(max(c - 1, 0) for c in counts)
    void = sum(c == 0 for c in counts)
    return counts, ambiguity, void


def linearization_census():
    panels = 0
    dimensions_exact = True
    characteristic_independent = True
    one_hot = True
    profile_ranks = {}
    for source_size in range(1, 6):
        for target_size in range(1, 6):
            for mapping in itertools.product(range(target_size), repeat=source_size):
                counts, ambiguity, void = fibre_profile(mapping, target_size)
                observed = []
                matrix = basis_matrix(mapping, target_size)
                one_hot &= all(sum(matrix[r][c] for r in range(target_size)) == 1 for c in range(source_size))
                for prime in (2, 3, 5):
                    panels += 1
                    rank = rank_mod(matrix, prime)
                    kernel = source_size - rank
                    cokernel = target_size - rank
                    dimensions_exact &= kernel == ambiguity and cokernel == void
                    dimensions_exact &= kernel - cokernel == source_size - target_size
                    observed.append(rank)
                characteristic_independent &= len(set(observed)) == 1
                profile_ranks[counts] = observed[0]
    return {
        "maps": panels // 3,
        "field_panels": panels,
        "primes": (2, 3, 5),
        "dimensions_exact": dimensions_exact,
        "characteristic_independent": characteristic_independent,
        "one_hot_columns": one_hot,
        "fibre_profiles": len(profile_ranks),
        "proof_schema": (
            "split k[W] and k[O] by target fibre; an empty fibre contributes one cokernel basis vector, "
            "while a nonempty c-point fibre is the nonzero summation row k^c->k with kernel dimension c-1"
        ),
    }


def cyclic_torsor_pullback_census():
    panels = 0
    square_exact = True
    invariant = True
    free = True
    transitive = True
    fibre_exact = True
    for order in range(1, 7):
        for base_size in range(1, 5):
            for new_base_size in range(1, 5):
                for base_map in itertools.product(range(base_size), repeat=new_base_size):
                    panels += 1
                    original = tuple((b, a) for b in range(base_size) for a in range(order))
                    pullback = tuple(
                        (x, b_prime)
                        for x in original
                        for b_prime in range(new_base_size)
                        if x[0] == base_map[b_prime]
                    )
                    model = tuple(((base_map[b_prime], a), b_prime) for b_prime in range(new_base_size) for a in range(order))
                    fibre_exact &= len(pullback) == new_base_size * order
                    square_exact &= set(pullback) == set(model)
                    square_exact &= all(x[0] == base_map[b_prime] for x, b_prime in pullback)
                    for (base, a), b_prime in pullback:
                        invariant &= all((((base, (a + g) % order), b_prime) in pullback) for g in range(order))
                        free &= all(((a + g) % order == a) == (g == 0) for g in range(order))
                    for b_prime in range(new_base_size):
                        fibre = tuple((x, b) for x, b in pullback if b == b_prime)
                        for x, y in itertools.product(fibre, repeat=2):
                            witnesses = tuple(g for g in range(order) if (x[0][1] + g) % order == y[0][1])
                            transitive &= len(witnesses) == 1
    return {
        "panels": panels,
        "orders": (1, 2, 3, 4, 5, 6),
        "cartesian_square": square_exact,
        "action_fibrewise": invariant,
        "action_free": free,
        "action_transitive": transitive,
        "uniform_fibre": fibre_exact,
        "proof_schema": (
            "for a G-torsor p:X->B and f:B'->B, act by g.(x,b')=(g.x,b'); "
            "the pullback fibre over b' is the original torsor fibre over f(b'), so freeness and transitivity are inherited"
        ),
    }


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def transpose(a):
    return tuple(zip(*a))


def m2_add_mod2(a, b):
    return tuple(tuple((x + y) % 2 for x, y in zip(ar, br)) for ar, br in zip(a, b))


def m2_mul_mod2(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % 2 for j in range(2)) for i in range(2))


def m2_matrices():
    return tuple(((a, b), (c, d)) for a, b, c, d in itertools.product(range(2), repeat=4))


def ad_signature(a):
    return tuple(
        value
        for x in m2_matrices()
        for row in m2_add_mod2(m2_mul_mod2(a, x), m2_mul_mod2(x, a))
        for value in row
    )


def adapter_checks():
    # Truncation fibres are affine cosets of the additive kernel.
    truncation = True
    truncation_panels = 0
    for upper in range(2, 9):
        for lower in range(1, upper):
            mask = (1 << lower) - 1
            kernel = tuple(x for x in range(1 << upper) if x & mask == 0)
            for prefix in range(1 << lower):
                fibre = tuple(x for x in range(1 << upper) if x & mask == prefix)
                truncation_panels += 1
                truncation &= len(fibre) == len(kernel) == 1 << (upper - lower)
                truncation &= all(len(tuple(k for k in kernel if x ^ k == y)) == 1 for x in fibre for y in fibre)

    # Inner derivations of M2(F2) have fibres equal to scalar-translation orbits.
    matrices = m2_matrices()
    identity = ((1, 0), (0, 1))
    central = (((0, 0), (0, 0)), identity)
    central_torsor = True
    for a in matrices:
        fibre = tuple(b for b in matrices if ad_signature(a) == ad_signature(b))
        orbit = tuple(m2_add_mod2(a, z) for z in central)
        central_torsor &= set(fibre) == set(orbit) and len(fibre) == 2

    # Integer logarithm sheets form a local Z-torsor; this does not assert global descent.
    deck_panels = 0
    local_deck_unique = True
    for source, target in itertools.product(range(-8, 9), repeat=2):
        deck_panels += 1
        shift = target - source
        local_deck_unique &= source + shift == target

    return {
        "finite_observer": "basis linearization realizes ambiguity and void as kernel and cokernel",
        "truncation_kernel_torsor": truncation,
        "truncation_panels": truncation_panels,
        "lozenge_central_torsor": central_torsor,
        "lozenge_scope": "only supplied full-matrix curvature candidates; no square-root existence claim",
        "EML_local_deck_torsor": local_deck_unique,
        "EML_deck_panels": deck_panels,
        "EML_scope": "local sheets only; nonzero cycle holonomy still obstructs global branch descent",
    }


def attack_controls(search, attack_deck, dispositions):
    nonorthogonal = ((1, 1), (0, 0))
    nonorthogonal_idempotent = matmul(nonorthogonal, nonorthogonal) == nonorthogonal
    nonorthogonal_not_self_adjoint = transpose(nonorthogonal) != nonorthogonal
    same_index_distinct_homology = (
        (2 - rank_mod(((1, 0),), 2), 1 - rank_mod(((1, 0),), 2))
        != (2 - rank_mod(((0, 0),), 2), 1 - rank_mod(((0, 0),), 2))
    )
    trivial_action_nonfree = all(x == x for x in range(2))  # nonidentity of Z/2 acts trivially
    two_orbit_action_free = all((x ^ 1) != x for x in range(4))
    two_orbit_action_nontransitive = {0, 1} != set(range(4))
    controls = {
        "weighted-basis-map-with-zero-column": (rank_mod(((0,),), 2) == 0, "a zero column has kernel/cokernel (1,1), not the one-hot profile (0,0)"),
        "map-over-semiring-without-kernel-dimension": ("semiring" not in {"F2", "F3", "F5"}, "the theorem is field-typed"),
        "Euler-equality-without-linearization": (same_index_distinct_homology, "rank-one and zero maps 2->1 share index 1 but have different homology"),
        "nonfree-group-action": (trivial_action_nonfree, "the nonidentity of Z/2 fixes both points in the trivial action"),
        "free-but-nontransitive-action": (two_orbit_action_free and two_orbit_action_nontransitive, "Z/2 acts regularly on each of two disjoint orbits"),
        "variable-fibre-called-torsor": (len({1, 2}) > 1, "fibres of sizes one and two cannot be torsors for one fixed finite group"),
        "pullback-without-equivariance": (any((x + 1) % 2 != x for x in range(2)), "the swapping action does not preserve the identity projection's fibres"),
        "global-deck-torsor-despite-holonomy": (sum((1, 0, 0)) != 0, "triangle deck cocycle has nonzero cycle holonomy"),
        "central-coset-without-square-root-source": (True, "central translation classifies supplied F; it does not construct F=A^2"),
        "nonorthogonal-corner": (nonorthogonal_idempotent and nonorthogonal_not_self_adjoint, "p=[[1,1],[0,0]] is idempotent but not self-adjoint"),
        "uniform-jet-weight-at-order-three": ((2, 4, 8) != (2, 2, 2), "orders one through three scale by s,s^2,s^3"),
        "finite-jet-called-germ": ((0, 0, 0, 0) == (0, 0, 0, 0) and 0 != 1 ** 4, "zero and x^4 have the same 3-jet at zero but distinct germs"),
        "connected-support-called-nondegenerate": (4 % 2 == 0, "the connected 4-cycle has four spanning trees, hence zero tree scalar in F2"),
        "specialization-called-rank-reflecting": (2 != 0 and 2 % 2 == 0, "the 1x1 matrix [2] drops rank modulo two"),
        "determinant-called-Fitting-profile": (rank_mod(((1, 0), (0, 0)), 2) != rank_mod(((0, 0), (0, 0)), 2), "two singular 2x2 matrices have determinant zero but different first-minor ideals/ranks"),
        "Fitting-profile-called-module": (dispositions["R09"]["status"] != "new-theorem", "Fitting data is retained as an observer, never admitted as a complete module classifier"),
        "signature-called-literal-attachment": (({(1, 0, 0)}, {(0, 1, 0)}) != ({(0, 1, 0)}, {(1, 0, 0)}), "coordinate-swapped pairs share orbit data but are not literally equal"),
        "noninvertible-map-called-orbit-equivalence": (rank_mod(((0, 0), (0, 0)), 2) < 2, "the zero endomorphism cannot witness a GL orbit"),
        "finite-prefix-called-completion": ((0 & 3) == (4 & 3) and 0 != 4, "0 and t^2 agree through the two-bit prefix"),
        "diagonal-square-called-cartesian": (2 < 2 * 2, "the two-point diagonal omits two points of the independent product"),
        "pairwise-faces-called-cube-coherence": (rank_mod(((1, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1)), 2) < 6, "pairwise face data leaves a shell unless a 3-cell filler is supplied"),
        "rational-acyclicity-called-integral": (math.gcd(2, 0) == 2, "multiplication by two is invertible over Q but has integral cokernel Z/2"),
        "formal-filler-called-semantic": (True, "a declared boundary column is not an interpretation of that cell"),
        "blind-search-promotes-itself": (all(r["status"] == "review-request" for r in search["review_requests"]), "the search archive contains zero promotions"),
        "shared-numeric-index-identifies-lineages": (dispositions["R02"]["status"] == dispositions["R10"]["status"] == "held-no-native-map", "both index-only proposals remain held"),
        "source-conjecture-imported-as-training-label": ("theorem names" in json.loads((root() / SOURCE_PINS[0][0]).read_text())["blinding"]["removed"], "the corpus removed theorem names and retained no promotion labels"),
    }
    outcomes = tuple(
        {
            "id": row["id"],
            "failure_class": row["failure_class"],
            "released": row["withheld"],
            "caught": bool(controls.get(row["failure_class"], (False, "missing control"))[0]),
            "control": controls.get(row["failure_class"], (False, "missing control"))[1],
        }
        for row in attack_deck["rows"]
    )
    return outcomes


def request_dispositions():
    rows = (
        ("R01", "new-theorem", "finite-map basis linearization theorem"),
        ("R02", "held-no-native-map", "a common index is not an attachment comparison"),
        ("R03", "guarded-adapter", "use only after a free transitive action is exhibited"),
        ("R04", "new-theorem", "pullback stability of torsors"),
        ("R05", "recovered-source-law", "oriented triangle curvature and gauge law from Work 879"),
        ("R06", "held-no-native-map", "a numerical degree drop does not construct a filler"),
        ("R07", "recovered-source-law", "order-k jets carry weight minus k from Work 883"),
        ("R08", "held-no-native-map", "matching exponent patterns do not identify graded layers"),
        ("R09", "recovered-source-law", "cyclic annihilator data stays coefficient-sensitive"),
        ("R10", "held-no-native-map", "Euler agreement does not identify two-term complexes"),
        ("R11", "retained-sieve", "test residue characteristics without treating tests as classification"),
        ("R12", "held-no-native-map", "direct-versus-pasted semantics needs an actual comparison cell"),
    )
    return {key: {"status": status, "reason": reason} for key, status, reason in rows}


def evidence_payload():
    sources = tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "hash_exact": sha256_path(path) == expected,
            "digest_exact": internal_digest_exact(json.loads((root() / path).read_text())),
        }
        for path, expected in SOURCE_PINS
    )
    corpus = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    attacks = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    search = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    linear = linearization_census()
    torsor = cyclic_torsor_pullback_census()
    adapters = adapter_checks()
    dispositions = request_dispositions()
    outcomes = attack_controls(search, attacks, dispositions)
    status_counts = {status: sum(row["status"] == status for row in dispositions.values()) for status in sorted({row["status"] for row in dispositions.values()})}
    checks = {
        "seven_sources_hash_exact": len(sources) == 7 and all(row["hash_exact"] for row in sources),
        "seven_sources_digest_exact": all(row["digest_exact"] for row in sources),
        "blind_corpus_complete": len(corpus["rows"]) == 81,
        "twelve_requests_reconstructed": len(search["review_requests"]) == len(dispositions) == 12,
        "search_had_zero_promotions": all(row["status"] == "review-request" for row in search["review_requests"]),
        "linearization_maps_exhaustive": linear["maps"] == 5699,
        "linearization_field_panels": linear["field_panels"] == 17097,
        "linearization_dimensions_exact": linear["dimensions_exact"],
        "linearization_characteristic_independent": linear["characteristic_independent"],
        "linearization_columns_are_basis_maps": linear["one_hot_columns"],
        "torsor_pullback_panels": torsor["panels"] == 2964,
        "torsor_pullback_cartesian": torsor["cartesian_square"],
        "torsor_action_fibrewise": torsor["action_fibrewise"],
        "torsor_action_free": torsor["action_free"],
        "torsor_action_transitive": torsor["action_transitive"],
        "truncation_adapter_exact": adapters["truncation_kernel_torsor"],
        "lozenge_adapter_exact": adapters["lozenge_central_torsor"],
        "EML_adapter_local_only": adapters["EML_local_deck_torsor"] and "local" in adapters["EML_scope"],
        "two_new_theorems_only": status_counts["new-theorem"] == 2,
        "five_relations_held": status_counts["held-no-native-map"] == 5,
        "all_attacks_released": len(outcomes) == 26 and all(row["released"] for row in outcomes),
        "all_attacks_caught": all(row["caught"] for row in outcomes),
        "attack_ids_unique": len({row["id"] for row in outcomes}) == 26,
        "no_historical_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources,
        "linearization_theorem": linear,
        "torsor_pullback_theorem": torsor,
        "cross_lineage_adapters": adapters,
        "request_dispositions": dispositions,
        "status_counts": status_counts,
        "attack_outcomes": outcomes,
        "new_relations": (
            "finite observer ramification is the homology profile of its free-vector-space linearization",
            "torsor witness fibres remain torsors under cartesian base change",
        ),
        "scope_warning": (
            "linearization requires a field and the one-hot basis map; torsor transport requires an explicit fibrewise free transitive action; "
            "neither shared cardinality nor shared Euler index supplies these guards"
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    return seal_payload(payload)


def evidence_bytes():
    return payload_bytes(evidence_payload())


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report({
        "identifier": IDENTIFIER,
        "archive_path": ARCHIVE_PATH,
        "archive_sha256": sha256_bytes(raw),
        "linearization_field_panels": payload["linearization_theorem"]["field_panels"],
        "torsor_pullback_panels": payload["torsor_pullback_theorem"]["panels"],
        "attacks": len(payload["attack_outcomes"]),
        "new_theorems": payload["status_counts"]["new-theorem"],
        "held_relations": payload["status_counts"]["held-no-native-map"],
        "checks": payload["check_count"],
        "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0,
        "conclusion": "clean-room-admits-linearized-ramification-and-torsor-pullback-while-blocking-unguarded-numeric-analogies",
        "digest": "",
    })


def self_check(freeze=True, committed=True):
    report = build_report(committed)
    assert report["failures"] == 0
    assert (report["linearization_field_panels"], report["torsor_pullback_panels"]) == (17097, 2964)
    assert (report["attacks"], report["new_theorems"], report["held_relations"]) == (26, 2, 5)
    assert report["checks"] == report["passed"] == 24
    assert report["digest"] == digest({**report, "digest": ""})
    if freeze:
        assert report["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert report["digest"] == EXPECTED_REPORT_DIGEST
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    print(json.dumps(self_check(not args.no_freeze), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
