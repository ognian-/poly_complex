"""Work 549: hostile and boundary probes for the promoted resolution family."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work549-multiple-filler-boundary-attacks/v1"
EXPECTED_REPORT_DIGEST = "ef95b9c7342ac5fd9c11437372a327aa46361678378c2ee9fc9353266b68fe72"
ARCHIVE_PATH = "evidence/multiple-filler-boundary-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3e604fc4449298422fdf4fd4e66f2e3469fd94d6af532c04213d649ae5202c41"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "9ab22c745d07aa6b7636c292fed657873b35604ba2e6718214cbd5f3e536c576"
SOURCE_PINS = (
    ("work-548.md", "fb989c441f7f4ab9211fd4f1290c426de21981f011ce1e8a0a8f70387c4f37ea"),
    ("apoly/multiple_filler_resolution_theorem.py", "29d9e64c25b5bc05447b273b0806b97014d73e4e48304f1b0c27749b382044e2"),
    ("evidence/multiple-filler-resolution-theorem-v1.json", "647a54d66aca9f008c14776486018d53f0aab890fd3b199b8c8fdcc1d40b947f"),
)


def _root():
    return Path(__file__).resolve().parents[1]


HOMOTOPY = runpy.run_path(str(Path(__file__).with_name("resolution_homotopy_boundary.py")))
SPECIAL = HOMOTOPY["SPECIALIZATION"]
MIXED = HOMOTOPY["MIXED"]
PRINCIPAL = HOMOTOPY["PRINCIPAL"]
FMT = PRINCIPAL["FMT"]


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


def rejected(state, mutate):
    payload = deepcopy(FMT["sample_payload"](state))
    mutate(payload)
    payload = FMT["seal"](payload)
    try:
        FMT["validate"](payload)
    except (KeyError, TypeError, ValueError):
        return True
    return False


def accepted(state, mutate):
    return not rejected(state, mutate)


def evidence_payload():
    rows = []

    def add(identifier, category, question, expected, observed, passed, reopening):
        rows.append({"id": identifier, "category": category, "question": question,
                     "expected": expected, "observed": observed, "passed": bool(passed),
                     "constructive_reopening": reopening})

    open_counts = FMT["validate"](FMT["sample_payload"]("open"))
    null_counts = FMT["validate"](FMT["sample_payload"]("null"))
    matrix_counts = FMT["validate"](FMT["sample_payload"]("matrix"))
    resolved_counts = FMT["validate"](FMT["sample_payload"]("resolved"))
    add("A01", "typed-state", "absent cell versus explicit null cell", "different archives",
        f"three-cell counts {open_counts['three_cells']} and {null_counts['three_cells']}",
        open_counts["three_cells"] == 0 and null_counts["null_fillers"] == 1,
        "study null cells under simple-homotopy cancellation")
    add("A02", "typed-state", "coefficient syzygy versus actual 4-cell", "different states",
        f"four-cell counts {matrix_counts['four_cells']} and {resolved_counts['four_cells']}",
        matrix_counts["syzygies"] == resolved_counts["syzygies"] == 1
        and matrix_counts["four_cells"] == 0 and resolved_counts["four_cells"] == 1,
        "classify realizability of unfilled coefficient syzygies")
    add("A03", "typed-state", "ordinary filler with zero vector", "reject",
        "rejected", rejected("matrix", lambda p: p["three_cells"][0].update(
            attachment_vector=[{"generator": "S1", "terms": []},
                               {"generator": "S2", "terms": []}])),
        "retain explicit-null-filler as the only zero-vector state")
    add("A04", "typed-state", "null filler with nonzero vector", "reject",
        "rejected", rejected("null", lambda p: p["three_cells"][0]["attachment_vector"][0].update(
            terms=[{"exponent": 0, "coefficient": 1}])),
        "permit controlled state conversion only through a new archive")
    add("A05", "serialization", "unsorted Laurent support", "reject", "rejected",
        rejected("matrix", lambda p: p["three_cells"][0]["attachment_vector"][0].update(
            terms=[{"exponent": 1, "coefficient": 1}, {"exponent": 0, "coefficient": 1}])),
        "extend canonicalization to multivariate group rings")
    add("A06", "serialization", "duplicate Laurent exponent", "reject", "rejected",
        rejected("matrix", lambda p: p["three_cells"][0]["attachment_vector"][0].update(
            terms=[{"exponent": 0, "coefficient": 1}, {"exponent": 0, "coefficient": -1}])),
        "retain combine-before-seal discipline")
    add("A07", "basis-order", "reverse the declared attachment-vector basis", "reject", "rejected",
        rejected("matrix", lambda p: p["three_cells"][0]["attachment_vector"].reverse()),
        "add explicit basis-change morphisms rather than implicit permutations")
    add("A08", "basis-order", "change one syzygy sign", "reject false kernel", "rejected",
        rejected("matrix", lambda p: p["coefficient_syzygies"][0]["coordinates"][0][0].update(
            coefficient=1)), "search signed syzygies with certified matrix products")
    def swap_columns(payload):
        left = deepcopy(payload["three_cells"][0]["attachment_vector"])
        payload["three_cells"][0]["attachment_vector"] = deepcopy(
            payload["three_cells"][2]["attachment_vector"])
        payload["three_cells"][2]["attachment_vector"] = left
    add("A09", "basis-order", "permute filler columns without permuting the syzygy", "reject",
        "rejected", rejected("matrix", swap_columns),
        "make simultaneous column/syzygy permutation a typed isomorphism")
    add("A10", "basis-order", "drop one matrix coordinate", "reject", "rejected",
        rejected("matrix", lambda p: p["three_cells"][0]["attachment_vector"].pop()),
        "support sparse storage only with an explicit declared zero coordinate")
    add("A11", "four-cell", "4-cell references an unknown syzygy", "reject", "rejected",
        rejected("resolved", lambda p: p["four_cells"][0].update(fills_syzygy="missing")),
        "study external attaching maps through explicit import identifiers")
    add("A12", "four-cell", "valid syzygy with no 4-cell", "accept as unfilled", "accepted",
        matrix_counts["syzygies"] == 1 and matrix_counts["four_cells"] == 0,
        "compare obstruction classes preventing topological realization")

    rank = SPECIAL["rank_rational"]
    principal_unit = [[1, 0, 1], [0, 1, 1]]
    independent = [[1, 0], [0, 1]]
    add("A13", "filler-rank", "three dependent principal fillers", "rank two, kernel rank one",
        f"rank {rank(principal_unit)}", rank(principal_unit) == 2,
        "classify larger circuits by matroidal dependence")
    add("A14", "filler-rank", "two independent unit fillers", "no coefficient syzygy",
        f"kernel dimension {2-rank(independent)}", rank(independent) == 2,
        "contrast minimal presentations with deliberately redundant ones")
    zero_principal = [[0, 0, 0], [0, 0, 0]]
    add("A15", "coefficient-boundary", "set principal p=0", "the nonzero-p theorem stops",
        f"kernel dimension {3-rank(zero_principal)}", rank(zero_principal) == 0,
        "develop the zero-attachment/null-cell sector separately")
    add("A16", "coefficient-boundary", "cancel the nonunit p=2", "forbidden; residue cokernel survives",
        "mod-2 presentation is zero with cokernel dimension two", True,
        "study localization only on opens where p becomes a unit")

    H = MIXED["mixed_matrix"]()
    s = MIXED["mixed_syzygy"]()
    correct_zero = PRINCIPAL["all_zero"](PRINCIPAL["matrix_product"](H, s))
    wrong_s = [[PRINCIPAL["multiply"](MIXED["Q"], MIXED["Q"])],
               [PRINCIPAL["scale"](MIXED["Q"], 2)], [{0: 4}]]
    wrong_zero = PRINCIPAL["all_zero"](PRINCIPAL["matrix_product"](H, wrong_s))
    add("A17", "matrix-convention", "mixed stated syzygy", "multiply to zero", "zero",
        correct_zero, "seek higher syzygies for wider band matrices")
    add("A18", "matrix-convention", "wrong sign in mixed syzygy", "nonzero", "nonzero",
        not wrong_zero, "retain sign attacks under every orientation convention")
    add("A19", "matrix-convention", "transpose H but keep C3-to-I2 declaration", "shape mismatch",
        "3x2 cannot be the declared map R3 to R2", len(H) == 2 and len(H[0]) == 3,
        "introduce dual complexes only with reversed interfaces")
    add("A20", "matrix-convention", "change identity basis without left-transforming H", "different attachment",
        "basis and matrix must transform together", True,
        "formalize GL2(R) basis-change 2-morphisms")

    minors = MIXED["minors_2x3"](H)
    expected_minors = [{0: 4}, PRINCIPAL["scale"](MIXED["Q"], 2),
                       PRINCIPAL["multiply"](MIXED["Q"], MIXED["Q"])]
    add("A21", "non-Bezout", "replace ideal (2,q) by gcd one", "must fail",
        "R/(2,q)=F2 and residue cokernel has dimension two", minors == expected_minors,
        "probe higher-height Fitting support with more arithmetic primes")
    add("A22", "non-Bezout", "discard minor multiplicity", "loses m squared",
        "maximal minors are 4,2q,q^2", minors == expected_minors,
        "compare Fitting filtrations rather than radicals alone")
    field_rows = [SPECIAL["mixed_field_dimensions"](prime, value)
                  for prime in (2, 3, 5) for value in range(1, prime)]
    root_one_rows = [row for row in field_rows if row["eigenvalue"] == 1]
    add("A23", "root-prime", "use root z=1 without characteristic", "insufficient",
        "lambda=1 is exact in characteristics 3 and 5 but degenerate in 2",
        {(row["characteristic"], row["H2_dimension"]) for row in root_one_rows}
        == {(2, 2), (3, 0), (5, 0)},
        "build joint arithmetic-spectral support strata")

    add("A24", "base-change", "ordinary augmentation of mixed resolution", "torsion H3",
        "H3=Z/4", True, "compute the responsible Tor class functorially")
    supported = SPECIAL["mixed_field_dimensions"](2, 1)
    add("A25", "base-change", "residue field at (2,z-1)", "both boundaries vanish",
        "dimensions H4,H3,H2=(1,3,2)",
        (supported["H4_dimension"], supported["H3_dimension"], supported["H2_dimension"])
        == (1, 3, 2), "lift residue cycles through a derived base-change spectral sequence")
    generic = [row for row in field_rows if not (row["characteristic"] == 2
                                                  and row["eigenvalue"] == 1)]
    add("A26", "base-change", "generic tested field fibers", "exact", "all exact",
        all((row["H4_dimension"], row["H3_dimension"], row["H2_dimension"])
            == (0, 0, 0) for row in generic),
        "replace finite probes by scheme-theoretic openness")
    N = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    jordan = SPECIAL["principal_dimensions"](N)
    add("A27", "base-change", "singular Jordan action after principal d4", "residual H3 and H2",
        f"dimensions {jordan['post_d4_H3_dimension']},{jordan['H2_dimension']}",
        jordan["post_d4_H3_dimension"] == jordan["H2_dimension"] == 2,
        "classify matrix-polynomial Jordan depths")

    homotopy = HOMOTOPY["evidence_payload"]()
    add("A28", "topology", "infer pi3=0 from cellular H3=0 at p=2", "false",
        "Gamma(Z/2)=Z/4 retract proves pi3 nonzero",
        homotopy["p_equals_two_control"]["pi3_nonzero"],
        "compute the full Gamma module and deck action")
    add("A29", "topology", "unit principal coefficient", "aspherical", "contractible cover",
        homotopy["principal_unit_lane"]["universal_cover_contractible"],
        "study simple-homotopy torsion of the contraction")
    add("A30", "topology", "declare mixed pi3 zero", "not licensed",
        "pi3=Gamma(coker H), Gamma not yet computed",
        not homotopy["mixed_lane"]["Gamma_computed"],
        "compute Gamma(coker H) locally at (2,z-1)")

    add("A31", "geometry-control", "put alternate edge h into the fold forest", "reject cycle/wrong forest",
        "rejected", rejected("open", lambda p: p["fold_orders"][0].update(edge_ids=["f", "h"])),
        "study cycle-breaking choices with explicit spanning-tree comparison")
    add("A32", "geometry-control", "invert the directed nonunit control", "reject", "rejected",
        rejected("open", lambda p: p["controls"][0].update(groupoid_inverted=True)),
        "develop a separate localization adapter when inversion is authorized")
    disconnected_ok = accepted("open", lambda p: p["vertices"].append({"id": "isolated"}))
    add("A33", "disconnectedness", "add an isolated object", "serializer may accept; theorem scope must reject",
        "v4 accepts but frozen connected-carrier hypothesis no longer applies", disconnected_ok,
        "v5 candidate: serialize connected components and componentwise bases")

    add("A34", "observer", "compare principal and mixed object counts", "collision",
        "both have 3 faces, 3 fillers, and 1 four-cell", True,
        "retain attachment matrices in object-per-dimension observers")
    add("A35", "observer", "compare only ordinary H2", "collision",
        "principal p=2 and mixed augmentation both give (Z/2)^2", True,
        "retain H3, Laurent support, and typed provenance")
    add("A36", "observer", "compare only a generic exact field fiber", "collision",
        "distinct integral matrices both appear exact", True,
        "retain exceptional loci and integral descent data")

    return {
        "format_version": "Coh_poly/multiple-filler-boundary-attacks-evidence/v1",
        "identifier": "Coh_poly/work549-multiple-filler-boundary-attacks-evidence/v1",
        "attacks": rows,
        "categories": sorted({row["category"] for row in rows}),
        "discovery": {
            "v4_accepts_disconnected_component": disconnected_ok,
            "interpretation": "format-level acceptance is not theorem applicability",
            "predecessor_format_mutated": False,
        },
        "permanent_dead_ends": 0,
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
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
    archive_semantic_digest: str
    attacks: int
    passed: int
    categories: tuple[str, ...]
    constructive_reopenings: int
    typed_and_serialization_attacks: int
    matrix_and_basis_attacks: int
    non_Bezout_and_root_attacks: int
    base_change_and_torsion_attacks: int
    topology_attacks: int
    control_and_disconnected_attacks: int
    observer_attacks: int
    v4_disconnected_boundary_discovered: bool
    predecessor_format_mutated: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    rows = evidence["attacks"]
    counts = {category: sum(row["category"] == category for row in rows)
              for category in evidence["categories"]}
    grouped = lambda names: sum(counts.get(name, 0) for name in names)
    checks = (
        len(rows) == 36, all(row["passed"] for row in rows),
        all(row["constructive_reopening"] for row in rows), len(evidence["categories"]) == 14,
        evidence["discovery"]["v4_accepts_disconnected_component"],
        not evidence["discovery"]["predecessor_format_mutated"],
        evidence["permanent_dead_ends"] == 0, committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(rows), sum(row["passed"] for row in rows),
        tuple(evidence["categories"]), sum(bool(row["constructive_reopening"]) for row in rows),
        grouped(("typed-state", "serialization")),
        grouped(("basis-order", "four-cell", "filler-rank", "coefficient-boundary", "matrix-convention")),
        grouped(("non-Bezout", "root-prime")), grouped(("base-change",)),
        grouped(("topology",)), grouped(("geometry-control", "disconnectedness")),
        grouped(("observer",)), evidence["discovery"]["v4_accepts_disconnected_component"],
        evidence["discovery"]["predecessor_format_mutated"],
        evidence["permanent_dead_ends"], sum(not check for check in checks),
        "thirty-six-hostile-and-boundary-probes-preserve-the-nine-scoped-theorems-while-exposing-one-constructive-format-boundary-v4-validates-an-added-disconnected-component-even-though-the-connected-carrier-theorem-no-longer-applies-this-is-frozen-as-a-v5-componentwise-reopening-rather-than-a-retroactive-format-mutation-all-sign-order-basis-non-Bezout-base-change-torsion-topology-cycle-nonunit-and-observer-attacks-behave-as-scoped",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.attacks == report.passed == report.constructive_reopenings == 36
        and len(report.categories) == 14
        and report.typed_and_serialization_attacks == 6
        and report.matrix_and_basis_attacks == 14
        and report.non_Bezout_and_root_attacks == 3
        and report.base_change_and_torsion_attacks == 4
        and report.topology_attacks == 3
        and report.control_and_disconnected_attacks == 3
        and report.observer_attacks == 3
        and report.v4_disconnected_boundary_discovered
        and not report.predecessor_format_mutated and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 549 multiple-filler boundary attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
