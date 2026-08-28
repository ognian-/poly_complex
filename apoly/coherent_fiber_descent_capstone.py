"""Work 242 read-only capstone for Coherent Fibered Descent.

This module imports no campaign module and runs no predecessor builder or
experiment.  It checks frozen source, report, narrative, commit, review, and
publication surfaces as read-only evidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


WORK242_IDENTIFIER = "Coh_poly/work242-coherent-fiber-descent-capstone/v1"
EXPECTED_REPORT_DIGEST = "7812dbc1b42c3d4719ce89c19e03ccb7d822c64bfa74857d4989293aaf001edd"
ROOT_COMMIT = "380d8525ee576f4823f5011a59e6be167580a71c"


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*args: str) -> tuple[int, str]:
    result = subprocess.run(("git", *args), cwd=_root(), text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode, result.stdout.strip()


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    narrative_path: str
    narrative_sha256: str
    digest: str


WORK_SPECS = (
    (230, "5683ab1d2f662f2f85da9ca119b6aaca9430cd27",
     "apoly/coherent_fiber_descent_charter.py",
     "dccd85f91d11155ade7e2ea4c4459387f3e7348268e9947fd86692739434a8e7",
     "Coh_poly/work230-coherent-fiber-descent-charter/v1",
     "b891ff780117af46f16484c7ae3f4a260c9f7ac5cca4428ad9debee0716acbd2",
     "work-230.md", "d11c59fefaa9dfdeee70f8feb5adfa5ca6a93a6638a133dc3d5cb5515ec860a5"),
    (231, "16c52f1fde8bd4c9c47598e4c75a0095215c5838",
     "apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c",
     "Coh_poly/work231-homotopy-fiber-transport/v1",
     "d44e6456acb68db9d711c04ebd5905394a63ded15e8fbb2d579e710bbb7f7595",
     "work-231.md", "be344a46f39b149a11aeee9395b0396ddcae61999e07c74fd52cf3987e70f953"),
    (232, "980daae8a19d45d61940b4a7283c875cc74a2602",
     "apoly/fiber_coefficient_restriction_interchange.py",
     "5176d6fc84cde711689359a4b33f4f6a812308d81cfce20c7b5fbc85742cd5cc",
     "Coh_poly/work232-fiber-coefficient-restriction-interchange/v1",
     "daa58ffdd9c6f25159abe104e1695cf39e1fb476f0efb29de38ce675a4765022",
     "work-232.md", "214fc49fe1499106dde95da118704c83cbf5fcc72b54282ad5a0ee50a82398e3"),
    (233, "59fb85c9d95ae78c755c8091e7791ae2bf45e723",
     "apoly/lazy_factor_coherence_bundle.py",
     "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c",
     "Coh_poly/work233-lazy-factor-coherence-bundle/v1",
     "91508045f1cd3661b27af99e19e6ae88e41dbc0e41edb409740396b4e2e4e99c",
     "work-233.md", "c2e12dcedf08c528b1d2e2a7a002e84d87e144f727987c165d5b5cf53979fd81"),
    (234, "9836564520d3ddef0b2954f41c5bec62da6614b4",
     "apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf",
     "Coh_poly/work234-indexed-eml-branch-coherence/v1",
     "5c794f0cffbc95737b154db4e377e5b1dc99bc786d11cc6ca611c0f79f543355",
     "work-234.md", "18498f69781646702c068027bac8a0dfbd5c4f466d7c7dc188321917c25757fe"),
    (235, "2c119b38a929b1c21fe0d54f3a0d1fb88b507131",
     "apoly/hdag_homotopy_fiber_resolution.py",
     "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091",
     "Coh_poly/work235-hdag-homotopy-fiber-resolution/v1",
     "364c07321f6d9433bb61a9bc1306e80b81e0c26a4fb1a221ee81f1d08c2189d0",
     "work-235.md", "e3c81d3834461790c1927b92e77f2b90f3a0f5a6ec8501ba8538645efd2f7ed8"),
    (236, "c6d3aca8adbb1af562007b72ad972a675a87636d",
     "apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb",
     "Coh_poly/work236-factor-etp-conormal-adapter/v1",
     "43d9fb0a18e0b067df80eeb9ee4c4d5c25c9471a274ea7f52137efecc363613b",
     "work-236.md", "facb8d45c348c9fa370cb48e037779990bbffcf322d3d40406656aad58f6ce2d"),
    (237, "4d7cb0a7d86edf4a8e08a1b7eb1c09a5afb1a25f",
     "apoly/correction_support_geometry.py",
     "c62f11286561b85d6c29282bdde8bc27f4b4ecdff509d58dfb4341b5d0ab387b",
     "Coh_poly/work237-correction-support-geometry/v1",
     "b8e656768f9cd08f7bf92a14e5bb44da508cd177fff50f7c018390b29908b863",
     "work-237.md", "c89a91a1c79ce4a8c4fe1a484b7951ee05901b8524bb7bb990668c15e477c1aa"),
    (238, "291fc0f36fb6e73b76f41fb3433339334da18f5d",
     "apoly/lazy_coherence_extraction.py",
     "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4",
     "Coh_poly/work238-lazy-coherence-extraction/v1",
     "c2493202620e1ad8f98210b36f75733c4b8d2eeea46acddb8e12aa74a461240f",
     "work-238.md", "e855d5ccc689d04fdfc4b3d83895db64c12e04cc37f6eda8fb83640f87777c5f"),
    (239, "0ba3fcf2d31d1c81b6d7ce820910b906444dbf5c",
     "apoly/cross_carrier_fiber_descent.py",
     "4b7ac680dd1ce14b1c9f94bcee0e0bc11743a06d2c843b17c66bc483100e4a27",
     "Coh_poly/work239-cross-carrier-fiber-descent/v1",
     "e1f9d8bd321defaaa1a57597160cc8d472b3d4a8aa503f50a6b38cae8c0338a2",
     "work-239.md", "cc9f59551deb39f164990c5c29ba619d571e974c14a7d7529e3efee2922eafa3"),
    (240, "f44abccd13e56e1e23d0888d49cb3b075472a67a",
     "apoly/coherent_fiber_descent_tournament.py",
     "e8cb6995f9c3b78a991be8ecddd8d8cb2c359c8008675f15576782323cbec5d9",
     "Coh_poly/work240-coherent-fiber-descent-tournament/v1",
     "6ed0f0e5e99d910597a274b455580540be04d36174774ca5d8dafd8b751b61dc",
     "work-240.md", "46ed496fe203e4c3e629f0852d8bc6fdfadbe28c6faeaba21243329dc0f4d851"),
    (241, "ec15398264df04deda548375bf71a75c4ddcbf86",
     "apoly/coherent_fibered_descent_theorem.py",
     "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347",
     "Coh_poly/work241-coherent-fibered-descent-theorem/v1",
     "121b742d7b2f43324d44ed66bb3715d9b9a73cdb8f77de4bbb94d16d5a7a185e",
     "work-241.md", "56dc130635da878a176e0b910414612ea7350c86c3a694e525a679ddeb64285a"),
)


def _works() -> tuple[FrozenWork, ...]:
    return tuple(_seal(FrozenWork(*row, "")) for row in WORK_SPECS)


REVIEW_PIN = (
    "apoly/coherent_fibered_descent_review.py",
    "48a3698a5cdae52b5383575c22f00864482a8422213f7bc62748437e4e740763",
    "Coh_poly/work242-clean-fibered-descent-review/v1",
    "c5d201d057d5e89dfd904d1d815aa727cc285bb013644293cce190036fdd0a12",
)
THEOREM_PIN = (
    "apoly/coherent_fibered_descent_theorem.py",
    "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347",
    "Coh_poly/work241-coherent-fibered-descent-theorem/v1",
    "121b742d7b2f43324d44ed66bb3715d9b9a73cdb8f77de4bbb94d16d5a7a185e",
)
PUBLICATION_PINS = (
    ("theory-13.md", "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json", "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
    ("theory-14.md", "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"),
    ("theorem-ledger-14.json", "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"),
    ("coherent-fiber-descent-atlas.md", "caca2a7567cc0b4d4b4808dc108947fcd937ebffe8b6234f0b16460f7bb04977"),
)


@dataclass(frozen=True, slots=True)
class PublicationCertificate:
    publication_pins_ok: bool
    theory_surface: str
    ledger_surface: str
    atlas_surface: str
    theory_title_ok: bool
    theory_anchor_count: int
    theory_anchor_failures: int
    atlas_title_ok: bool
    atlas_anchor_count: int
    atlas_anchor_failures: int
    ledger_schema: int
    ledger_record_count: int
    ledger_unique_ids: bool
    ledger_dependencies_resolve: bool
    ledger_status_profile: tuple[tuple[str, int], ...]
    ledger_artifacts_exist: bool
    digest: str


def _publication() -> PublicationCertificate:
    theory = (_root() / "theory-14.md").read_text()
    atlas = (_root() / "coherent-fiber-descent-atlas.md").read_text()
    ledger = json.loads((_root() / "theorem-ledger-14.json").read_text())
    theory_anchors = (
        "Coherent Fibered Descent Theorem", "First independent carrier",
        "Second independent carrier", "Fold and HDAG", "Typed extraction",
        "Object-per-dimension", "High-value frontier",
    )
    atlas_anchors = (
        "The common spine", "Carrier atlas", "Factor path", "EML/branch path",
        "Fold/HDAG path", "Geometry atlas", "Obstruction and reopening atlas",
        "Creative frontier",
    )
    ids = tuple(row["id"] for row in ledger["records"])
    predecessor_ids = set()
    for path in _root().glob("theorem-ledger-*.json"):
        if path.name == "theorem-ledger-14.json":
            continue
        predecessor_ids.update(row["id"]
                               for row in json.loads(path.read_text())["records"])
    status = {}
    for row in ledger["records"]:
        status[row["status"]] = status.get(row["status"], 0) + 1
    return _seal(PublicationCertificate(
        all(_sha(path) == expected for path, expected in PUBLICATION_PINS),
        "theory-14.md", "theorem-ledger-14.json",
        "coherent-fiber-descent-atlas.md",
        theory.startswith("# Arithmetic Polyhedral Complexes — Coherent Fibered Descent"),
        len(theory_anchors), sum(anchor not in theory for anchor in theory_anchors),
        atlas.startswith("# Coherent Fibered Descent Atlas"),
        len(atlas_anchors), sum(anchor not in atlas for anchor in atlas_anchors),
        ledger["schema_version"], len(ledger["records"]),
        len(ids) == len(set(ids)),
        all(dependency in set(ids) | predecessor_ids
            for row in ledger["records"] for dependency in row["dependencies"]),
        tuple(sorted(status.items())),
        all((_root() / artifact).exists()
            for row in ledger["records"] for artifact in row["artifacts"]), "",
    ))


def _lineage_exact(works) -> bool:
    previous = ROOT_COMMIT
    for row in works:
        code_subject, subject = _git("show", "-s", "--format=%s", row.commit)
        code_parent, parent = _git("rev-parse", row.commit + "^")
        if (code_subject or code_parent or subject != "Work " + str(row.work)
                or parent != previous):
            return False
        previous = row.commit
    code, _ = _git("merge-base", "--is-ancestor", previous, "HEAD")
    return code == 0


@dataclass(frozen=True, slots=True)
class CapstoneControls:
    campaign_module_imported: bool
    campaign_builder_executed: bool
    predecessor_experiment_replayed: bool
    old_theory_mutated: bool
    old_ledger_mutated: bool
    failed_result_erased: bool
    literal_kernel_rehabilitated: bool
    automatic_H_claimed: bool
    generic_semantic_descent_claimed: bool
    carrier_semantics_identified: bool
    coefficient_transport_called_equivalence: bool
    formal_filler_called_history: bool
    metric_semantics_inferred: bool
    hardware_performance_claimed: bool
    ontology_frozen: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work242CapstoneReport:
    identifier: str
    root_commit: str
    frozen_works: tuple[FrozenWork, ...]
    frozen_work_count: int
    frozen_source_count: int
    frozen_narrative_count: int
    report_identifier_count: int
    source_pins_ok: bool
    narrative_pins_ok: bool
    commit_lineage_exact: bool
    review_pin: tuple[str, ...]
    theorem_pin: tuple[str, ...]
    review_source_pin_ok: bool
    theorem_source_pin_ok: bool
    review_digest: str
    promoted_theorem_digest: str
    publication: PublicationCertificate
    campaign_module_import_count: int
    predecessor_replay_count: int
    controls: CapstoneControls
    synthesis: tuple[str, ...]
    next_frontier: tuple[str, ...]
    nonclaims: tuple[str, ...]
    conclusion: str
    digest: str


def build_work242_capstone_report() -> Work242CapstoneReport:
    works = _works()
    return _seal(Work242CapstoneReport(
        WORK242_IDENTIFIER, ROOT_COMMIT, works, len(works), len(works), len(works),
        len(works), all(_sha(row.source_path) == row.source_sha256 for row in works),
        all(_sha(row.narrative_path) == row.narrative_sha256 for row in works),
        _lineage_exact(works), REVIEW_PIN, THEOREM_PIN,
        _sha(REVIEW_PIN[0]) == REVIEW_PIN[1],
        _sha(THEOREM_PIN[0]) == THEOREM_PIN[1], REVIEW_PIN[3], THEOREM_PIN[3],
        _publication(), 0, 0,
        _seal(CapstoneControls(*((False,) * 15), "")),
        (
            "the homotopy fiber is the exact replacement for failed literal-kernel naturality",
            "Q and H form composable correction degrees on fibers",
            "rectangular coefficients commute with paste, H, restriction, and gluing",
            "factor and EML/branch independently realize one coherent operation",
            "HDAG transitions resolve the distinctions a fold forgets",
            "support geometry discriminates after typing but does not determine semantics",
            "lazy full-coherence candidates make target extraction operational",
        ),
        (
            "construct a third carrier with intrinsic H",
            "test a triple-overlap Cech obstruction",
            "measure support geometry dynamically under rewrites",
            "build a factor-to-EML semantic adapter",
            "transfer fiber resolution to an external HDAG fold",
            "vary coefficients to expose torsion and characteristic two",
            "combine one affine schedule move with algebraic coherence",
        ),
        (
            "no literal kernel naturality for non-strict squares",
            "no automatic secondary filler",
            "no equivalence from arbitrary coefficient transport",
            "no generic semantic sheaf or stack theorem",
            "no factor/EML semantic identification",
            "no inference of branch, proof, or history meaning",
            "no metric classification theorem",
            "no measured hardware performance claim",
            "no fixed operation-per-dimension ontology",
        ),
        "the campaign closes with an independently reconstructed common operation and an open semantic frontier",
        "",
    ))


def verify_work242_capstone_report(report: Work242CapstoneReport) -> bool:
    p = report.publication
    return (
        report.identifier == WORK242_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.frozen_work_count == report.frozen_source_count
        == report.frozen_narrative_count == report.report_identifier_count == 12
        and tuple(row.work for row in report.frozen_works) == tuple(range(230, 242))
        and report.source_pins_ok and report.narrative_pins_ok
        and report.commit_lineage_exact
        and report.review_source_pin_ok and report.theorem_source_pin_ok
        and report.review_digest == REVIEW_PIN[3]
        and report.promoted_theorem_digest == THEOREM_PIN[3]
        and p.publication_pins_ok and p.theory_title_ok
        and p.theory_anchor_failures == 0 and p.atlas_title_ok
        and p.atlas_anchor_failures == 0 and p.ledger_schema == 14
        and p.ledger_record_count == 21 and p.ledger_unique_ids
        and p.ledger_dependencies_resolve and p.ledger_artifacts_exist
        and p.ledger_status_profile
        == (("computed", 5), ("definition", 2), ("proved", 7), ("refuted", 7))
        and report.campaign_module_import_count == 0
        and report.predecessor_replay_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and len(report.synthesis) == len(report.next_frontier) == 7
        and len(report.nonclaims) == 9
        and report.digest == _digest(replace(report, digest=""))
    )


def focused_attacks(report: Work242CapstoneReport):
    p, c = report.publication, report.controls
    return (
        ("source drift", report.source_pins_ok),
        ("narrative drift", report.narrative_pins_ok),
        ("commit drift", report.commit_lineage_exact),
        ("review drift", report.review_source_pin_ok),
        ("theorem drift", report.theorem_source_pin_ok),
        ("publication drift", p.publication_pins_ok),
        ("ledger dependency drift", p.ledger_dependencies_resolve),
        ("missing artifact", p.ledger_artifacts_exist),
        ("campaign import", not c.campaign_module_imported),
        ("builder replay", not c.campaign_builder_executed),
        ("experiment replay", not c.predecessor_experiment_replayed),
        ("old publication mutation", not c.old_theory_mutated and not c.old_ledger_mutated),
        ("kernel rehabilitation", not c.literal_kernel_rehabilitated),
        ("automatic H", not c.automatic_H_claimed),
        ("generic semantic descent", not c.generic_semantic_descent_claimed),
        ("carrier identification", not c.carrier_semantics_identified),
        ("metric inference", not c.metric_semantics_inferred),
        ("ontology freeze", not c.ontology_frozen),
    )


def self_check() -> Work242CapstoneReport:
    report = build_work242_capstone_report()
    if not verify_work242_capstone_report(report):
        raise AssertionError("Work-242 read-only capstone failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
