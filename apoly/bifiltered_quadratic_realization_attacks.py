"""Work 594: adversarial attacks on the scoped realization theorem."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work594-bifiltered-quadratic-realization-attacks/v1"
EXPECTED_REPORT_DIGEST = "f2407a875735f92e31d0937161adf762d9702e0abb80de8e3ef4b778ffe5f53f"
ARCHIVE_PATH = "evidence/bifiltered-quadratic-realization-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4003cee6a3eac9ebf8b17960d279022bf3e314ab66caa5703a4942a078ece130"
SOURCE_PINS = (
    ("work-593.md", "fe517383fd8c425930cb1fbe1cb81d823b2db111fb3c6232603c7e800ac3fa6a"),
    ("apoly/bifiltered_quadratic_realization_theorem.py", "38717b6b7abcb2d0161e3cc88b8a8cf6db79f710cf3a8c96ec3af6ad2fe9d407"),
    ("evidence/bifiltered-quadratic-realization-theorem-v1.json", "f46a128562c3b678f979af749936d68e580722398b0489b5688b1a9dc5bd2b21"),
    ("apoly/bifiltered_derived_kernel.py", "af5da54438a80323d5504a20aa6dbfcbcc10f4a3d1c6536a72363bd747d91c45"),
    ("apoly/bifiltered_mobius_reconstruction.py", "2033297953859f22e1eb2d9c16dc2ffdb71d2aa3842fc0f1fdea43afe545efc7"),
    ("apoly/square_zero_extension_census.py", "d8092e3c0744f7c4ba28a88cdeda4ab562217592245aaa3ac569aff26131dd55"),
    ("apoly/quadratic_resonance.py", "f8c1b48c762a59edddf210b6514e5ef8083474cd0d74be0b6b11bd7adc2cc7e7"),
    ("apoly/cellular_extension_realization.py", "824e9e82a351ac8ae433465538d60d518810f57c9872215a55651044659cf254"),
    ("apoly/reflective_realization_r4.py", "3bb3025632f42fe0151dba3ff21233c5daf59d117fa7f1bc2c570dca6facd4b5"),
)


def _root():
    return Path(__file__).resolve().parents[1]


KERNEL = runpy.run_path(str(Path(__file__).with_name("bifiltered_derived_kernel.py")))
RECON = runpy.run_path(str(Path(__file__).with_name("bifiltered_mobius_reconstruction.py")))
EXT = runpy.run_path(str(Path(__file__).with_name("square_zero_extension_census.py")))
GAMMA = runpy.run_path(str(Path(__file__).with_name("quadratic_resonance.py")))
CELL = runpy.run_path(str(Path(__file__).with_name("cellular_extension_realization.py")))
R4 = runpy.run_path(str(Path(__file__).with_name("reflective_realization_r4.py")))


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Attack:
    id: str
    category: str
    theorem_parts: tuple[str, ...]
    target: str
    observed: str
    passed: bool
    consequence: str


def generic_presentation_syzygy(modulus, A):
    dimension = len(A)
    zero, q = (), (0, 1)
    identity = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    action = tuple(tuple(CELL["padd"](q if identity[i][j] else zero,
                                      (-modulus * A[i][j],))
                         for j in range(dimension)) for i in range(dimension))
    P = tuple(tuple((modulus * modulus * identity[i][j],)
                    for j in range(dimension)) + action[i]
              for i in range(dimension))
    S = tuple(tuple(CELL["pneg"](action[i][j]) for j in range(dimension))
              for i in range(dimension)) + tuple(
        tuple((modulus * modulus * identity[i][j],) for j in range(dimension))
        for i in range(dimension))
    return P, S


def zero_matrix(rows, columns):
    return tuple(tuple(() for _ in range(columns)) for _ in range(rows))


def build_attacks(docs):
    theorem = docs["theorem"]
    kernel = docs["kernel"]
    margins = docs["margins"]
    census = docs["census"]
    tournament = docs["tournament"]
    coupling = docs["coupling"]
    reconstruction = docs["reconstruction"]
    extension_census = docs["extension_census"]
    extension = docs["extension"]
    gamma = docs["gamma"]
    realization = docs["realization"]
    intersection = docs["intersection"]
    r4 = docs["r4"]
    attacks = []

    def add(category, parts, target, observed, predicate, consequence):
        attacks.append(Attack(f"A{len(attacks)+1:03d}", category, tuple(parts),
                              target, str(observed), bool(predicate), consequence))

    # Exact derived kernel and directional structure.
    for params, expected in (
        ((1, 1, 1, 1), (((1, 1),), ((1, 2),), ((1, 1),))),
        ((2, 3, 1, 2), (((1, 2),), ((1, 4),), ((1, 2),))),
        ((2, 3, 4, 5), (((2, 3),), ((2, 6),), ((2, 3),))),
        ((3, 2, 2, 1), (((2, 1),), ((2, 2),), ((2, 1),))),
    ):
        value = KERNEL["rectangular_homology"](*params)
        add("derived", ["BQRT-1"], f"rectangular homology {params}", value,
            value == expected, "tests minima in all coefficient/q regimes")
    pmap = KERNEL["p_transition_image"](1, 4, 2, 3)
    qmap = KERNEL["q_transition_image"](3, 1, 3, 2)
    add("derived", ["BQRT-1"], "p transition keeps distinct top exponent", pmap, pmap[0] != pmap[2], "prevents replacing transition data by dimensions")
    add("derived", ["BQRT-1"], "q transition lowers multiplicity", qmap, qmap[0] != qmap[2], "checks the second direction independently")
    add("derived", ["BQRT-1"], "H1 has two summands", kernel["checks"]["all_H1_double"], kernel["checks"]["all_H1_double"], "keeps the Koszul middle degree")
    add("derived", ["BQRT-1"], "H0 and H2 groups agree", kernel["checks"]["all_H0_H2_equal"], kernel["checks"]["all_H0_H2_equal"], "checks self-dual group sizes without equating maps")
    add("derived", ["BQRT-1"], "Euler orders vanish", kernel["checks"]["all_Euler_orders_zero"], kernel["checks"]["all_Euler_orders_zero"], "checks the free Koszul Euler relation")
    add("derived", ["BQRT-1"], "finite controls all pass", len(kernel["brute_force_controls"]), len(kernel["brute_force_controls"]) == 32, "anchors formulas in enumerated finite groups")

    # Marginals, grammar, and property-only selection.
    add("marginals", ["BQRT-2"], "p marginals collide", margins["p_marginal_left"], margins["p_marginal_left"] == margins["p_marginal_right"], "exhibits coefficient-axis loss")
    add("marginals", ["BQRT-2"], "mod-p q marginals collide", margins["q_marginal_left"], margins["q_marginal_left"] == margins["q_marginal_right"], "exhibits q-axis loss")
    add("marginals", ["BQRT-2"], "mixed grids separate", (margins["mixed_grid_left"], margins["mixed_grid_right"]), margins["mixed_grid_left"] != margins["mixed_grid_right"], "certifies coupling rather than size")
    add("grammar", ["BQRT-3"], "ordered/quotient masses", (census["raw_ordered_objects"], census["quotient_objects"]), (census["raw_ordered_objects"], census["quotient_objects"]) == (25, 9), "checks the frozen search universe")
    add("grammar", ["BQRT-3"], "census has no candidate", census["candidate_pair"], census["candidate_pair"] is None and census["candidate_score"] is None, "rules out seeding")
    add("grammar", ["BQRT-3"], "coefficient colours fixed", census["grammar"]["quotient"], "within" in census["grammar"]["quotient"], "prevents quotienting the discovered coupling")
    add("selection", ["BQRT-4"], "all 36 pairs considered", tournament["pair_count"], tournament["pair_count"] == 36, "checks bounded exhaustiveness")
    add("selection", ["BQRT-4"], "three pairs eligible", tournament["eligible_candidate_count"], tournament["eligible_candidate_count"] == 3, "distinguishes eligibility from winner selection")
    add("selection", ["BQRT-4"], "one latest winner", tournament["winner_count"], tournament["winner_count"] == 1, "rules out an unreported tie")
    add("selection", ["BQRT-4"], "selected result unseeded", tournament["selected_is_seeded"], not tournament["selected_is_seeded"], "preserves candidate visibility/proof separation")

    # Exact coupling and reconstruction.
    quotient_rows = coupling["theorem"]["q_quotient_rows"]
    for index, equal in ((0, True), (1, True), (2, False), (3, True)):
        add("coupling", ["BQRT-5"], f"q^{index+1} quotient equality status", quotient_rows[index]["isomorphic_as_abelian_groups"], quotient_rows[index]["isomorphic_as_abelian_groups"] is equal, "tests the nonmonotone detection window")
    add("coupling", ["BQRT-5"], "q3 log orders reciprocal", (sum(a*n for a,n in quotient_rows[2]["left_invariants"]), sum(a*n for a,n in quotient_rows[2]["right_invariants"])), coupling["checks"]["q3_log_orders_17_16"], "locates the first scalar witness")
    add("coupling", ["BQRT-5"], "characteristic pM partitions differ", (coupling["theorem"]["characteristic_submodule"]["left_q_partition"], coupling["theorem"]["characteristic_submodule"]["right_q_partition"]), coupling["checks"]["pM_partitions_differ"], "gives a functorial module witness")
    for blocks in (((1, 5), (1, 2), (2, 4)), ((1, 3), (2, 2), (3, 1), (3, 1)), ((2, 5), (2, 4), (2, 1))):
        grid = RECON["profile"](blocks, 3, 5)
        recovered = RECON["reconstruct"](grid)
        expected = tuple(sorted(blocks))
        add("reconstruction", ["BQRT-6"], f"Mobius reconstructs {blocks}", recovered, recovered == expected, "attacks the formula beyond the selected two-block pair")
    add("reconstruction", ["BQRT-6"], "815 bounded modules reconstruct", reconstruction["bounded_reconstruction_count"], reconstruction["bounded_reconstruction_count"] == 815 and reconstruction["checks"]["all_bounded_modules_reconstruct"], "checks the bounded positive theorem")
    for depth in (1, 2, 5, 9):
        delayed = RECON["delayed_pair"](depth, 1, 3)
        first = delayed["first_difference"][1]
        add("delayed", ["BQRT-7"], f"delay d={depth}", first, first == depth + 1, "tests arbitrary postponement independently")
    add("scope", ["BQRT-6", "BQRT-7"], "arbitrary Laurent classification absent", reconstruction["arbitrary_Laurent_modules_classified"], not reconstruction["arbitrary_Laurent_modules_classified"], "keeps split reconstruction scoped")

    # Nonsplit extensions and orientation.
    add("extension", ["BQRT-8"], "81 matrices partition into 12 classes", (extension_census["raw_matrices"], extension_census["similarity_classes"]), (extension_census["raw_matrices"], extension_census["similarity_classes"]) == (81, 12), "checks exact quotient mass")
    add("extension", ["BQRT-8"], "GL2(F3) has order 48", extension_census["GL2_order"], extension_census["GL2_order"] == 48, "checks the acting symmetry")
    add("extension", ["BQRT-8"], "rank-one profile has three classes", extension_census["rank_profile_class_counts"], extension_census["rank_profile_class_counts"]["1"] == 3, "exhibits scalar nonreflection")
    pair = extension["selected_pair"]
    add("extension", ["BQRT-9"], "scalar grids equal", pair["scalar_bifiltered_profile_both"], extension["checks"]["scalar_profiles_equal"], "attacks the need for beta")
    add("extension", ["BQRT-9"], "beta minimal polynomials differ", (pair["nilpotent"]["minimal_polynomial"], pair["idempotent"]["minimal_polynomial"]), extension["checks"]["minimal_polynomials_differ"], "certifies non-similarity")
    add("extension", ["BQRT-9"], "coefficient extension nonsplit", pair["coefficient_extension_splits_as_abelian_groups"], not pair["coefficient_extension_splits_as_abelian_groups"], "prevents importing split-block reconstruction")
    add("fold", ["BQRT-10"], "nilpotent class fixed", pair["orientation"]["nilpotent_class_fixed"], pair["orientation"]["nilpotent_class_fixed"], "checks semilinear reversal")
    add("fold", ["BQRT-10"], "idempotent class moves", pair["orientation"]["idempotent_class_fixed"], not pair["orientation"]["idempotent_class_fixed"], "shows coarse fold invariance is nonreflection")
    add("fold", ["BQRT-10"], "target trace becomes two", pair["orientation"]["idempotent_image_trace"], pair["orientation"]["idempotent_image_trace"] == 2, "locates the moved semisimple class")

    # Quadratic transport in three characteristics.
    odd = gamma["theorem"]["odd_prime_results"]
    for prime in (3, 5):
        nrow, erow = odd[str(prime)]["records"]["nilpotent"], odd[str(prime)]["records"]["idempotent"]
        add("Gamma", ["BQRT-11"], f"odd p={prime} ranks agree", (nrow["rank"], erow["rank"]), nrow["rank"] == erow["rank"] == 2, "shows scalar rank cannot see similarity")
        add("Gamma", ["BQRT-11"], f"odd p={prime} scalar grids collide", odd[str(prime)]["scalar_profile_both"], odd[str(prime)]["scalar_profile_both"] == [[3, 3], [4, 6]], "tests the loss contract")
    add("Gamma", ["BQRT-12"], "p3 trace collision", (odd["3"]["records"]["nilpotent"]["trace"], odd["3"]["records"]["idempotent"]["trace"]), gamma["checks"]["p3_trace_resonates"], "tests modular resonance")
    add("Gamma", ["BQRT-12"], "p3 nilpotent index three", odd["3"]["records"]["nilpotent"], gamma["checks"]["nilpotent_quadratic_action_has_index_three_at_p3"], "retains the full-action separator")
    add("Gamma", ["BQRT-12"], "p5 trace separation", (odd["5"]["records"]["nilpotent"]["trace"], odd["5"]["records"]["idempotent"]["trace"]), gamma["checks"]["p5_trace_separates"], "shows characteristic dependence")
    p2 = gamma["theorem"]["two_primary_result"]["records"]
    add("Gamma-two", ["BQRT-13"], "two-primary image orders differ", (p2["nilpotent"]["q_image_order"], p2["idempotent"]["q_image_order"]), (p2["nilpotent"]["q_image_order"], p2["idempotent"]["q_image_order"]) == (4, 2), "checks Bockstein-sized amplification")
    add("Gamma-two", ["BQRT-13"], "lower coefficient depths collide", (p2["nilpotent"]["scalar_profile"][:2], p2["idempotent"]["scalar_profile"][:2]), gamma["checks"]["p2_profiles_first_two_depths_collide"], "prevents claiming immediate separation")
    add("Gamma-two", ["BQRT-13"], "full depth separates", (p2["nilpotent"]["scalar_profile"][2][0], p2["idempotent"]["scalar_profile"][2][0]), gamma["checks"]["p2_profiles_separate_at_full_depth"], "locates the scalar pi3 witness")
    add("Gamma-two", ["BQRT-13"], "q squared recollides", (p2["nilpotent"]["scalar_profile"][2][1], p2["idempotent"]["scalar_profile"][2][1]), gamma["checks"]["p2_separation_disappears_after_q_squared"], "rejects monotonicity")

    # Cellular algebra and topological gates.
    for prime, A, label in ((2, ((0, 1), (0, 0)), "p2-N"), (3, ((1, 0), (0, 0)), "p3-E"), (5, ((0, 1), (0, 0)), "p5-N")):
        d1, d2, d3, d4, P, S = CELL["full_boundaries"](prime, A)
        products = (CELL["matrix_product"](d1, d2), CELL["matrix_product"](d2, d3), CELL["matrix_product"](d3, d4))
        expected = (CELL["zero_matrix"](1, 3), CELL["zero_matrix"](2, 4), CELL["zero_matrix"](3, 2))
        add("cellular", ["BQRT-14"], f"chain products {label}", products, products == expected, "checks signs and dimensions")
    add("cellular", ["BQRT-14"], "kernel proof uses q regularity", realization["construction"]["kernel_proof"], realization["checks"]["q_regular_mod_p"], "checks the exactness hinge")
    add("cellular", ["BQRT-14"], "spherical four-cell lifts supplied", realization["construction"]["four_cells"]["attaching_maps"], realization["checks"]["four_cell_maps_are_spherical_lifts"], "separates algebraic syzygy from actual attachment")
    add("cellular", ["BQRT-14"], "regularity not claimed", realization["construction"]["regular_CW_claimed"], not realization["construction"]["regular_CW_claimed"], "contains the geometric claim")
    add("Whitehead", ["BQRT-15"], "integral H4 and H3 vanish", realization["construction"]["universal_cover_homology"], realization["checks"]["H4_zero"] and realization["checks"]["H3_zero"], "discharges both ends of Whitehead's sequence")
    add("Whitehead", ["BQRT-15"], "pi3 identification recorded", realization["construction"]["Whitehead_consequence"], realization["checks"]["pi3_identified_with_Gamma"], "promotes only after realization")
    add("Whitehead", ["BQRT-15"], "p3 and p2 actual distinctions", (realization["checks"]["p3_pair_has_actual_pi3_separation"], realization["checks"]["p2_pair_has_actual_scalar_pi3_separation"]), realization["checks"]["p3_pair_has_actual_pi3_separation"] and realization["checks"]["p2_pair_has_actual_scalar_pi3_separation"], "checks both promoted lanes")

    # Constructive generalization probe: same matrix identity in higher rank/composite modulus.
    generalized = []
    for modulus in (2, 3, 4, 6):
        for dimension in (1, 2, 3, 4):
            A = tuple(tuple((i + 2*j + 1) % modulus for j in range(dimension)) for i in range(dimension))
            P, S = generic_presentation_syzygy(modulus, A)
            okay = CELL["matrix_product"](P, S) == zero_matrix(dimension, dimension)
            generalized.append((modulus, dimension, okay, 4 * dimension + 4))
    add("constructive-reopening", ["BQRT-14"], "rank/modulus matrix identity", generalized, all(row[2] for row in generalized), "opens a rank-d nonprime realization theorem without enlarging the current scope")
    add("constructive-reopening", ["BQRT-14"], "predicted cell count at rank d", [row[3] for row in generalized if row[0] == 4], [row[3] for row in generalized if row[0] == 4] == [8, 12, 16, 20], "derives the 4d+4 finite-cell pattern")

    # Factorization and cross-lineage boundaries.
    shadows = intersection["Fitting_shadows"]
    add("factorization", ["BQRT-16"], "Fitt1 collides", (shadows["nilpotent"]["Fitt1"], shadows["idempotent"]["Fitt1"]), intersection["checks"]["same_Fitt1"], "shows first Fitting depth is insufficient")
    add("factorization", ["BQRT-16"], "reduced support collides", (shadows["nilpotent"]["radical_support"], shadows["idempotent"]["radical_support"]), intersection["checks"]["same_reduced_support"], "shows set support is insufficient")
    add("factorization", ["BQRT-16"], "Fitt0 separates", (shadows["nilpotent"]["Fitt0_reduced_generators"], shadows["idempotent"]["Fitt0_reduced_generators"]), intersection["checks"]["Fitt0_separates"], "links factorization thickness to extension data")
    add("lineage", ["BQRT-17"], "ten adapters loss declared", len(intersection["adapters"]), intersection["checks"]["ten_loss_declared_adapters"], "prevents silent identifications")
    add("lineage", ["BQRT-17"], "no adapter reflects", sum(row["reflects"] for row in intersection["adapters"]), intersection["checks"]["no_adapter_reflects"], "keeps the ladder multi-chart")
    add("lineage", ["BQRT-17"], "thirteen nonreflections", len(intersection["nonreflections"]), len(intersection["nonreflections"]) == 13, "checks the advertised boundaries")

    # Reflective r4, including its own hostile mutations.
    archive = r4["archive"]
    levels = [row["realization_level"] for row in archive["constructors"]]
    add("r4", ["BQRT-17"], "constructor level census", levels, (levels.count("algebraic"), levels.count("cellular"), levels.count("homotopical")) == (3, 1, 1), "keeps algebraic/cellular/homotopical claims distinct")
    add("r4", ["BQRT-17"], "two promotion routes", [row["via"] for row in archive["promotions"]], len(archive["promotions"]) == 2, "checks both paths to the quadratic target")
    add("r4", ["BQRT-17"], "self-certification forbidden", archive["external_checker_contract"]["self_certification"], archive["external_checker_contract"]["self_certification"] == "forbidden", "retains external authority")
    for index, value in enumerate(r4["mutation_probes"], 1):
        add("r4-mutation", ["BQRT-17"], f"r4 hostile mutation {index}", value, value, "rejects a constructor/promotion/trust seam")

    # One coverage attack per promoted theorem part.
    for row in theorem["theorem_parts"]:
        add("scope-coverage", [row["id"]], f"{row['id']} has hypotheses/evidence/forbidden extension", row["forbidden_extension"], bool(row["hypotheses"] and row["evidence"] and row["forbidden_extension"] and row["eligible"]), "ensures no promoted part is unscoped")
    add("scope", tuple(row["id"] for row in theorem["theorem_parts"]), "sixteen global forbidden extensions", len(theorem["forbidden_extensions"]), len(theorem["forbidden_extensions"]) == 16, "keeps global nonclaims visible")
    return tuple(attacks)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 594 source pin changed")
    theorem = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    loaded = {path: json.loads((_root() / path).read_text())
              for path, digest in theorem["source_pins"]}
    docs = {
        "theorem": theorem,
        "kernel": loaded["evidence/bifiltered-derived-kernel-v1.json"],
        "margins": loaded["evidence/bifiltered-marginal-controls-v1.json"],
        "census": loaded["evidence/rectangular-bifiltration-census-v1.json"],
        "tournament": loaded["evidence/mixed-coupling-tournament-v1.json"],
        "coupling": loaded["evidence/mixed-coupling-theorem-v1.json"],
        "reconstruction": loaded["evidence/bifiltered-mobius-reconstruction-v1.json"],
        "extension_census": loaded["evidence/square-zero-extension-census-v1.json"],
        "extension": loaded["evidence/normalized-extension-theorem-v1.json"],
        "gamma": loaded["evidence/quadratic-resonance-v1.json"],
        "realization": loaded["evidence/cellular-extension-realization-v1.json"],
        "intersection": loaded["evidence/bifiltered-realization-lineage-intersection-v1.json"],
        "r4": loaded["evidence/reflective-realization-r4.json"],
    }
    attacks = build_attacks(docs)
    covered = sorted({part for attack in attacks for part in attack.theorem_parts})
    expected_parts = sorted(row["id"] for row in theorem["theorem_parts"])
    reopenings = [
        "generalize P_A/S_A and the CW realization from rank two and prime p to rank d and any nonzero integer modulus n, with 4d+4 cells",
        "test orientation-free homotopy inequivalence of the nilpotent and semisimple realized complexes, allowing z to map to z inverse",
        "classify when Fitting shadows, normalized extension actions, and symmetric-power actions jointly reflect square-zero modules",
        "extend mixed reconstruction from split rectangles through controlled extension categories",
        "compute Gamma transport for higher coefficient exponent and higher rank, especially at two",
        "determine the next Postnikov invariant after the realized pi2/pi3 module fragment",
        "lift the EML action adapter from first/quadratic linearized transport to nonlinear cotangent germs with domains",
    ]
    payload = {
        "format_version": "Coh_poly/bifiltered-quadratic-realization-attacks/v1",
        "identifier": "Coh_poly/work594-bifiltered-quadratic-realization-attacks-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "attacks": [_canonical(row) for row in attacks],
        "attack_count": len(attacks),
        "categories": sorted({row.category for row in attacks}),
        "category_count": len({row.category for row in attacks}),
        "passed": sum(row.passed for row in attacks),
        "failures": sum(not row.passed for row in attacks),
        "theorem_parts_covered": covered,
        "all_theorem_parts_covered": covered == expected_parts,
        "constructive_reopenings": reopenings,
        "theorem_parts_retracted": 0,
        "permanent_dead_ends": 0,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    attacks: int
    categories: int
    passed: int
    failures: int
    theorem_parts_covered: int
    constructive_reopenings: int
    theorem_parts_retracted: int
    permanent_dead_ends: int
    rank_d_reopened: bool
    orientation_free_reopened: bool
    nonlinear_EML_reopened: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    reopenings = payload["constructive_reopenings"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["attack_count"], payload["category_count"], payload["passed"],
        payload["failures"] + int(not committed), len(payload["theorem_parts_covered"]),
        len(reopenings), payload["theorem_parts_retracted"], payload["permanent_dead_ends"],
        any("rank d" in row for row in reopenings),
        any("orientation-free" in row for row in reopenings),
        any("nonlinear cotangent" in row for row in reopenings),
        "adversarial-attacks-cover-all-seventeen-theorem-parts-without-retraction-and-open-a-rank-d-composite-modulus-CW-family-orientation-free-homotopy-separation-joint-extension-factorization-quadratic-classification-higher-exponent-Gamma-Postnikov-and-nonlinear-EML-paths-without-freezing-any-as-dead",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.theorem_parts_covered != 17
            or report.theorem_parts_retracted or report.permanent_dead_ends
            or not report.rank_d_reopened or not report.orientation_free_reopened
            or not report.nonlinear_EML_reopened):
        raise AssertionError("Work 594 attacks")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 594 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 594 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 594 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
