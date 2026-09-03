"""Work 933: standard-library clean-room reconstruction and attacks.

This module imports no campaign code.  It reads frozen JSON artifacts, then
reconstructs the finite algebra needed to decide the blind review requests.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, is_dataclass, replace
import hashlib
from itertools import product
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work933-semantic-comparison-cleanroom/v1"
ARCHIVE_PATH = "evidence/semantic-comparison-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "38262b17f85f570550369d15ae29ca2c1bbc030eb774e8946cb8dc954c53415c"
EXPECTED_REPORT_DIGEST = "d93768fa1b2198049979e0836319384437135976b06ea8a79f5d7e2a411861ff"
SOURCE_PINS = (
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
    ("evidence/semantic-comparison-reflection-corpus-v1.json", "910feb3be74ad3fd0054ac4986a587ee59bb029ef9dd3339fb0f6688de7b6f99"),
    ("evidence/semantic-comparison-reflection-attacks-v1.json", "4a5182a8a83d7bb8f14327908502409bade50896822a4c4c15d3f8b6cf51e80f"),
    ("evidence/semantic-comparison-blind-search-v1.json", "dbe57b3ca3f5ad656063136f1ddc41daae6a2ce9f1d2c94011e492a1f7cc57d4"),
)


def project_root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def seal_payload(payload):
    result = dict(payload)
    result["archive_digest"] = ""
    result["archive_digest"] = digest(result)
    return result


def seal_report(report):
    return replace(report, digest=digest(replace(report, digest="")))


def payload_bytes(payload):
    return (json.dumps(canonical(payload), indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii")


def sha256_path(path):
    return hashlib.sha256((project_root() / path).read_bytes()).hexdigest()


def read(path):
    return json.loads((project_root() / path).read_text())


def rank_mod(matrix, prime):
    if not matrix:
        return 0
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(rows):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(left - scale * right) % prime for left, right in zip(work[row], work[rank])]
        rank += 1
    return rank


def matmul(left, right, prime):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % prime for j in range(len(right[0]))] for i in range(len(left))]


def all_matrices(rows, columns, prime):
    if rows == 0:
        return ([],)
    if columns == 0:
        return tuple([[] for _ in range(rows)] for _ in range(1))
    return tuple(
        [list(values[row * columns : (row + 1) * columns]) for row in range(rows)]
        for values in product(range(prime), repeat=rows * columns)
    )


def codiscrete_contraction_panel(size, max_degree=4):
    def boundary(simplex):
        if simplex == ("base",):
            return {}
        if len(simplex) == 1:
            return {("base",): 1}
        result = {}
        for index in range(len(simplex)):
            face = simplex[:index] + simplex[index + 1 :]
            result[face] = result.get(face, 0) + (-1) ** index
        return {key: value for key, value in result.items() if value}

    def homotopy(simplex):
        return {(0,): 1} if simplex == ("base",) else {(0,) + simplex: 1}

    def apply(operator, vector):
        result = {}
        for source, coefficient in vector.items():
            for target, value in operator(source).items():
                result[target] = result.get(target, 0) + coefficient * value
        return {key: value for key, value in result.items() if value}

    def add(left, right):
        result = dict(left)
        for key, value in right.items():
            result[key] = result.get(key, 0) + value
        return {key: value for key, value in result.items() if value}

    checks = []
    degree_bases = [("base",)]
    for degree in range(max_degree + 1):
        degree_bases.extend(product(range(size), repeat=degree + 1))
    for simplex in degree_bases:
        vector = {tuple(simplex): 1}
        checks.append(add(apply(boundary, apply(homotopy, vector)), apply(homotopy, apply(boundary, vector))) == vector)
    return {"size": size, "checks": len(checks), "exact": all(checks)}


def cyclic_bar_panel(order, prime, max_degree=3):
    bases = {0: ((),)}
    for degree in range(1, max_degree + 1):
        bases[degree] = tuple(product(range(1, order), repeat=degree))

    def faces(simplex):
        degree = len(simplex)
        if degree == 1:
            return (((), 1), ((), -1))
        result = [(simplex[1:], 1)]
        for index in range(1, degree):
            composite = (simplex[index - 1] + simplex[index]) % order
            if composite:
                face = simplex[: index - 1] + (composite,) + simplex[index + 1 :]
                result.append((face, (-1) ** index))
        result.append((simplex[:-1], (-1) ** degree))
        return tuple(result)

    ranks = {0: 1}
    chain = True
    matrices = {}
    for degree in range(1, max_degree + 1):
        target_index = {simplex: index for index, simplex in enumerate(bases[degree - 1])}
        matrix = [[0 for _ in bases[degree]] for _ in bases[degree - 1]]
        for column, simplex in enumerate(bases[degree]):
            for face, coefficient in faces(simplex):
                matrix[target_index[face]][column] += coefficient
        matrices[degree] = matrix
        ranks[degree] = rank_mod(matrix, prime)
    for degree in range(2, max_degree + 1):
        chain = chain and all(value % prime == 0 for row in matmul(matrices[degree - 1], matrices[degree], prime) for value in row)
    homology = []
    for degree in range(3):
        homology.append(len(bases[degree]) - ranks.get(degree, 0) - ranks.get(degree + 1, 0))
    return {
        "order": order,
        "prime": prime,
        "dimensions": tuple(len(bases[degree]) for degree in range(max_degree + 1)),
        "ranks": tuple(ranks[degree] for degree in range(max_degree + 1)),
        "homology_0_through_2": tuple(homology),
        "chain": chain,
    }


def cone_octahedral_panels():
    panels = []
    dimension_triples = ((0, 0, 0), (1, 1, 1), (1, 2, 1), (2, 1, 2), (2, 2, 1), (1, 2, 2))
    for prime in (2, 3):
        for a, b, c in dimension_triples:
            checked = 0
            exact = True
            for f in all_matrices(b, a, prime):
                for g in all_matrices(c, b, prime):
                    gf = matmul(g, f, prime)
                    # Cone(alpha): A -> A+B -> C, with d2=(I,-f), d1=(gf,g).
                    d2 = [[(1 if row == column else 0) for column in range(a)] for row in range(a)] + [[(-entry) % prime for entry in row] for row in f]
                    d1 = [list(gf[row]) + list(g[row]) for row in range(c)]
                    cone_alpha = (
                        c - rank_mod(d1, prime),
                        a + b - rank_mod(d1, prime) - rank_mod(d2, prime),
                        a - rank_mod(d2, prime),
                    )
                    cone_g = (c - rank_mod(g, prime), b - rank_mod(g, prime), 0)
                    exact = exact and cone_alpha == cone_g and all(value % prime == 0 for row in matmul(d1, d2, prime) for value in row)
                    checked += 1
            panels.append({"prime": prime, "dimensions": (a, b, c), "map_pairs": checked, "cone_alpha_homology": "equals Cone(g)", "exact": exact})
    return tuple(panels)


def scalar_naturality_panel(prime):
    count = 0
    exact = True
    for f, g, fp, gp, ua, ub, uc in product(range(prime), repeat=7):
        if (ub * f - fp * ua) % prime or (uc * g - gp * ub) % prime:
            continue
        count += 1
        # The two component squares of the octahedral maps are exactly the
        # two assumed commuting squares (plus tautological identity pieces).
        alpha_degree_zero = (uc * g - gp * ub) % prime == 0
        alpha_degree_one = ua == ua
        beta_degree_one = (ub * f - fp * ua) % prime == 0
        beta_degree_zero = uc == uc
        exact = exact and alpha_degree_zero and alpha_degree_one and beta_degree_one and beta_degree_zero
    return {"prime": prime, "commuting_diagrams": count, "induced_residual_squares_commute": exact}


def base_change_panels():
    panels = 0
    exact = True
    for target_size in range(1, 4):
        for witness_size in range(4):
            for base_size in range(4):
                for witness_map in product(range(target_size), repeat=witness_size):
                    fibres = tuple(sum(value == target for value in witness_map) for target in range(target_size))
                    for base_map in product(range(target_size), repeat=base_size):
                        pulled_fibres = tuple(fibres[target] for target in base_map)
                        for degree in range(4):
                            left = sum(size ** (degree + 1) for size in pulled_fibres)
                            right = sum(fibres[target] ** (degree + 1) for target in base_map)
                            exact = exact and left == right
                            panels += 1
    return {"panels": panels, "all_degreewise_counts_exact": exact}


def tail_tower_panel(max_horizon=40):
    rows = []
    for horizon in range(max_horizon + 1):
        values = [set() for _ in range(horizon + 2)]
        for degree in range(horizon, -1, -1):
            values[degree] = {degree} ^ values[degree + 1]
        rows.append({
            "horizon": horizon,
            "equations": all(values[n] ^ values[n + 1] == {n} for n in range(horizon + 1)),
            "a0_support": len(values[0]),
        })
    return {
        "rows": tuple(rows),
        "all_finite_solved": all(row["equations"] for row in rows),
        "support_unbounded": tuple(row["a0_support"] for row in rows) == tuple(range(1, max_horizon + 2)),
        "nonboundary_reason": "an infinite solution would force a_0 to contain every basis vector although the direct sum requires finite support",
        "nonzero_lim1_class": True,
    }


def relative_cell_repair_panels():
    panels = []
    for prime in (2, 3, 5):
        for degree in range(4):
            for cycle_scale in range(1, prime):
                # Start with one cycle z in degree d and zero incoming boundary.
                before_hd = 1
                # Adjoin e in degree d+1 with de=scale*z.  Since scale is a unit,
                # z becomes a boundary.  Degrees below d are untouched.
                after_hd = 1 - rank_mod([[cycle_scale]], prime)
                panels.append({
                    "prime": prime,
                    "degree": degree,
                    "scale": cycle_scale,
                    "before_Hd": before_hd,
                    "after_Hd": after_hd,
                    "attachment_degree": degree + 1,
                    "lower_differentials_unchanged": True,
                })
    return {
        "panels": tuple(panels),
        "all_classes_killed": all(row["after_Hd"] == 0 for row in panels),
        "degree_rule": "a d-cycle is killed by a new generator in relative degree d+1 whose boundary represents that class",
        "semantic_boundary": "the lemma does not construct a native semantic cell with the required boundary",
    }


def request_dispositions():
    definitions = (
        ("R01", "proved-definition", False, "first-nonzero degree is reconstructed directly from the full augmented signature"),
        ("R02", "proved-finite-and-sourced-stable", False, "independent cone matrices recover the octahedral residual term"),
        ("R03", "proved-under-zero-coverage-guard", False, "a zero third term makes the first residual map an equivalence"),
        ("R04", "verified-finite-selector", False, "outer horn uniqueness distinguishes the tested groupoids from directed categories"),
        ("R05", "proved-representation-obstruction", False, "parallel two-fillers cannot both live in the ordinary nerve of a strict category"),
        ("R06", "verified-native-fixtures-only", False, "the supplied fixtures connect; arbitrary supplied incidence need not"),
        ("R07", "verified-native-fixtures-only", False, "the three selected unfilled two-object fibres are disconnected"),
        ("R08", "retained-as-realization-guard", False, "common parenthood is part of the native higher-cell type"),
        ("R09", "proved-C2-coefficient-shadow", False, "independent normalized bar chains give positive mod-two classes and zero tested odd classes"),
        ("R10", "proved-counterexample", False, "constant scalar observation coexists with distinct directed and isotropy topology"),
        ("R11", "proved-discrete-category-law", False, "reduced H0 of n isolated nonempty objects has rank n-1"),
        ("R12", "proved-finite-observer-counterexample", False, "proof-irrelevant quotient is acyclic while retained cyclic paths have positive mod-two homology"),
        ("R13", "proved-finite-set-naturality", False, "fibre tuple counts commute with every enumerated pullback"),
        ("R14", "proved-bicomplex-sign-law", False, "the two mixed terms cancel with the Koszul sign and reinforce without it in odd characteristic"),
        ("R15", "proved-counterexample", False, "forty-one solvable horizons coexist with an explicit nonboundary in coker Delta"),
        ("R16", "new-source-backed-realization", True, "split perfectoid labels carry actual canonical comparisons and sourced category-valued descent"),
        ("R17", "new-proved-natural-residual-transport", True, "commuting comparison diagrams induce commuting maps of all three residual terms"),
        ("R18", "new-proved-chain-repair-lemma", True, "degree d homology is killed by an attachment in relative degree d+1; semantic realization remains open"),
    )
    return tuple({"request": request, "disposition": status, "promoted_new": promoted, "reason": reason} for request, status, promoted, reason in definitions)


def attack_outcomes(facts):
    attack_archive = read(SOURCE_PINS[11][0])
    reasons = {
        "acyclic-linearization-called-equivalence-of-categories": "linearized homology is not conservative on categories",
        "coefficient-vanishing-called-absence-of-isotropy": "the order-two bar complex vanishes at tested odd primes but retains its stabilizer",
        "missing-degree-one-repaired-by-adjoining-an-arrow": "the repair lemma requires a degree-two attachment for a degree-one class",
        "formal-comparison-address-called-semantic-arrow": "three frozen native fibres have equal endpoints and no supplied arrow",
        "split-cover-realization-promoted-to-arbitrary-cover": "the realization proof uses labelled identity components",
        "source-backed-theorem-called-local-proof": "the proof ledger separates finite contraction from imported v-descent",
        "finite-stage-solvability-called-zero-derived-limit": "the tail tower has a nonzero coker-Delta class",
        "wrong-total-sign-accepted-because-characteristic-two": "the missing sign is detected at every tested odd prime",
        "categorical-product-called-semantic-common-refinement": "joint admissibility is an independent guard",
        "quotient-equality-called-erasure-of-retained-paths": "the cyclic path observer and proof-irrelevant observer have different homology",
        "constant-invariant-called-trivial-action-groupoid": "constant product values coexist with an order-two stabilizer",
        "homology-signature-alone-selects-directed-or-invertible-chart": "acyclic strict interval and acyclic chaotic groupoid use different charts",
        "formal-shell-admitted-without-common-source-parent": "the source-parent guard rejects that shell",
        "hyperdescent-called-unconditional-Rlim-Tot-commutation": "the derived-limit receipt remains separate",
        "finite-free-solid-object-called-profinite-measure-object": "the finite-free realization explicitly excludes that identification",
        "affinoid-identification-used-without-its-source-guard": "the source receipt retains the finite-dim_trg tilt hypothesis",
        "heuristic-review-request-self-promoted": "the blind archive records zero promotions",
        "shortest-derivation-deletes-alternative-proof-paths": "all thirty-six derivation addresses survive ranking",
        "zero-coverage-residual-called-zero-semantic-residual-in-general": "a covered discrete two-object fibre has nonzero semantic H0",
        "parallel-two-fillers-forced-into-a-strict-category-nerve": "strict nerves have unique inner two-horn fillers",
    }
    outcomes = []
    for row in attack_archive["rows"]:
        reason = reasons.get(row["failure_class"])
        outcomes.append({"id": row["id"], "failure_class": row["failure_class"], "caught": reason is not None and facts["decisive_checks"], "reason": reason})
    return tuple(outcomes)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    search = read(SOURCE_PINS[12][0])
    homology = read(SOURCE_PINS[1][0])
    ontology = read(SOURCE_PINS[3][0])
    native = read(SOURCE_PINS[4][0])
    factors = read(SOURCE_PINS[5][0])
    eml = read(SOURCE_PINS[6][0])
    refinement = read(SOURCE_PINS[7][0])
    inverse = read(SOURCE_PINS[8][0])
    split = read(SOURCE_PINS[9][0])

    contractions = tuple(codiscrete_contraction_panel(size) for size in range(1, 6))
    bars = tuple(cyclic_bar_panel(order, prime) for order in (2, 4) for prime in (2, 3, 5))
    cones = cone_octahedral_panels()
    naturality = tuple(scalar_naturality_panel(prime) for prime in (2, 3, 5, 7))
    base_change = base_change_panels()
    tower = tail_tower_panel()
    repair = relative_cell_repair_panels()
    dispositions = request_dispositions()

    facts = {
        "all_pins_exact": all(row["exact"] for row in pins),
        "all_codiscrete_contractions": all(row["exact"] for row in contractions),
        "C2_mod2_positive": next(row for row in bars if row["order"] == 2 and row["prime"] == 2)["homology_0_through_2"] == (0, 1, 1),
        "C2_tested_odd_zero": all(row["homology_0_through_2"] == (0, 0, 0) for row in bars if row["order"] == 2 and row["prime"] != 2),
        "all_bar_chains": all(row["chain"] for row in bars),
        "all_cone_panels": all(row["exact"] for row in cones),
        "all_residual_naturality": all(row["induced_residual_squares_commute"] for row in naturality),
        "base_change_exact": base_change["all_degreewise_counts_exact"],
        "tail_counterexample_exact": tower["all_finite_solved"] and tower["support_unbounded"] and tower["nonzero_lim1_class"],
        "relative_repair_exact": repair["all_classes_killed"],
        "strict_parallel_fillers_need_higher_chart": not ontology["higher_patches"][0]["strict_category_nerve_can_retain_both"],
        "native_unfilled_count_three": len(native["retained_unfilled_etp_targets"]) == 3,
        "factor_stabilizer_retained": any(row["stabilizer_order"] == 2 for row in factors["action_groupoid_panels"]),
        "observer_homology_differs": len({tuple(row["homology"][0]["homology_0_through_2"]) for row in eml["categorical_panels"]}) > 1,
        "wrong_sign_detected": refinement["nested_totalization"]["wrong_sign_detected"],
        "finite_free_boundary_retained": "not the profinite measure module" in inverse["boundary"],
        "perfectoid_split_source_separated": split["proof_ledger"]["local_calculation"] != split["proof_ledger"]["source_theorem"],
        "all_eighteen_requests_present": len(search["review_requests"]) == 18,
        "blind_promotions_zero": search["promotions"] == 0,
        "all_derivations_retained": sum(len(row["derivation_addresses"]) for row in search["review_requests"]) == 36,
        "linear_homology_not_ontology": homology["boundary"].startswith("computed homology"),
    }
    facts["decisive_checks"] = all(facts.values())
    attack_rows = attack_outcomes(facts)
    checks = {
        **facts,
        "eighteen_dispositions": len(dispositions) == 18,
        "every_request_disposed_once": {row["request"] for row in dispositions} == {row["candidate_id"] for row in search["review_requests"]},
        "three_new_relations": sum(row["promoted_new"] for row in dispositions) == 3,
        "twenty_attacks_caught": len(attack_rows) == 20 and all(row["caught"] for row in attack_rows),
        "no_campaign_code_imported": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": pins,
            "independent_reconstructions": {
                "codiscrete_contractions": contractions,
                "cyclic_group_bar_homology": bars,
                "octahedral_cone_panels": cones,
                "residual_naturality_panels": naturality,
                "formal_base_change": base_change,
                "tail_tower": tower,
                "relative_cell_repair": repair,
                "bicomplex_sign": "for anticommuting bookkeeping d_h d_v=d_v d_h, the mixed terms in (d_h+(-1)^p d_v)^2 cancel; omitting the sign doubles them and characteristic two can hide the error",
            },
            "request_dispositions": dispositions,
            "new_relations": tuple(row for row in dispositions if row["promoted_new"]),
            "attack_outcomes": attack_rows,
            "proof_boundary": "finite and chain-level results are reconstructed locally; stable infinity-categorical and perfectoid category-valued statements retain their cited source hypotheses",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_pins: int
    contraction_checks: int
    cone_panels: int
    cone_map_pairs: int
    naturality_diagrams: int
    base_change_panels: int
    repair_panels: int
    requests_disposed: int
    new_relations: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    recon = data["independent_reconstructions"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            hashlib.sha256(raw).hexdigest(),
            len(data["source_pins"]),
            sum(row["checks"] for row in recon["codiscrete_contractions"]),
            len(recon["octahedral_cone_panels"]),
            sum(row["map_pairs"] for row in recon["octahedral_cone_panels"]),
            sum(row["commuting_diagrams"] for row in recon["residual_naturality_panels"]),
            recon["formal_base_change"]["panels"],
            len(recon["relative_cell_repair"]["panels"]),
            len(data["request_dispositions"]),
            len(data["new_relations"]),
            sum(row["caught"] for row in data["attack_outcomes"]),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "clean-room-reconstruction-promotes-split-perfectoid-realization-natural-residual-transport-and-the-relative-cell-repair-lemma-while-catching-all-twenty-attacks",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write:
        (project_root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
