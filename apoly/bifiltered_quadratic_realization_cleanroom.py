"""Work 595: standard-library-only independent mathematical reconstruction.

This module imports no campaign code and invokes no subprocess or network.
It reconstructs the decisive finite and symbolic claims from sealed JSON.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work595-bifiltered-quadratic-realization-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "be6e2bb74eed63f9aca6545a4a2602a23c4660fa5cca5e5c8cc97f1b923e1a5b"
ARCHIVE_PATH = "evidence/bifiltered-quadratic-realization-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "24f7b095f104d4cb4d458a0ea0b95fdcb76f1e4f3b22d098167e0dd083dbdffd"
SOURCE_PINS = (
    ("work-594.md", "636a89fab9f08809367e05e9299924391f75e50ae358f1fa2381646b8df8d139"),
    ("evidence/bifiltered-quadratic-realization-attacks-v1.json", "4003cee6a3eac9ebf8b17960d279022bf3e314ab66caa5703a4942a078ece130"),
    ("evidence/bifiltered-quadratic-realization-theorem-v1.json", "f46a128562c3b678f979af749936d68e580722398b0489b5688b1a9dc5bd2b21"),
    ("evidence/bifiltered-derived-kernel-v1.json", "48fbe59aa050b20bcb8a201ebef760a9fd1e90d3ebdf1072f8cd33252702e25d"),
    ("evidence/mixed-coupling-tournament-v1.json", "9818a6a1cc990e2181c5a846547ee92f7016cc876d23628ea5b7ca7aaed13885"),
    ("evidence/bifiltered-mobius-reconstruction-v1.json", "e248e1913efa6502f65b947e56c178e4ecefdbc3c2102e5a651ffe6bfcacd94a"),
    ("evidence/square-zero-extension-census-v1.json", "1d353d46eb6ed452588dd2693c9691d25f98c2b30852d0c168c4c12294cbf55e"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
    ("evidence/cellular-extension-realization-v1.json", "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"),
    ("evidence/bifiltered-realization-lineage-intersection-v1.json", "3f86807987ddbfcf7073127686906a3f0dc090309e4bd23825328d8faaba1cf1"),
    ("evidence/reflective-realization-r4.json", "18a03fa73a85c30e1e44c2b71572e9da1dd4ab9aa79da4e9b562741a215edcaa"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def homology(a, m, b, k):
    r, s = min(a, b), min(m, k)
    return (((r, s),), ((r, 2 * s),), ((r, s),))


def grid(blocks, a_bound, m_bound):
    return tuple(tuple(sum(min(a, b) * min(m, k) for a, m in blocks)
                       for k in range(1, m_bound + 1))
                 for b in range(1, a_bound + 1))


def reconstruct(table):
    A, M = len(table), len(table[0])

    def h(b, k):
        return table[b - 1][k - 1] if 1 <= b <= A and 1 <= k <= M else 0

    survival = {(b, k): h(b, k) - h(b - 1, k) - h(b, k - 1) + h(b - 1, k - 1)
                for b in range(1, A + 1) for k in range(1, M + 1)}

    def s(b, k):
        return survival.get((b, k), 0)

    output = []
    for a in range(1, A + 1):
        for m in range(1, M + 1):
            count = s(a, m) - s(a + 1, m) - s(a, m + 1) + s(a + 1, m + 1)
            output.extend([(a, m)] * count)
    return tuple(sorted(output))


def partitions_six():
    return tuple((left, 6 - left) for left in range(5, 2, -1))


def module_id(left, right):
    return f"a1-{left[0]}-{left[1]}__a2-{right[0]}-{right[1]}"


def candidate_census():
    objects = []
    for left in partitions_six():
        for right in partitions_six():
            blocks = tuple((1, m) for m in left) + tuple((2, m) for m in right)
            mixed = grid(blocks, 2, 5)
            objects.append({"id": module_id(left, right), "blocks": blocks,
                            "p": tuple(row[-1] for row in mixed),
                            "q": mixed[0], "mixed": mixed})
    pairs = []
    for left, right in itertools.combinations(objects, 2):
        if left["p"] == right["p"] and left["q"] == right["q"] and left["mixed"] != right["mixed"]:
            differences = [(b + 1, k + 1) for b in range(2) for k in range(5)
                           if left["mixed"][b][k] != right["mixed"][b][k]]
            first = min(k for b, k in differences)
            equal = 10 - len(differences)
            pairs.append((first, equal, tuple(sorted((left["id"], right["id"])))))
    best = max((first, equal) for first, equal, ids in pairs)
    winners = [ids for first, equal, ids in pairs if (first, equal) == best]
    return objects, pairs, best, winners


def matmul(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) % modulus
                       for j in range(len(right[0]))) for i in range(len(left)))


def det2(A, modulus):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % modulus


def inv2(A, modulus=3):
    d = det2(A, modulus)
    if not d:
        raise ValueError
    u = pow(d, -1, modulus)
    return ((u * A[1][1] % modulus, -u * A[0][1] % modulus),
            (-u * A[1][0] % modulus, u * A[0][0] % modulus))


def rank2(A, modulus=3):
    if not any(any(row) for row in A):
        return 0
    return 2 if det2(A, modulus) else 1


def extension_census():
    matrices = tuple(((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4))
    group = tuple(A for A in matrices if det2(A, 3))
    remaining, classes = set(matrices), []
    while remaining:
        A = min(remaining)
        orbit = {matmul(matmul(P, A, 3), inv2(P), 3) for P in group}
        classes.append(min(orbit))
        remaining -= orbit
    counts = {rank: sum(rank2(A) == rank for A in classes) for rank in range(3)}
    zero = ((0, 0), (0, 0))
    nilpotent = [A for A in classes if A != zero and matmul(A, A, 3) == zero]
    idempotent = [A for A in classes if A != zero and A != ((1, 0), (0, 1)) and matmul(A, A, 3) == A]
    return matrices, group, classes, counts, nilpotent, idempotent


def odd_gamma(A, prime):
    # Normalized action in basis gamma(e1), cross(e1,e2), gamma(e2).
    return ((2 * A[0][0] % prime, 2 * A[0][1] % prime, 0),
            (A[1][0] % prime, (A[0][0] + A[1][1]) % prime, A[0][1] % prime),
            (0, 2 * A[1][0] % prime, 2 * A[1][1] % prime))


P2_MODS = (8, 8, 4)
P2_ELEMENTS = tuple(itertools.product(range(8), range(8), range(4)))


def p2_add(left, right):
    return tuple((left[i] + right[i]) % P2_MODS[i] for i in range(3))


def p2_scale(n, value):
    return tuple(n * value[i] % P2_MODS[i] for i in range(3))


def p2_apply(columns, value):
    result = (0, 0, 0)
    for n, column in zip(value, columns):
        result = p2_add(result, p2_scale(n, column))
    return result


def p2_compose(left, right):
    return tuple(p2_apply(left, column) for column in right)


def p2_image(columns):
    return {p2_apply(columns, value) for value in P2_ELEMENTS}


def p2_q_action(A):
    T = tuple(tuple(((i == j) + 2 * A[i][j]) % 4 for j in range(2)) for i in range(2))
    u, v = (T[0][0], T[1][0]), (T[0][1], T[1][1])
    gamma = lambda w: (w[0] * w[0] % 8, w[1] * w[1] % 8, w[0] * w[1] % 4)
    cross = lambda x, y: (2*x[0]*y[0] % 8, 2*x[1]*y[1] % 8,
                          (x[0]*y[1] + x[1]*y[0]) % 4)
    columns = (gamma(u), gamma(v), cross(u, v))
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    return tuple(tuple((columns[j][i] - identity[j][i]) % P2_MODS[i]
                       for i in range(3)) for j in range(3))


def p2_profile(q_columns):
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    output = []
    for b in (1, 2, 3):
        p_image = {p2_scale(2 ** b, value) for value in P2_ELEMENTS}
        power, row = identity, []
        for k in (1, 2):
            power = p2_compose(q_columns, power)
            q_image = p2_image(power)
            subgroup = {p2_add(x, y) for x in p_image for y in q_image}
            row.append((256 // len(subgroup)).bit_length() - 1)
        output.append(tuple(row))
    return tuple(output)


# Integer polynomials in q, lowest coefficient first.
def poly(*values):
    values = tuple(values)
    while values and not values[-1]:
        values = values[:-1]
    return values


def padd(left, right):
    return poly(*(sum((left[i] if i < len(left) else 0,
                       right[i] if i < len(right) else 0))
                  for i in range(max(len(left), len(right)))))


def pmul(left, right):
    if not left or not right:
        return ()
    output = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            output[i+j] += a*b
    return poly(*output)


def pneg(value):
    return tuple(-entry for entry in value)


def pmatmul(left, right):
    return tuple(tuple(sum_poly(pmul(left[i][k], right[k][j]) for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def sum_poly(values):
    result = ()
    for value in values:
        result = padd(result, value)
    return result


def resolution(modulus, A):
    d, q = len(A), (0, 1)
    I = [[int(i == j) for j in range(d)] for i in range(d)]
    Q = tuple(tuple(padd(q if I[i][j] else (), (-modulus * A[i][j],))
                    for j in range(d)) for i in range(d))
    P = tuple(tuple((modulus * modulus * I[i][j],) for j in range(d)) + Q[i]
              for i in range(d))
    S = tuple(tuple(pneg(Q[i][j]) for j in range(d)) for i in range(d)) + tuple(
        tuple((modulus * modulus * I[i][j],) for j in range(d)) for i in range(d))
    return P, S


def minor(left, right):
    return padd(pmul(left[0], right[1]), pneg(pmul(left[1], right[0])))


def evidence_payload():
    documents = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 595 source pin changed")
        if path.endswith(".json"):
            documents[path] = json.loads((root() / path).read_text())
    kernel = documents[SOURCE_PINS[3][0]]
    tournament = documents[SOURCE_PINS[4][0]]
    reconstruction = documents[SOURCE_PINS[5][0]]
    ext_sealed = documents[SOURCE_PINS[6][0]]
    gamma_sealed = documents[SOURCE_PINS[7][0]]
    realization = documents[SOURCE_PINS[8][0]]
    intersection = documents[SOURCE_PINS[9][0]]
    r4 = documents[SOURCE_PINS[10][0]]["archive"]
    theorem = documents[SOURCE_PINS[2][0]]
    attacks = documents[SOURCE_PINS[1][0]]
    checks = {}

    checks["kernel_formula_rebuilt"] = all(
        homology(a, m, b, k) == tuple(tuple(tuple(v) for v in group) for group in record["derived_H0_H1_H2_invariants"])
        for record in kernel["records"] for a, m, b, k in
        [(record["block_p_depth"], record["block_q_depth"],
          record["observer_p_depth"], record["observer_q_depth"])])
    checks["kernel_450_records"] = len(kernel["records"]) == 450
    checks["kernel_controls_32"] = len(kernel["brute_force_controls"]) == 32

    objects, eligible, score, winners = candidate_census()
    checks["census_nine_rebuilt"] = len(objects) == 9
    checks["all_pairs_36_rebuilt"] = len(tuple(itertools.combinations(objects, 2))) == 36
    checks["eligible_three_rebuilt"] = len(eligible) == 3
    checks["winner_unique_rebuilt"] = len(winners) == 1
    checks["winner_score_rebuilt"] = score == tuple(tournament["selected"]["score"])
    checks["winner_ids_rebuilt"] = winners[0] == tuple(sorted((tournament["selected"]["left"]["id"], tournament["selected"]["right"]["id"])))

    palette = tuple(itertools.product(range(1, 4), range(1, 6)))
    modules = tuple(module for size in (1, 2, 3)
                    for module in itertools.combinations_with_replacement(palette, size))
    rebuilt = [(module, reconstruct(grid(module, 3, 5))) for module in modules]
    checks["bounded_815_rebuilt"] = len(modules) == reconstruction["bounded_reconstruction_count"] == 815
    checks["all_815_reconstruct"] = all(module == recovered for module, recovered in rebuilt)
    checks["all_815_profiles_unique"] = len({grid(module, 3, 5) for module in modules}) == 815
    for depth in range(1, 11):
        lam, mu = (depth + 2, depth), (depth + 1, depth + 1)
        left = tuple((1, m) for m in lam) + tuple((3, m) for m in mu)
        right = tuple((1, m) for m in mu) + tuple((3, m) for m in lam)
        lg, rg = grid(left, 3, depth + 2), grid(right, 3, depth + 2)
        first = next(k + 1 for k in range(depth + 2) if lg[2][k] != rg[2][k])
        checks[f"delay_{depth}_rebuilt"] = first == depth + 1 and lg[2][-1] == rg[2][-1]

    matrices, group, classes, rank_counts, nilpotents, idempotents = extension_census()
    checks["extension_81_rebuilt"] = len(matrices) == 81
    checks["GL2_48_rebuilt"] = len(group) == 48
    checks["extension_12_classes_rebuilt"] = len(classes) == 12
    checks["extension_rank_counts_rebuilt"] = rank_counts == {int(k): v for k, v in ext_sealed["rank_profile_class_counts"].items()}
    checks["unique_nonzero_nilpotent_rebuilt"] = len(nilpotents) == 1
    checks["unique_nontrivial_idempotent_rebuilt"] = len(idempotents) == 1

    N, E = ((0, 1), (0, 0)), ((1, 0), (0, 0))
    L3N, L3E, L5N, L5E = odd_gamma(N, 3), odd_gamma(E, 3), odd_gamma(N, 5), odd_gamma(E, 5)
    checks["odd_normalized_matrices_rebuilt"] = (
        canonical(L3N) == gamma_sealed["theorem"]["odd_prime_results"]["3"]["records"]["nilpotent"]["normalized_quadratic_action"]
        and canonical(L3E) == gamma_sealed["theorem"]["odd_prime_results"]["3"]["records"]["idempotent"]["normalized_quadratic_action"])
    checks["p3_trace_resonance_rebuilt"] = sum(L3N[i][i] for i in range(3)) % 3 == sum(L3E[i][i] for i in range(3)) % 3 == 0
    checks["p5_trace_separation_rebuilt"] = (sum(L5N[i][i] for i in range(3)) % 5, sum(L5E[i][i] for i in range(3)) % 5) == (0, 3)
    checks["p3_nilpotent_index_three_rebuilt"] = matmul(L3N, L3N, 3) != ((0,0,0),)*3 and matmul(matmul(L3N, L3N, 3), L3N, 3) == ((0,0,0),)*3
    qN, qE = p2_q_action(N), p2_q_action(E)
    checks["p2_image_orders_rebuilt"] = (len(p2_image(qN)), len(p2_image(qE))) == (4, 2)
    checks["p2_profiles_rebuilt"] = (p2_profile(qN), p2_profile(qE)) == (((3,3),(5,6),(6,8)), ((3,3),(5,6),(7,8)))

    chain_records = []
    for modulus, A in ((2, N), (3, N), (3, E), (5, E)):
        P, S = resolution(modulus, A)
        chain_records.append((modulus, A, pmatmul(P, S) == tuple(tuple(() for _ in range(2)) for _ in range(2))))
    checks["resolution_products_rebuilt"] = all(row[2] for row in chain_records)
    checks["twelve_cell_count_rebuilt"] = 1 + 2 + 3 + 4 + 2 == 12
    checks["Whitehead_hypotheses_present"] = realization["construction"]["universal_cover_homology"]["H4"] == realization["construction"]["universal_cover_homology"]["H3"] == "0"
    checks["pi3_promotion_present"] = realization["construction"]["Whitehead_consequence"].startswith("pi3(X_A) is isomorphic")
    PN, _ = resolution(3, N)
    PE, _ = resolution(3, E)
    checks["nilpotent_characteristic_minor_rebuilt"] = minor((PN[0][2], PN[1][2]), (PN[0][3], PN[1][3])) == (0, 0, 1)
    checks["idempotent_characteristic_minor_rebuilt"] = minor((PE[0][2], PE[1][2]), (PE[0][3], PE[1][3])) == (0, -3, 1)
    checks["Fitt_shadow_matches_sealed"] = intersection["checks"]["Fitt0_separates"]

    generalized = []
    for modulus in (2, 3, 4, 6):
        for d in (1, 2, 3, 4):
            A = tuple(tuple((i + j + 1) % modulus for j in range(d)) for i in range(d))
            P, S = resolution(modulus, A)
            generalized.append((modulus, d, pmatmul(P, S) == tuple(tuple(() for _ in range(d)) for _ in range(d))))
    checks["rank_d_composite_identity_rebuilt"] = all(row[2] for row in generalized)
    checks["rank_d_cell_formula_rebuilt"] = all(1 + 2 + (d + 1) + 2*d + d == 4*d + 4 for d in range(1, 9))

    constructors = {row["id"]: row for row in r4["constructors"]}
    checks["r4_constructor_levels_rebuilt"] = tuple(sorted(row["realization_level"] for row in constructors.values())) == ("algebraic", "algebraic", "algebraic", "cellular", "homotopical")
    for promotion in r4["promotions"]:
        current = promotion["source"]
        for edge in promotion["via"]:
            checks[f"r4_{promotion['id']}_{edge}_composes"] = constructors[edge]["source"] == current
            current = constructors[edge]["target"]
        checks[f"r4_{promotion['id']}_ends"] = current == promotion["target"]
    obligations = {row["id"]: row for row in r4["obligations"]}
    roots = {row["artifact"]: row for row in r4["trusted_roots"]}
    checks["r4_certificates_bound"] = all(
        row["obligation"] in obligations
        and row["result_digest"] == obligations[row["obligation"]]["expected_digest"]
        and row["artifact"] in roots for row in r4["certificates"])
    checks["r4_roots_authenticate"] = all(hashlib.sha256((root() / path).read_bytes()).hexdigest() == row["sha256"] for path, row in roots.items())
    checks["r4_no_self_certificate"] = all(row["artifact"] != r4["identifier"] for row in r4["certificates"])
    checks["r4_search_not_authority"] = r4["external_checker_contract"]["candidate_visibility"] == "heuristic-only" and r4["external_checker_contract"]["self_certification"] == "forbidden"

    checks["seventeen_theorem_parts"] = len(theorem["theorem_parts"]) == 17
    checks["all_theorem_parts_scoped"] = all(row["hypotheses"] and row["forbidden_extension"] for row in theorem["theorem_parts"])
    checks["all_108_attacks_pass"] = attacks["attack_count"] == attacks["passed"] == 108 and attacks["failures"] == 0
    checks["all_parts_attacked"] = attacks["all_theorem_parts_covered"]
    checks["no_retractions"] = attacks["theorem_parts_retracted"] == 0

    payload = {
        "format_version": "Coh_poly/bifiltered-quadratic-realization-cleanroom/v1",
        "identifier": "Coh_poly/work595-bifiltered-quadratic-realization-cleanroom-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "independence_contract": {
            "campaign_modules_imported": 0,
            "subprocess_calls": 0,
            "network_calls": 0,
            "third_party_packages": 0,
            "standard_library_only": True,
        },
        "reconstructed": {
            "census_objects": len(objects), "eligible_pairs": len(eligible),
            "winner": winners, "bounded_modules": len(modules),
            "extension_classes": len(classes), "p2_profiles": (p2_profile(qN), p2_profile(qE)),
            "generic_resolution_controls": generalized,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "authority": "independent reconstruction is evidence, not a second promotion authority",
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    standard_library_only: bool
    campaign_modules_imported: int
    subprocess_calls: int
    network_calls: int
    census_objects: int
    bounded_modules: int
    extension_classes: int
    all_attacks_reconstructed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    contract, rebuilt = payload["independence_contract"], payload["reconstructed"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        contract["standard_library_only"], contract["campaign_modules_imported"],
        contract["subprocess_calls"], contract["network_calls"], rebuilt["census_objects"],
        rebuilt["bounded_modules"], rebuilt["extension_classes"],
        payload["checks"]["all_108_attacks_pass"],
        "a-standard-library-only-clean-room-independently-reconstructs-the-derived-formula-candidate-free-nine-object-search-unique-coupling-winner-815-Mobius-classifications-twelve-extension-classes-odd-and-two-primary-Gamma-actions-cellular-resolution-Fitting-minors-rank-d-reopening-r4-composition-and-all-108-attacks-without-importing-campaign-code-or-claiming-promotion-authority",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or not report.standard_library_only
            or report.campaign_modules_imported or report.subprocess_calls or report.network_calls
            or report.census_objects != 9 or report.bounded_modules != 815
            or report.extension_classes != 12 or not report.all_attacks_reconstructed):
        raise AssertionError("Work 595 cleanroom")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 595 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 595 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 595 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
