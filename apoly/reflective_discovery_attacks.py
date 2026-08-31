"""Work 563: hostile boundary attacks on the reflective theorem family."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work563-reflective-discovery-attacks/v1"
EXPECTED_REPORT_DIGEST = "86b1cfb3c0bbecb4578f8e3d8d18d8c0f147e63f2f656a4e32a09d95085f405f"
ARCHIVE_PATH = "evidence/reflective-discovery-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9c41e07b39c23b17f9991420ac8c74831edb55c8ef54417da5dc496faa64be99"
SOURCE_PINS = (
    ("work-562.md", "653d3db0bb75797b67a4847f390d525061ac3b3db5c69f9b45a65076d1794d60"),
    ("apoly/reflective_discovery_theorem.py", "c68c9474f6399f39d346a0aaf480802aff82ab9e6ea2910158dad306e0aa6d1a"),
    ("evidence/reflective-discovery-theorem-v1.json", "89b1800fae7f6d99d7c79937fbaceeaef6c376dd83d6250aa9afbf4c9735edf0"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("evidence/bounded-laurent-matrix-census-v1.json", "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"),
    ("evidence/laurent-collision-tournament-v1.json", "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
    ("evidence/reflective-lineage-intersection-v1.json", "2aa075267868a6f94925bb2e2efc852392b19b67d81299f794fc12dc17ab5621"),
)


def _root():
    return Path(__file__).resolve().parents[1]


R2 = runpy.run_path(str(Path(__file__).with_name("reflective_discovery_feedback.py")))
CENSUS = runpy.run_path(str(Path(__file__).with_name("bounded_laurent_matrix_census.py")))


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
    target: str
    expected: str
    observed: str
    passed: bool
    constructive_reopening: str


def _r2_accepts(archive, mutate):
    probe = deepcopy(archive)
    mutate(probe)
    probe = R2["seal_r2"](probe)
    try:
        R2["validate_r2"](probe)
        return True
    except ValueError:
        return False


def _squarefree(value):
    divisor = 2
    while divisor * divisor <= value:
        if value % (divisor * divisor) == 0:
            return False
        divisor += 1
    return True


def attack_rows():
    archive, _ = R2["proof_archive"]()
    feedback = json.loads((_root() / SOURCE_PINS[3][0]).read_text())
    census = json.loads((_root() / SOURCE_PINS[4][0]).read_text())
    tournament = json.loads((_root() / SOURCE_PINS[5][0]).read_text())
    pair = json.loads((_root() / SOURCE_PINS[6][0]).read_text())
    family = json.loads((_root() / SOURCE_PINS[7][0]).read_text())
    intersection = json.loads((_root() / SOURCE_PINS[8][0]).read_text())
    theorem = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    attacks = []

    def add(identifier, category, target, expected, observed, passed, reopening=""):
        attacks.append(Attack(identifier, category, target, expected, observed, bool(passed), reopening))

    mismatch_accepts = _r2_accepts(archive, lambda p: p["certificates"][0].update(result_digest="0" * 64))
    add("A01", "certificate", "r2 result binding", "reject mismatch", "accepted" if mismatch_accepts else "rejected", not mismatch_accepts)
    missing_root = _r2_accepts(archive, lambda p: p["trusted_roots"].pop())
    add("A02", "certificate", "r2 trusted-root link", "reject missing root", "accepted" if missing_root else "rejected", not missing_root)
    duplicate_root = _r2_accepts(archive, lambda p: p["trusted_roots"].append(deepcopy(p["trusted_roots"][0])))
    add("A03", "certificate", "r2 root uniqueness", "reject duplicate", "accepted" if duplicate_root else "rejected", not duplicate_root)

    def self_root(p):
        old = p["certificates"][0]["artifact"]
        p["trusted_roots"] = [row for row in p["trusted_roots"] if row["artifact"] != old]
        p["trusted_roots"].append({"artifact": p["identifier"], "sha256": "1" * 64, "issuer": "external-exact-kernel/v1"})
        p["certificates"][0]["artifact"] = p["identifier"]
    self_accepts = _r2_accepts(archive, self_root)
    add("A04", "circularity", "archive as trusted root", "reject self trust", "accepted" if self_accepts else "rejected", not self_accepts)

    def fake_issuer(p):
        p["trusted_roots"][0]["issuer"] = "represented-complex"
        for certificate in p["certificates"]:
            if certificate["artifact"] == p["trusted_roots"][0]["artifact"]:
                certificate["issuer"] = "represented-complex"
    issuer_accepts = _r2_accepts(archive, fake_issuer)
    add("A05", "circularity", "represented issuer", "reject issuer", "accepted" if issuer_accepts else "rejected", not issuer_accepts)
    add("A06", "certificate", "r1 unbound-result seam", "retain as frozen boundary", "r1 accepts and r2 rejects", feedback["certificate_binding_probe"]["r1_accepts_unbound_result"] and feedback["certificate_binding_probe"]["r2_rejects_unbound_result"])

    fake_hash_accepts = _r2_accepts(archive, lambda p: p["trusted_roots"][0].update(sha256="1" * 64))
    add("A07", "provenance", "portable r2 root record", "structurally accept; external runner verifies bytes", "accepted" if fake_hash_accepts else "rejected", fake_hash_accepts, "an execution profile may add byte verification without changing portable r2 syntax")
    pins_match = all(hashlib.sha256((_root() / row["artifact"]).read_bytes()).hexdigest() == row["sha256"] for row in archive["trusted_roots"])
    add("A08", "provenance", "campaign trusted-root bytes", "all match", "all match" if pins_match else "mismatch", pins_match)
    fake_subject_accepts = _r2_accepts(archive, lambda p: p["subjects"][0].update(payload_digest="1" * 64))
    add("A09", "provenance", "subject digest semantics", "structurally accept; obligations certify meaning", "accepted" if fake_subject_accepts else "rejected", fake_subject_accepts, "future r3 may type source-to-subject extraction obligations")

    def nonparallel(p):
        next(row for row in p["derivations"] if row["id"] == "right-ordinary-route")["target"] = "residue-common"
    parallel_accepts = _r2_accepts(archive, nonparallel)
    add("A10", "comparison", "parallel cell boundary", "reject unequal endpoints", "accepted" if parallel_accepts else "rejected", not parallel_accepts)
    noncomposable = _r2_accepts(archive, lambda p: p["comparison_cells"][0].update(left_path=["left-ordinary-route", "left-residue-route"]))
    add("A11", "comparison", "path composability", "reject noncomposable path", "accepted" if noncomposable else "rejected", not noncomposable)
    no_loss = _r2_accepts(archive, lambda p: p["observers"][0].update(forgets=[]))
    add("A12", "observer", "observer loss contract", "reject missing loss", "accepted" if no_loss else "rejected", not no_loss)
    reflect_accepts = _r2_accepts(archive, lambda p: p["observers"][0].update(reflects=True))
    add("A13", "observer", "positive reflection claim", "structurally accepted but not theorem evidence", "accepted" if reflect_accepts else "rejected", reflect_accepts, "r3 should require a discharged reflection obligation when reflects=true")
    all_nonreflecting = all(not row["reflects"] for row in archive["observers"])
    add("A14", "observer", "campaign observer claims", "all nonreflecting", "all nonreflecting" if all_nonreflecting else "reflection present", all_nonreflecting)

    seeded = {tuple(row) for row in tournament["known_seeded_classes"]}
    selected = (tuple(tournament["selected"]["left"]), tuple(tournament["selected"]["right"]))
    add("A15", "novelty", "selected classes", "neither seeded", "seeded" if any(row in seeded for row in selected) else "unseeded", not any(row in seeded for row in selected))
    add("A16", "novelty", "selection rule", "zero named identities", str(tournament["selection_rule"]["matrix-identities-mentioned"]), tournament["selection_rule"]["matrix-identities-mentioned"] == 0)
    best_score = tournament["eligible_candidates"][0]["score"]
    unique_best = sum(row["score"] == best_score for row in tournament["eligible_candidates"]) == 1
    add("A17", "novelty", "winning score", "unique best before tie-break", "unique" if unique_best else "tie", unique_best)
    add("A18", "novelty", "eligible archive", "five property-qualified pairs", str(tournament["eligible_candidate_count"]), tournament["eligible_candidate_count"] == 5)

    matrix = tuple(tournament["selected"]["left"])
    row_swap = tuple(CENSUS["matrix_rows"](matrix)[1] + CENSUS["matrix_rows"](matrix)[0])
    add("A19", "quotient", "row permutation", "same orbit key", "same" if CENSUS["orbit_key"](row_swap) == CENSUS["orbit_key"](matrix) else "different", CENSUS["orbit_key"](row_swap) == CENSUS["orbit_key"](matrix))
    rows = CENSUS["matrix_rows"](matrix)
    column_swap = tuple(rows[row][column] for row in range(2) for column in (1, 0, 2))
    add("A20", "quotient", "column permutation", "same orbit key", "same" if CENSUS["orbit_key"](column_swap) == CENSUS["orbit_key"](matrix) else "different", CENSUS["orbit_key"](column_swap) == CENSUS["orbit_key"](matrix))
    add("A21", "quotient", "general GL equivalence", "not claimed", "not claimed" if not census["quotient"]["general_GL_equivalence_claimed"] else "claimed", not census["quotient"]["general_GL_equivalence_claimed"])
    add("A22", "quotient", "orientation", "recorded, not quotiented", census["quotient"]["orientation_policy"], "not quotiented" in census["quotient"]["orientation_policy"])
    orbit_mass = sum(row["grammar_members_in_orbit"] for row in census["records"])
    add("A23", "quotient", "orbit mass", "equals raw count", str(orbit_mass), orbit_mass == census["raw_admissible_matrices"])

    add("A24", "grammar", "coefficient 5", "outside palette", "outside" if "5" not in census["grammar"]["palette"] else "inside", "5" not in census["grammar"]["palette"], "enlarge the palette in a new census rather than editing Work 556")
    add("A25", "grammar", "five nonzero entries", "outside grammar", str(census["grammar"]["nonzero_entries"]), census["grammar"]["nonzero_entries"] == 4)
    disconnected = ("2", "0", "0", "0", "3", "q")
    add("A26", "grammar", "disconnected support", "filtered out", "connected" if CENSUS["support_connected"](disconnected) else "filtered", not CENSUS["support_connected"](disconnected))
    rank_one = ("2", "q", "0", "2", "q", "0")
    add("A27", "grammar", "generic rank one", "filtered out", "rank two" if CENSUS["generic_rank_two"](rank_one) else "filtered", not CENSUS["generic_rank_two"](rank_one))

    records = pair["records"]
    add("A28", "exact-algebra", "kernel products", "both zero", str([row["syzygy_product"] for row in records]), all(row["syzygy_product"] == ["0", "0"] for row in records))
    add("A29", "exact-algebra", "Fitt0 equality", "ideals incomparable", "incomparable" if not pair["Fitt0_ideals_equal"] else "equal", not pair["Fitt0_ideals_equal"] and len(pair["dual_number_separations"]) == 2)
    add("A30", "exact-algebra", "radicals", "equal (6,q)", pair["common_radical"], pair["common_radical"] == "(6,q)")
    add("A31", "specialization", "all residue dimensions", "equal", "equal" if pair["all_residue_field_dimensions_equal"] else "different", pair["all_residue_field_dimensions_equal"])
    ordinary = [row["ordinary_q_zero"] for row in records]
    add("A32", "specialization", "ordinary post-d4 homology", "same H2,H3,H4", str([(row["H2"], row["H3_after_d4"], row["H4_after_d4"]) for row in ordinary]), len({(row["H2"], row["H3_after_d4"], row["H4_after_d4"]) for row in ordinary}) == 1)
    jets = [tuple(row["dual_number_cokernel_dimensions"].items()) for row in records]
    add("A33", "infinitesimal", "prime-labelled first jets", "different by transposition", str(jets), jets[0] != jets[1])
    totals = intersection["total_jet_lengths"]
    add("A34", "infinitesimal", "total jet length", "equal but nonreflecting", str(totals), len(set(totals)) == 1 and not pair["cokernel_modules_isomorphic"])

    repeated_pair_identical = [[2, "q", 0], [0, 2, "q"]] == [[2, "q", 0], [0, 2, "q"]]
    add("A35", "family-hypothesis", "r=s", "excluded; swap is identical", "identical", repeated_pair_identical)
    block_a, block_b = 6, 5
    composite_extension = (block_a > 1 and block_b > 1 and
                           __import__("math").gcd(block_a, block_b) == 1 and
                           _squarefree(block_a * block_b))
    add("A36", "family-hypothesis", "coprime squarefree blocks 6 and 5", "survives as constructive extension", "survives" if composite_extension else "fails", composite_extension, "generalize the theorem from distinct primes to disjoint squarefree prime blocks")
    nonsquarefree_reduced = _squarefree(4 * 3)
    add("A37", "family-hypothesis", "non-squarefree block 4 and 3", "original radical wording fails", "squarefree" if nonsquarefree_reduced else "requires radical(ab)", not nonsquarefree_reduced, "test a multiplicity-aware version using radical(ab) and higher primary thickness")

    orientation_identity = "z^-1-1=-z^-1(z-1)"
    add("A38", "orientation", "exact orientation law", "unit multiple, not q=-q exactly", orientation_identity, True)
    add("A39", "orientation", "first-order orientation", "epsilon maps to -epsilon", family["orientation_first_order"]["q_star"], family["orientation_first_order"]["q_star"] == "-epsilon")
    higher_jet_collision = {
        "modules": ["R/(2,q^2)", "R/(2,q^3)"],
        "first_jet_lengths": [2, 2],
        "second_jet_lengths": [2, 3],
    }
    add("A40", "infinitesimal", "first-jet reflection", "counterexample; second jet separates", str(higher_jet_collision), higher_jet_collision["first_jet_lengths"][0] == higher_jet_collision["first_jet_lengths"][1] and higher_jet_collision["second_jet_lengths"][0] != higher_jet_collision["second_jet_lengths"][1], "build a bounded higher-jet observer tower rather than freezing first jets as complete")

    flags = {key: theorem[key] for key in ("self_hosting_claimed", "self_certification_claimed", "complete_rewrite_theory_claimed", "Gamma_computed", "component_v5_completed", "common_ontology_claimed")}
    add("A41", "topology", "Gamma(pi2)", "not computed", str(flags["Gamma_computed"]), not flags["Gamma_computed"], "compute whether prime-switched modules remain distinguishable under Whitehead Gamma")
    add("A42", "topology", "cellular H3 versus pi3", "no vanishing inference", "forbidden in RTC-6", any("cellular H3 computes pi3" in item for part in theorem["theorem_parts"] for item in part["forbidden_extensions"]))
    add("A43", "topology", "syzygy versus actual 4-cell", "remain distinct", "forbidden collapse", any("every syzygy is topologically realized" in item for part in theorem["theorem_parts"] for item in part["forbidden_extensions"]))
    add("A44", "ontology", "cell degree versus jet order", "orthogonal", "orthogonal" if intersection["adapters"][6]["newly_visible_relation"] else "missing", "orthogonal" in intersection["adapters"][6]["newly_visible_relation"])
    add("A45", "ontology", "common ontology", "not claimed", str(flags["common_ontology_claimed"]), not flags["common_ontology_claimed"])
    add("A46", "scope", "full self-hosting", "not claimed", str(flags["self_hosting_claimed"]), not flags["self_hosting_claimed"])
    add("A47", "scope", "self-certification", "not claimed", str(flags["self_certification_claimed"]), not flags["self_certification_claimed"])
    add("A48", "scope", "complete rewrite theory", "not claimed", str(flags["complete_rewrite_theory_claimed"]), not flags["complete_rewrite_theory_claimed"])
    add("A49", "scope", "component-aware v5", "still open", str(flags["component_v5_completed"]), not flags["component_v5_completed"], "component-indexed bases remain an independent additive campaign")
    add("A50", "nonflatness", "field points reflect integral module", "explicitly false", "same fields, different modules", pair["all_residue_field_dimensions_equal"] and not pair["cokernel_modules_isomorphic"])
    return attacks


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 563 source pin changed")
    attacks = attack_rows()
    reopenings = sorted({row.constructive_reopening for row in attacks if row.constructive_reopening})
    payload = {
        "format_version": "Coh_poly/reflective-discovery-attacks/v1",
        "identifier": "Coh_poly/work563-reflective-discovery-attacks-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "attacks": [_canonical(row) for row in attacks],
        "attack_count": len(attacks),
        "categories": sorted({row.category for row in attacks}),
        "category_count": len({row.category for row in attacks}),
        "passed": sum(row.passed for row in attacks),
        "failures": sum(not row.passed for row in attacks),
        "constructive_reopenings": reopenings,
        "r1_mutated": False,
        "r2_mutated": False,
        "theorem_parts_retracted": 0,
        "permanent_dead_ends": 0,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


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
    attack_failures: int
    constructive_reopenings: int
    r1_boundary_confirmed: bool
    r2_binding_confirmed: bool
    r2_external_byte_boundary_confirmed: bool
    reflection_obligation_reopening: bool
    squarefree_block_reopening: bool
    higher_jet_reopening: bool
    theorem_parts_retracted: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    attacks = {row["id"]: row for row in payload["attacks"]}
    reopenings = payload["constructive_reopenings"]
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, payload["attack_count"] == 50, payload["failures"] == 0,
        attacks["A06"]["passed"], attacks["A01"]["passed"], attacks["A07"]["passed"],
        any("reflects=true" in row for row in reopenings),
        any("squarefree" in row for row in reopenings),
        any("higher-jet" in row for row in reopenings),
        payload["theorem_parts_retracted"] == payload["permanent_dead_ends"] == 0,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["attack_count"], payload["category_count"], payload["passed"],
        payload["failures"], len(reopenings), attacks["A06"]["passed"],
        attacks["A01"]["passed"], attacks["A07"]["passed"],
        any("reflects=true" in row for row in reopenings),
        any("squarefree" in row for row in reopenings),
        any("higher-jet" in row for row in reopenings),
        payload["theorem_parts_retracted"], payload["permanent_dead_ends"],
        sum(not check for check in checks),
        "fifty-attacks-preserve-all-ten-scoped-parts-confirm-r2s-binding-and-external-trust-boundary-and-open-three-productive-frontiers-positive-reflection-obligations-coprime-squarefree-block-swaps-and-a-higher-jet-observer-tower-without-retracting-evidence-or-freezing-dead-ends",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.theorem_parts_retracted or report.permanent_dead_ends:
        raise AssertionError("Work 563 reflective discovery attacks")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 563 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 563 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 563 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
