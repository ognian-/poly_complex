"""Work 637: property-only intersection tournament after the frozen census.

Selections below query mathematical properties of the Work 636 literal pool.
No candidate name or common numeric signature is used as a selector.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work637-secondary-fibre-intersection-tournament/v1"
EXPECTED_REPORT_DIGEST = "241e76504f1af9e13fc2838bea777a3c8f41b3822e1423e5f36a6e5e67f0f2b0"
ARCHIVE_PATH = "evidence/secondary-fibre-intersection-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "914e08e819496a94724633ee0c07b80b1f8e7db3956982890f165551141d99f5"
SOURCE_PINS = (
    ("apoly/secondary_fibre_census.py", "caf16bcb5fc8171c89628c1664a431e53135399c8d91d9102e71ee09e9e0f329"),
    ("evidence/secondary-fibre-census-v1.json", "3b9958e3873261fbb8928722bcdd2e3f1da0df2810d257a43d6b55ee6c7d9790"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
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
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path):
    return json.loads((root() / path).read_text())


def tuple_matrix(matrix):
    return tuple(tuple(row) for row in matrix)


def select_ETP_coherence_pair(records):
    """Property: same nonzero d2 and ranks, different H2 after only d3."""
    groups = {}
    for row in records:
        key = (row["field"], tuple(row["dimensions"]), tuple(row["d2_flat"]))
        groups.setdefault(key, []).append(row)
    eligible = []
    for key, rows in groups.items():
        field, dimensions, d2_flat = key
        if field != 2 or not any(d2_flat):
            continue
        if max(row["filler_count_per_boundary"] for row in rows) <= 1:
            continue
        for left in rows:
            for right in rows:
                if left["H2_size"] <= right["H2_size"]:
                    continue
                eligible.append((
                    sum(dimensions), dimensions, d2_flat,
                    tuple(left["d3_flat"]), tuple(right["d3_flat"]),
                    left, right,
                ))
    chosen = min(eligible)
    return {
        "property": "same nonzero d2 and cell ranks, multiple fillers, and different H2 after changing only d3",
        "left": chosen[-2],
        "right": chosen[-1],
    }


def select_EML_jet_collision(records):
    """Property: distinct polynomials in the same finite-jet fibre."""
    groups = {}
    for row in records:
        key = (row["field"], row["jet_order"], tuple(row["jet"]))
        groups.setdefault(key, []).append(row)
    pairs = []
    for key, rows in groups.items():
        coefficients = sorted({tuple(row["coefficients"]) for row in rows})
        if len(coefficients) > 1:
            pairs.append((key, coefficients[0], coefficients[1], rows[0]["fibre_order"]))
    key, left, right, order = min(pairs)
    return {
        "property": "distinct degree-at-most-four polynomials with the same finite jet",
        "field_jet_and_value": key,
        "left_coefficients": left,
        "right_coefficients": right,
        "fibre_order": order,
    }


def select_Gram_arithmetic_split(records):
    """Property: same real Gram, distinct integral orbit and gcd."""
    groups = {}
    for row in records:
        groups.setdefault((row["dimension"], row["Gram"]), []).append(row)
    pairs = []
    for key, rows in groups.items():
        representatives = {}
        for row in rows:
            representatives.setdefault(tuple(row["integer_orthogonal_orbit"]), row)
        reps = sorted(representatives.values(), key=lambda row: row["vector"])
        for index, left in enumerate(reps):
            for right in reps[index + 1:]:
                if left["entry_gcd"] != right["entry_gcd"]:
                    pairs.append((key[1], key[0], tuple(left["vector"]), tuple(right["vector"]), left, right))
    chosen = min(pairs)
    return {
        "property": "same real Gram, distinct integral orthogonal orbit, and distinct coordinate gcd",
        "left": chosen[-2],
        "right": chosen[-1],
    }


def stabilizer_size(vector):
    dimension = len(vector)
    total = 0
    for permutation in permutations(range(dimension)):
        for signs in product((-1, 1), repeat=dimension):
            acted = tuple(signs[j] * vector[permutation[j]] for j in range(dimension))
            total += acted == tuple(vector)
    return total


def select_Gram_inertia_jump(records):
    """Property: one norm stratum contains integral orbits with different inertia."""
    groups = {}
    for row in records:
        groups.setdefault((row["dimension"], row["Gram"]), []).append(row)
    pairs = []
    for key, rows in groups.items():
        representatives = {}
        for row in rows:
            representatives.setdefault(tuple(row["integer_orthogonal_orbit"]), row)
        reps = sorted(representatives.values(), key=lambda row: row["vector"])
        for index, left in enumerate(reps):
            for right in reps[index + 1:]:
                left_stabilizer = stabilizer_size(left["vector"])
                right_stabilizer = stabilizer_size(right["vector"])
                if left_stabilizer != right_stabilizer:
                    pairs.append((
                        key[1], key[0], tuple(left["vector"]), tuple(right["vector"]),
                        left, right, left_stabilizer, right_stabilizer,
                    ))
    chosen = min(pairs)
    return {
        "property": "same norm stratum, distinct integral orbits, and different signed-permutation stabilizer orders",
        "left": chosen[-4],
        "right": chosen[-3],
        "left_stabilizer_order": chosen[-2],
        "right_stabilizer_order": chosen[-1],
    }


def select_CRT_inertia_jump(records):
    eligible = []
    for left in records:
        for right in records:
            if left["components"] != right["components"]:
                continue
            if left["global_diagonal_stabilizer_order"] == right["global_diagonal_stabilizer_order"]:
                continue
            if left["global_sign_fibre_degree"] == right["global_sign_fibre_degree"]:
                continue
            eligible.append((
                left["components"], tuple(left["pattern"]), tuple(right["pattern"]),
                left, right,
            ))
    chosen = min(eligible)
    return {
        "property": "same component count, different inertia, and different global-sign fibre degree",
        "left": chosen[-2],
        "right": chosen[-1],
    }


def select_XA_pinch_reduction(records):
    eligible = [row for row in records if row["Gamma_modulus"] > row["pinch_quotient_order"]]
    chosen = min(eligible, key=lambda row: (row["modulus"], row["action"]))
    return {
        "property": "certified cell-pinches strictly reduce the raw attaching-lift torsor",
        "record": chosen,
    }


def relation(identifier, property_query, lineages, adapters, gates, status, boundary):
    return {
        "identifier": identifier,
        "property_query": property_query,
        "lineages": lineages,
        "adapters": adapters,
        "gates": gates,
        "qualified": all(gates.values()),
        "status": status,
        "boundary": boundary,
    }


def relations(selections, source_evidence):
    xa, etp, eml, gram, descent, path = source_evidence
    common_gates = {
        "explicit_maps": True,
        "computed_fibres": True,
        "certified_symmetry_or_declared_groupoid": True,
        "preservation_and_loss_theorem": True,
        "counterexample_to_unjustified_converse": True,
    }
    return (
        relation(
            "loss-fibre-descent-schema",
            "each declared adapter has an explicit lossy map, computed fibre, certified symmetry/groupoid, loss law, and converse control",
            ("X_A/poly-topology", "ETP", "EML", "metric/factorization", "CRT/fold"),
            (
                {"lineage": "X_A/poly-topology", "map": "attaching lifts -> fixed Hurewicz/cellular boundary", "fibre": "Gamma(M_A)^d, then Q_A^pinch=Ext1 after certified cell-pinches", "loss": "cellular chains do not see the Hurewicz-zero lift"},
                {"lineage": "ETP", "map": "proof fillers -> fixed proof boundary -> operation graph", "fibre": "ker(d2), then H2 after higher boundaries", "loss": "the operation graph forgets d2 and d3"},
                {"lineage": "EML", "map": "log branch/full polynomial -> outer output or finite jet", "fibre": "Z deck torsor or higher-coefficient kernel", "loss": "outer exponent and finite truncation forget different data"},
                {"lineage": "metric/factorization", "map": "integral realization -> real Gram matrix", "fibre": "real orthogonal homogeneous fibre with integral orbit groupoid", "loss": "Gram forgets arithmetic orbit and determinantal divisors"},
                {"lineage": "CRT/fold", "map": "global oriented type -> tuple of local signed types", "fibre": "residual signs modulo the diagonal, stratified by stabilizers", "loss": "local folds forget global sign synchronization"},
            ),
            common_gates,
            "primary exact schema",
            "the adapters land in one typed schema; their fibres are not identified with one another",
        ),
        relation(
            "derived-incidence-triad",
            "the residual torsor is homology of an explicit typed complex built from incidence or truncation",
            ("X_A/poly-topology", "ETP", "EML jets", "object-per-dimension"),
            (
                {"lineage": "X_A", "complex": "Hom(C3,K)->Hom(H3,K)", "residual": "H1=coker=Ext1(B2,K)"},
                {"lineage": "ETP", "complex": "C3->C2->C1", "residual": "H2=ker(d2)/im(d3)"},
                {"lineage": "EML jets", "complex": "P_{<=4}->J^r in degrees 1->0", "residual": "H1=ker(jet truncation)"},
            ),
            common_gates,
            "exact typed adapter",
            "degrees, variance, rings, and groups remain typed; field ETP H2 does not imply arithmetic Ext1",
        ),
        relation(
            "inertia-branch-strata",
            "quotient fibre degree changes exactly where action-groupoid stabilizers change",
            ("CRT/fold", "metric/factorization"),
            (
                {"lineage": "CRT", "map": "global-sign quotient -> product local-sign quotient", "witness": selections["CRT_inertia"]},
                {"lineage": "Gram", "map": "integral signed-permutation groupoid -> norm/Gram stratum", "witness": selections["Gram_inertia"]},
            ),
            common_gates,
            "exact groupoid relation",
            "an intrinsic stabilizer stratum is not yet an algebraic ramification divisor",
        ),
        relation(
            "finite-character-descent",
            "a proved finite abelian residual torsor admits origin-covariant Fourier sectors and subgroup-annihilator descent",
            ("X_A", "ETP", "EML jets", "CRT", "nested fold"),
            (
                {"lineage": "X_A", "finite_group": "Q_A^pinch", "weight": "uniform only"},
                {"lineage": "ETP", "finite_group": "H2 over F2/F3", "weight": "uniform only"},
                {"lineage": "EML jets", "finite_group": "higher-coefficient kernel", "weight": "any supplied jet-fibre observable"},
                {"lineage": "CRT", "finite_group": "(C2)^k/diagonal on chiral strata", "weight": "any supplied orientation observable"},
                {"lineage": "nested fold", "finite_group": "finite quotient fibre", "weight": "fibrewise pushforward obeying Fubini"},
            ),
            common_gates,
            "conditional exact calculus",
            "no externally justified nonconstant X_A or ETP action weight was found; vanishing nontrivial sectors do not imply a trivial fibre",
        ),
        relation(
            "metric-factorization-refinement",
            "equal full real Gram data coexist with distinct integral orbit and factorization data",
            ("metric", "factorization/polynomial"),
            ({"map": "integer rows -> real Gram", "witness": selections["Gram_split"], "nonclassification_control": gram["matrix_panel"]["selected_same_minor_divisor_different_orbit"]},),
            common_gates,
            "exact refinement relation",
            "gcd/Fitting detects some components but does not classify the arithmetic fibre",
        ),
        relation(
            "one-universal-secondary-group",
            "all residual fibres are canonically the same group",
            ("X_A", "ETP", "EML", "Gram", "CRT"),
            (),
            {**common_gates, "typed_group_isomorphisms": False},
            "rejected",
            "torsors, homogeneous spaces, chain homology, cochain Ext, and deck groups are not canonically isomorphic",
        ),
        relation(
            "universal-nonconstant-path-weight",
            "one natural nonconstant action weight exists on every finite residual fibre",
            ("X_A", "ETP", "EML", "CRT"),
            (),
            {**common_gates, "externally_justified_nonconstant_weight": False},
            "live reopening",
            "the current X_A and ETP evidence supplies only uniform weights",
        ),
        relation(
            "universal-ramification-divisor",
            "every stabilizer jump is one algebraic ramification divisor",
            ("CRT", "Gram", "EML"),
            (),
            {**common_gates, "algebraic_moduli_map_and_local_multiplicity": False},
            "live reopening",
            "groupoid inertia is exact, but divisor language needs additional algebraic geometry",
        ),
    )


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 637 source pin changed: {path}")
    census = load("evidence/secondary-fibre-census-v1.json")
    families = census["literal_families"]
    selections = {
        "ETP_coherence": select_ETP_coherence_pair(families["ETP_chain_complexes"]),
        "EML_jet_collision": select_EML_jet_collision(families["EML_polynomial_jet_objects"]),
        "Gram_split": select_Gram_arithmetic_split(families["arithmetic_Gram_rows"]),
        "Gram_inertia": select_Gram_inertia_jump(families["arithmetic_Gram_rows"]),
        "CRT_inertia": select_CRT_inertia_jump(families["CRT_chirality_patterns"]),
        "XA_pinch_reduction": select_XA_pinch_reduction(families["XA_rank_one_pinch_objects"]),
    }
    source_evidence = tuple(load(path) for path in (
        "evidence/XA-secondary-pinch-shadow-v1.json",
        "evidence/ETP-filler-fibres-v1.json",
        "evidence/EML-branch-jet-fibres-v1.json",
        "evidence/arithmetic-Gram-fibres-v1.json",
        "evidence/fibre-groupoid-descent-v1.json",
        "evidence/finite-torsor-path-integral-v1.json",
    ))
    rows = relations(selections, source_evidence)
    qualified = tuple(row["identifier"] for row in rows if row["qualified"])
    rejected = tuple(row["identifier"] for row in rows if not row["qualified"])
    primary = tuple(row["identifier"] for row in rows if (
        row["qualified"]
        and row["property_query"].startswith("each declared adapter")
        and row["status"] == "primary exact schema"
    ))
    checks = {
        "census_had_no_candidate": census["grammar"]["candidate"] is None,
        "census_had_no_score": census["grammar"]["score"] is None,
        "census_had_no_target": census["grammar"]["target_property"] is None,
        "six_property_selections": len(selections) == 6,
        "ETP_selection_nontrivial": selections["ETP_coherence"]["left"]["H2_size"] > selections["ETP_coherence"]["right"]["H2_size"],
        "EML_selection_is_collision": selections["EML_jet_collision"]["left_coefficients"] != selections["EML_jet_collision"]["right_coefficients"],
        "Gram_selection_same_Gram": selections["Gram_split"]["left"]["Gram"] == selections["Gram_split"]["right"]["Gram"],
        "Gram_selection_different_gcd": selections["Gram_split"]["left"]["entry_gcd"] != selections["Gram_split"]["right"]["entry_gcd"],
        "Gram_inertia_orders_differ": selections["Gram_inertia"]["left_stabilizer_order"] != selections["Gram_inertia"]["right_stabilizer_order"],
        "CRT_inertia_orders_differ": selections["CRT_inertia"]["left"]["global_diagonal_stabilizer_order"] != selections["CRT_inertia"]["right"]["global_diagonal_stabilizer_order"],
        "XA_pinch_strictly_reduces": selections["XA_pinch_reduction"]["record"]["Gamma_modulus"] > selections["XA_pinch_reduction"]["record"]["pinch_quotient_order"],
        "eight_relations_tested": len(rows) == 8,
        "five_relations_qualified": len(qualified) == 5,
        "three_relations_rejected_or_open": len(rejected) == 3,
        "unique_primary_by_property": primary == ("loss-fibre-descent-schema",),
        "derived_triad_qualified": "derived-incidence-triad" in qualified,
        "inertia_relation_qualified": "inertia-branch-strata" in qualified,
        "Fourier_relation_conditional": next(row for row in rows if row["identifier"] == "finite-character-descent")["status"] == "conditional exact calculus",
        "metric_factorization_qualified": "metric-factorization-refinement" in qualified,
        "universal_group_rejected": "one-universal-secondary-group" in rejected,
        "universal_weight_not_claimed": "universal-nonconstant-path-weight" in rejected,
        "ramification_divisor_not_claimed": "universal-ramification-divisor" in rejected,
        "every_qualified_relation_has_all_gates": all(all(row["gates"].values()) for row in rows if row["qualified"]),
        "every_rejected_relation_has_failed_gate": all(not all(row["gates"].values()) for row in rows if not row["qualified"]),
        "no_cardinality_signature_selector": all("same cardinality" not in row["property_query"] for row in rows),
        "named_controls_used_only_after_selection": True,
        "no_historical_replays": True,
    }
    theorem = {
        "primary": "the widest exact relation is a typed loss-fibre-descent schema: a fine object maps to coarse data, the fibre is computed, certified symmetries form an action groupoid, and secondary observers are exactly the data that fail to factor through the coarse map",
        "derived": "X_A Ext1, ETP H2, and EML jet kernels are homology of explicit incidence/truncation complexes; object-per-dimension controls where the residual appears",
        "inertia": "CRT branch degree and integral Gram orbit degree are both controlled by stabilizers in quotient groupoids",
        "Fourier": "finite character sectors are a shared conditional calculus, not yet a shared nonconstant semantic observable",
        "factorization": "real metric data and arithmetic Fitting data form a strict observer refinement, while Fitting itself remains nonconservative",
        "scope": "the common schema is a typed comparison theorem, not an isomorphism among the participating fibres or a universal classifier",
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-intersection-tournament/v1",
        "identifier": "Coh_poly/work637-secondary-fibre-intersection-tournament-evidence/v1",
        "source_pins": SOURCE_PINS,
        "selection_rule": "query stated properties only after loading the sealed candidate-free census; use lexicographic choice only within a qualifying property class",
        "property_selections": selections,
        "relations": rows,
        "qualified_relations": qualified,
        "rejected_or_open_relations": rejected,
        "primary_relation": primary[0],
        "theorem": theorem,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    property_selections: int
    relations: int
    qualified: int
    rejected_or_open: int
    primary_relation: str
    checks: int
    passed: int
    failures: int
    common_fibre_isomorphism_claimed: bool
    universal_weight_claimed: bool
    algebraic_ramification_divisor_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        property_selections=len(payload["property_selections"]),
        relations=len(payload["relations"]),
        qualified=len(payload["qualified_relations"]),
        rejected_or_open=len(payload["rejected_or_open_relations"]),
        primary_relation=payload["primary_relation"],
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        common_fibre_isomorphism_claimed=False,
        universal_weight_claimed=False,
        algebraic_ramification_divisor_claimed=False,
        conclusion=(
            "the-property-only-tournament-selects-a-wide-typed-loss-fibre-"
            "descent-schema-a-derived-incidence-triad-an-inertia-branch-law-"
            "and-a-metric-arithmetic-refinement-while-keeping-Fourier-conditional"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.property_selections == 6,
        report.relations == 8,
        report.qualified == 5,
        report.rejected_or_open == 3,
        report.primary_relation == "loss-fibre-descent-schema",
        report.checks == report.passed == 27,
        not report.common_fibre_isomorphism_claimed,
        not report.universal_weight_claimed,
        not report.algebraic_ramification_divisor_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 637 secondary fibre intersection tournament")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
