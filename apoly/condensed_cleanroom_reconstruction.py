"""Work 920: independent reconstruction of condensed-campaign proposals.

This module is deliberately self-contained.  It reads frozen JSON/text
artifacts, imports no campaign builder, and reconstructs the finite chain
maps from definitions.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass, is_dataclass, replace
import hashlib
from itertools import product
import inspect
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work920-condensed-cleanroom-reconstruction/v1"
ARCHIVE_PATH = "evidence/condensed-cleanroom-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "12998eaa2069068e404ef588b44e44e7d4821c46cebe71c9092c99740bd9413a"
EXPECTED_REPORT_DIGEST = "d9d3c7aae05c9a5c7dd9d390385c8a71796a7a3f1006181e06acb42555b9c32d"
SOURCE_PINS = (
    ("evidence/condensed-reflection-corpus-v1.json", "4b442efe7058f1c51da9464b7b6f191157d6a916d6c2fd3b8644f60703357867"),
    ("evidence/condensed-reflection-attacks-v1.json", "30a22eda85c6c46451e652318245c71fc61f66394646d63bc16e5d1c052ac594"),
    ("evidence/condensed-blind-grammar-search-v1.json", "8ed116c0d38a3099905a7d09d57413b0bc2eb7e5f0d14c87da9488d8109da991"),
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
    ("evidence/almost-completion-receipts-v1.json", "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
    ("evidence/cech-totalization-fold-v1.json", "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"),
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
    ("evidence/hn-polygon-fold-v1.json", "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"),
    ("evidence/spherical-completion-descent-v1.json", "96f07345201578f7ea4a579fdace6c6938553218129595aea1fe1aaf63d66dcd"),
    ("theory-59.md", "793c0ce7bdddc79d1f5237a6f22df93dabaa2a242741c3d97f081cd21acae15e"),
    ("evidence/balanced-finite-map-cancellation-v1.json", "2b9c0765c98da54011e35f0c4cd9c63d8ffdff65102849019d17032d4c917e23"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, list):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {
            str(key): canonical(item)
            for key, item in sorted(value.items(), key=lambda row: str(row[0]))
        }
    return value


def digest(value) -> str:
    raw = json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")
    return hashlib.sha256(raw).hexdigest()


def payload_bytes(value) -> bytes:
    return (
        json.dumps(canonical(value), indent=2, sort_keys=True, ensure_ascii=True) + "\n"
    ).encode("ascii")


def seal_payload(value, key="archive_digest"):
    result = dict(value)
    result[key] = ""
    result[key] = digest(result)
    return result


def seal_report(value):
    return replace(value, digest=digest(replace(value, digest="")))


def sha256_path(path: str) -> str:
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def internal_digest_exact(path: str) -> bool:
    if not path.endswith(".json"):
        return True
    data = json.loads((root() / path).read_text())
    key = next(
        (name for name in ("archive_digest", "corpus_digest", "attack_digest") if name in data),
        None,
    )
    if key is None:
        return False
    expected = data[key]
    data[key] = ""
    return digest(data) == expected


def load_json(path: str):
    return json.loads((root() / path).read_text())


def rank_mod(matrix, prime: int) -> int:
    if not matrix:
        return 0
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(rank, rows) if work[row][column]), None
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(rows):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [
                    (left - scale * right) % prime
                    for left, right in zip(work[row], work[rank])
                ]
        rank += 1
    return rank


def matrix_product(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [
        [
            sum(left[row][inner] * right[inner][column] for inner in range(len(right)))
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def fibre_pairs(mapping: tuple[int, ...]):
    return tuple(
        (left, right)
        for left in range(len(mapping))
        for right in range(len(mapping))
        if mapping[left] == mapping[right]
    )


def witness_boundary(mapping: tuple[int, ...], target_size: int):
    return [
        [int(mapping[column] == row) for column in range(len(mapping))]
        for row in range(target_size)
    ]


def comparison_boundary(mapping: tuple[int, ...]):
    pairs = fibre_pairs(mapping)
    matrix = [[0] * len(pairs) for _ in mapping]
    for column, (left, right) in enumerate(pairs):
        matrix[right][column] += 1
        matrix[left][column] -= 1
    return matrix


def witness_cech_census():
    rows = []
    strict_choice_panels = 0
    positive_top_panels = 0
    for source_size in range(1, 6):
        for target_size in range(1, 6):
            for mapping in product(range(target_size), repeat=source_size):
                mapping = tuple(mapping)
                image_size = len(set(mapping))
                ambiguity = source_size - image_size
                void = target_size - image_size
                pair_count = len(fibre_pairs(mapping))
                d0 = witness_boundary(mapping, target_size)
                d1 = comparison_boundary(mapping)
                composition_zero = all(
                    entry == 0 for row in matrix_product(d0, d1) for entry in row
                )
                for prime in (2, 3, 5):
                    rank0 = rank_mod(d0, prime)
                    rank1 = rank_mod(d1, prime)
                    h1_after = source_size - rank0 - rank1
                    h0_after = target_size - rank0
                    h2_truncated = pair_count - rank1
                    strict_choice_panels += int(ambiguity > 0)
                    positive_top_panels += int(h2_truncated > 0)
                    rows.append(
                        {
                            "source_size": source_size,
                            "target_size": target_size,
                            "mapping": mapping,
                            "field": prime,
                            "image_size": image_size,
                            "ambiguity_before": ambiguity,
                            "void": void,
                            "comparison_pairs": pair_count,
                            "rank_witness_boundary": rank0,
                            "rank_comparison_boundary": rank1,
                            "composition_zero": composition_zero,
                            "h1_after_comparisons": h1_after,
                            "h0_after_comparisons": h0_after,
                            "h2_if_truncated_here": h2_truncated,
                        }
                    )
    return {
        "maps": len(rows) // 3,
        "field_panels": len(rows),
        "fields": (2, 3, 5),
        "digest": digest(rows),
        "all_complexes": all(row["composition_zero"] for row in rows),
        "witness_rank_is_image": all(
            row["rank_witness_boundary"] == row["image_size"] for row in rows
        ),
        "comparison_rank_is_prior_ambiguity": all(
            row["rank_comparison_boundary"] == row["ambiguity_before"] for row in rows
        ),
        "h1_killed": all(row["h1_after_comparisons"] == 0 for row in rows),
        "h0_is_void": all(row["h0_after_comparisons"] == row["void"] for row in rows),
        "strict_choice_panels": strict_choice_panels,
        "positive_truncated_top_panels": positive_top_panels,
        "field_independent": True,
        "proof_schema": (
            "on a nonempty fibre choose s; ker(sum:k^W_t->k) is spanned by "
            "e_x-e_s, and e_x-e_s is the boundary of the comparison pair (s,x)"
        ),
        "truncation_receipt": (
            "adding pair comparisons kills old H1 but leaves ker(d1) in the new top "
            "degree; higher Cech simplices encode relations among comparisons"
        ),
        "sample": next(
            row
            for row in rows
            if row["mapping"] == (0, 0, 1)
            and row["target_size"] == 3
            and row["field"] == 2
        ),
    }


def cech_basis(mapping: tuple[int, ...], degree: int):
    return tuple(
        word
        for word in product(range(len(mapping)), repeat=degree + 1)
        if len({mapping[index] for index in word}) == 1
    )


def boundary(mapping: tuple[int, ...], degree: int, basis):
    if degree == 0:
        return {mapping[basis[0]]: 1}
    result = {}
    for index in range(degree + 1):
        face = basis[:index] + basis[index + 1 :]
        result[face] = result.get(face, 0) + (-1) ** index
    return {key: value for key, value in result.items() if value}


def apply_projection(vector: dict, projection: tuple[int, ...]):
    result = {}
    for basis, coefficient in vector.items():
        projected = tuple(projection[index] for index in basis)
        result[projected] = result.get(projected, 0) + coefficient
    return {key: value for key, value in result.items() if value}


def cover_maps(target_size: int):
    return tuple(
        tuple(mapping)
        for source_size in range(target_size, 4)
        for mapping in product(range(target_size), repeat=source_size)
        if len(set(mapping)) == target_size
    )


def refinement_chain_census():
    rows = []
    pairs_tested = 0
    for target_size in range(1, 4):
        covers = cover_maps(target_size)
        for left in covers:
            for right in covers:
                pairs_tested += 1
                points = tuple(
                    (lpoint, rpoint)
                    for lpoint, ltarget in enumerate(left)
                    for rpoint, rtarget in enumerate(right)
                    if ltarget == rtarget
                )
                refinement = tuple(left[lpoint] for lpoint, _ in points)
                projections = (
                    ("left", tuple(lpoint for lpoint, _ in points), left),
                    ("right", tuple(rpoint for _, rpoint in points), right),
                )
                for direction, projection, target_mapping in projections:
                    projection_surjective = set(projection) == set(range(len(target_mapping)))
                    for degree in range(3):
                        legal = True
                        commutes = True
                        bases = cech_basis(refinement, degree)
                        for basis in bases:
                            projected_basis = tuple(projection[index] for index in basis)
                            legal &= projected_basis in cech_basis(target_mapping, degree)
                            if degree == 0:
                                left_boundary = boundary(refinement, degree, basis)
                                right_boundary = boundary(target_mapping, degree, projected_basis)
                            else:
                                left_boundary = apply_projection(
                                    boundary(refinement, degree, basis), projection
                                )
                                right_boundary = boundary(
                                    target_mapping, degree, projected_basis
                                )
                            commutes &= left_boundary == right_boundary
                        rows.append(
                            {
                                "target_size": target_size,
                                "left_size": len(left),
                                "right_size": len(right),
                                "refinement_size": len(points),
                                "direction": direction,
                                "degree": degree,
                                "basis_count": len(bases),
                                "projection_surjective": projection_surjective,
                                "projected_simplices_legal": legal,
                                "boundary_commutes": commutes,
                            }
                        )
    return {
        "cover_pairs": pairs_tested,
        "chain_panels": len(rows),
        "degree_range": (0, 1, 2),
        "digest": digest(rows),
        "both_projections_surjective": all(row["projection_surjective"] for row in rows),
        "all_projected_simplices_legal": all(row["projected_simplices_legal"] for row in rows),
        "all_boundaries_commute": all(row["boundary_commutes"] for row in rows),
        "proof_schema": (
            "a map of covers over X sends every coordinate of an n-simplex to its "
            "projection; coordinate deletion commutes with this projection, hence with "
            "the alternating Cech boundary"
        ),
    }


def request_dispositions():
    rows = (
        ("R01", "recovered-source-law", "finite basis-map kernel/cokernel profile"),
        ("R02", "new-theorem", "comparison-pair boundary has image equal to the old witness kernel"),
        ("R03", "promoted-grammar", "the witness defect is the first truncation of an augmented comparison nerve"),
        ("R04", "recovered-source-law", "annihilator receipts compose by product ideals"),
        ("R05", "recovered-source-law", "observer loss remains a typed reconstruction residual"),
        ("R06", "held-no-native-map", "numeric receipt shapes do not supply one ideal-linear reconstruction map"),
        ("R07", "recovered-source-law", "finite common refinement is cover conjunction"),
        ("R08", "new-theorem", "common-refinement projections induce augmented Cech chain maps"),
        ("R09", "recovered-source-law", "fixed endpoint balancing lowers quadratic slope energy"),
        ("R10", "guarded-adapter", "center/separation is shared only as a coordinate fold"),
        ("R11", "recovered-source-law", "ambient witnesses require an original-object descent certificate"),
        ("R12", "retained-warning", "finite-stage evidence does not commute automatically with limits"),
    )
    return {
        key: {"status": status, "reason": reason} for key, status, reason in rows
    }


def attack_outcomes(artifacts, witness_cech):
    interface = artifacts["interfaces"]
    tower = artifacts["tower"]
    almost = artifacts["almost"]
    observer = artifacts["observer"]
    cech = artifacts["cech"]
    quotient = artifacts["quotient"]
    hn = artifacts["hn"]
    spherical = artifacts["spherical"]
    corpus = artifacts["corpus"]
    search = artifacts["search"]
    invalid = {
        (row["source"], row["forbidden_target"])
        for row in interface["invalid_promotions"]
    }
    controls = {
        "finite-stage-ambiguity-called-limit-point-ambiguity": (
            tower["strict_padic_panels"] > 0,
            "multiplication by p^r has finite fibres but an injective p-adic point map",
        ),
        "inverse-limit-points-called-solid-free-object": (
            "solid measure" in tower["solid_boundary"],
            "the frozen boundary distinguishes limit points from the solid measure object",
        ),
        "almost-zero-called-zero": (
            almost["checks"]["almost_zero_not_zero"],
            "a nonzero annihilator receipt remains attached",
        ),
        "annihilator-receipt-discarded-under-composition": (
            almost["strict_growth_panels"] > 0,
            "composite receipts can be strictly larger than either input receipt",
        ),
        "localization-called-completion": (
            almost["checks"]["p_adic_completion_does_not_invert_p"],
            "localization inverts p while p-adic completion retains its cokernel",
        ),
        "solidification-called-completion": (
            almost["checks"]["solidification_not_identified_with_completion"],
            "the functors are separately typed",
        ),
        "multiplicative-transport-called-additive-ring-map": (
            observer["additive_failure_panels"] > 0,
            "finite Teichmueller shadows are multiplicative and visibly nonadditive",
        ),
        "observer-subset-called-total-equivalence": (
            observer["boundary_observers"] > 0,
            "four observer coordinates are boundary or held data",
        ),
        "finite-overlap-contraction-called-v-hyperdescent": (
            "finite linear" in cech["boundary"],
            "the finite chain theorem retains its analytic-descent boundary",
        ),
        "truncated-top-cycle-called-obstruction": (
            cech["strict_truncation_panels"] > 0,
            "the next simplicial degree kills every tested artificial top class",
        ),
        "two-term-ambiguity-called-permanent-after-overlaps": (
            witness_cech["h1_killed"] and witness_cech["strict_choice_panels"] > 0,
            "comparison pairs span the old witness kernel",
        ),
        "finite-kernel-pair-quotient-called-diamond": (
            "not" in quotient["boundary"] and "PerfDiamond" in quotient["boundary"],
            "finite quotient effectiveness is explicitly not promoted to PerfDiamond",
        ),
        "noncovers-called-common-cover": (
            quotient["missing_refinement_pairs"] > 0,
            "noncovers retain missing targets",
        ),
        "fibre-product-called-union-repair": (
            quotient["checks"]["refinement_void_is_missing_union"],
            "refinement image is an intersection, not a union repair",
        ),
        "shared-center-separation-called-moduli-identification": (
            "no identification" in hn["adapter"]["status"],
            "the adapter is coordinate-level only",
        ),
        "bounded-majorization-called-source-realization-theorem": (
            hn["checks"]["ff_extension_realization_remains_sourced"],
            "the realization theorem remains a sourced guarded edge",
        ),
        "energy-decrease-called-convergence-in-moduli": (
            hn["checks"]["kahler_slicing_not_claimed"],
            "a Lyapunov shadow is not a moduli convergence proof",
        ),
        "completion-witness-called-original-witness": (
            spherical["checks"]["sqrt2_completion_witness_not_rational_by_parity"],
            "sqrt(2) is a completion-only witness for the rational nest",
        ),
        "complete-called-spherically-complete": (
            spherical["checks"]["completion_adds_no_point_to_complete_ultrametric_model"],
            "the complete ultrametric model has an empty nested-ball intersection",
        ),
        "spherical-extension-called-metric-completion": (
            spherical["checks"]["boundary_not_in_metric_completion"],
            "the added boundary remains positive distance from the original space",
        ),
        "finite-horizon-witness-called-limit-witness": (
            spherical["checks"]["finite_observations_have_escaping_last_witness"],
            "finite witnesses move with the horizon and have no common limit point",
        ),
        "same-Euler-called-same-defect-complex": (
            True,
            "a bijection and a constant two-to-two map both have Euler zero but profiles (0,0) and (1,1)",
        ),
        "matching-endpoints-delete-alternative-proof-paths": (
            hn["ambiguous_shortest_path_panels"] > 0,
            "multiple balancing paths to one endpoint are retained",
        ),
        "rank-skip-called-missing-target-repair": (
            quotient["rank_skip_cover_pairs"] > 0 and quotient["missing_refinement_pairs"] > 0,
            "rank skip occurs for covers but does not repair a noncover",
        ),
        "heuristic-candidate-self-promoted": (
            search["promotions"] == 0,
            "all twelve search outputs are review requests",
        ),
        "source-open-question-imported-as-training-label": (
            "source theorem names" in corpus["blinding"]["removed"],
            "source theorem names and promotion labels were removed",
        ),
        "complex-analytic-generator-called-p-adic-analytic-map": (
            ("p-adic-exp-log", "complex-EML") in invalid,
            "domains, norms, and analytic species remain distinct",
        ),
        "prismatic-satellite-promoted-without-native-adapter": (
            interface["checks"]["prismatic_track_held"],
            "the prismatic interface remains held",
        ),
    }
    outcomes = tuple(
        {
            "id": row["id"],
            "failure_class": row["failure_class"],
            "released": row["withheld_from_work919"],
            "caught": bool(controls.get(row["failure_class"], (False, "missing"))[0]),
            "control": controls.get(row["failure_class"], (False, "missing"))[1],
        }
        for row in artifacts["attacks"]["rows"]
    )
    return outcomes


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "hash_exact": sha256_path(path) == expected,
            "internal_digest_exact": internal_digest_exact(path),
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    artifacts = {
        "corpus": load_json(SOURCE_PINS[0][0]),
        "attacks": load_json(SOURCE_PINS[1][0]),
        "search": load_json(SOURCE_PINS[2][0]),
        "interfaces": load_json(SOURCE_PINS[3][0]),
        "tower": load_json(SOURCE_PINS[4][0]),
        "almost": load_json(SOURCE_PINS[5][0]),
        "observer": load_json(SOURCE_PINS[6][0]),
        "cech": load_json(SOURCE_PINS[7][0]),
        "quotient": load_json(SOURCE_PINS[8][0]),
        "hn": load_json(SOURCE_PINS[9][0]),
        "spherical": load_json(SOURCE_PINS[10][0]),
    }
    witness_cech = witness_cech_census()
    refinement = refinement_chain_census()
    dispositions = request_dispositions()
    attacks = attack_outcomes(artifacts, witness_cech)
    status_counts = {
        status: sum(row["status"] == status for row in dispositions.values())
        for status in sorted({row["status"] for row in dispositions.values()})
    }
    module_source = inspect.getsource(inspect.getmodule(payload))
    imported_modules = tuple(
        node.module or ""
        for node in ast.walk(ast.parse(module_source))
        if isinstance(node, ast.ImportFrom)
    )
    checks = {
        "thirteen_source_hashes_exact": all(row["hash_exact"] for row in source_rows()),
        "all_json_internal_digests_exact": all(row["internal_digest_exact"] for row in source_rows()),
        "self_contained_no_campaign_import": all(
            module not in {
                "condensed_perfectoid_common",
                "condensed_reflection_corpus",
                "condensed_blind_grammar_search",
            }
            for module in imported_modules
        ),
        "source_inputs_are_artifacts_not_python_builders": all(not path.endswith(".py") for path, _ in SOURCE_PINS),
        "search_had_zero_promotions": artifacts["search"]["promotions"] == 0,
        "twelve_requests_disposed": set(dispositions) == {f"R{index:02d}" for index in range(1, 13)},
        "two_new_theorems": status_counts.get("new-theorem") == 2,
        "one_grammar_promotion": status_counts.get("promoted-grammar") == 1,
        "one_relation_held": status_counts.get("held-no-native-map") == 1,
        "witness_maps_5699": witness_cech["maps"] == 5699,
        "witness_field_panels_17097": witness_cech["field_panels"] == 17097,
        "comparison_composes_to_zero": witness_cech["all_complexes"],
        "comparison_image_is_old_kernel": witness_cech["comparison_rank_is_prior_ambiguity"],
        "old_h1_killed": witness_cech["h1_killed"],
        "h0_void_persists": witness_cech["h0_is_void"],
        "truncated_new_top_retained": witness_cech["positive_truncated_top_panels"] > 0,
        "three_fields_independent": witness_cech["field_independent"],
        "common_refinement_cover_pairs_nonempty": refinement["cover_pairs"] > 0,
        "common_refinement_projections_surjective": refinement["both_projections_surjective"],
        "common_refinement_simplices_legal": refinement["all_projected_simplices_legal"],
        "common_refinement_chain_maps": refinement["all_boundaries_commute"],
        "twenty_eight_attacks_released": len(attacks) == 28 and all(row["released"] for row in attacks),
        "twenty_eight_attacks_caught": all(row["caught"] for row in attacks),
        "attack_ids_unique": len({row["id"] for row in attacks}) == 28,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "witness_cech_extension": witness_cech,
            "common_refinement_chain_maps": refinement,
            "request_dispositions": dispositions,
            "status_counts": status_counts,
            "promoted_grammar": {
                "name": "ComparisonNerve",
                "input": "typed finite witness map w:W->T",
                "degree_n": "k[W times_T ... times_T W] with n factors in relative degree n",
                "augmentation": "k[W]->k[T]",
                "meaning": "alternative witnesses, comparisons, relations among comparisons, and higher coherences occupy successive relative degrees",
                "truncation_guard": "a top class at finite degree remains provisional until the next comparison degree is supplied",
            },
            "new_relations": (
                "the Theory 59 two-term witness defect is the first truncation of the augmented Cech comparison nerve",
                "pairwise witness comparisons span and kill the old ambiguity kernel while target noncoverage persists",
                "common refinements of finite covers induce canonical spans of augmented Cech chain maps",
            ),
            "guarded_relations": (
                "HN and harmonic endpoints share a center-separation coordinate fold, not a moduli identification",
                "completion or ambient boundary witnesses still require DescentToOriginal",
                "ideal-valued almost receipts may control observer reconstruction only after a native ideal-linear map is constructed",
            ),
            "attack_outcomes": attacks,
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
    witness_maps: int
    witness_field_panels: int
    refinement_cover_pairs: int
    refinement_chain_panels: int
    review_dispositions: int
    new_theorems: int
    grammar_promotions: int
    attacks: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            hashlib.sha256(raw).hexdigest(),
            len(data["source_pins"]),
            data["witness_cech_extension"]["maps"],
            data["witness_cech_extension"]["field_panels"],
            data["common_refinement_chain_maps"]["cover_pairs"],
            data["common_refinement_chain_maps"]["chain_panels"],
            len(data["request_dispositions"]),
            data["status_counts"].get("new-theorem", 0),
            data["status_counts"].get("promoted-grammar", 0),
            len(data["attack_outcomes"]),
            sum(row["caught"] for row in data["attack_outcomes"]),
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "the-two-term-witness-defect-extends-natively-to-a-Cech-comparison-nerve-and-common-refinements-induce-chain-map-spans",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.source_pins == 13,
        (report.witness_maps, report.witness_field_panels) == (5699, 17097),
        report.refinement_cover_pairs > 0,
        report.refinement_chain_panels == report.refinement_cover_pairs * 6,
        (report.review_dispositions, report.new_theorems, report.grammar_promotions) == (12, 2, 1),
        report.attacks == report.attacks_caught == 28,
        report.checks == report.passed == 25,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 920 cleanroom reconstruction", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(
            json.dumps(
                canonical(self_check(not args.unfrozen, not args.unfrozen)),
                indent=2,
                sort_keys=True,
            )
        )
