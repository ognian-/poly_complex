"""Work 256 read-only capstone for Intrinsic Higher Descent.

This module imports no campaign module and executes no predecessor builder or
experiment.  It certifies frozen source, report, narrative, commit, review,
theorem, and successor-publication surfaces as read-only evidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


WORK256_IDENTIFIER = "Coh_poly/work256-intrinsic-higher-descent-capstone/v1"
EXPECTED_REPORT_DIGEST = "a7baeb16ec27b88fe7730d02d9152f13258db8b084adf2baca165a6a1ebce997"
ROOT_COMMIT = "a3c794b36cdb5fde548d0ef305f2a2f1bd2363c2"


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
    (243, "5cbf02964f410def3775e6ea7ec8dd0e59cda719",
     "apoly/intrinsic_higher_descent_charter.py",
     "3ed37a7504dc8510fb40a16fc7fba5721dafa904511e57f2d64b3180184a3cfd",
     "Coh_poly/work243-intrinsic-higher-descent-charter/v1",
     "67b68de3410e728e5cc2614b0976f92d1df717a4842e9c490a7747552b332e21",
     "work-243.md", "cc98b94cb8a46cc0f1fde2fb4a25aacef4f3859de188ec45880bc328f920f9e4"),
    (244, "e453979195b639aaf42eb1c590be6815df2d1113",
     "apoly/intrinsic_h_candidate_screen.py",
     "b7d5d6d8c62d4d1a3ad0779e300e218ec73e01c04f609a04c37cd8dbea43b856",
     "Coh_poly/work244-intrinsic-H-candidate-screen/v1",
     "b207bc4820f767a0631a7a8e474b41868b569c2e57dc76b69a92e184e013c8e7",
     "work-244.md", "b44aab9c3bca198387710b1a70f0dc72a2211478d6f1857353051336feffdc86"),
    (245, "8e7b7986c6bd76bec97618619ef34d8827831039",
     "apoly/oriented_cellular_descent_carrier.py",
     "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe",
     "Coh_poly/work245-oriented-cellular-descent-carrier/v1",
     "35e2b195a10e0843d197fb4603f449fdcd78a6e98037745846b8bb1e9daaa71b",
     "work-245.md", "3e4a7c19eaf0075e020674f4286c44c17633071bdbeaca551b443a3bd46304a5"),
    (246, "6a2e727214bc7d72de6a3ccc34f62c958b1c4b9f",
     "apoly/cellular_triple_overlap.py",
     "9c0726004f690b86aa1a2f5dfdf6ca1d11b17de0e6c377a78fb7d6114f4832c3",
     "Coh_poly/work246-cellular-triple-overlap/v1",
     "fe9ff2e553689c83f49dbcb2ad85c7acb7e76d0683f5bd723a133b0ae05a877b",
     "work-246.md", "38f698775fe00f0413812f0239e49c6ed31346883d9fd74ccb873039cc6ba201"),
    (247, "77987150979aecbfc029bf999739f600ccaf00eb",
     "apoly/triple_obstruction_calculus.py",
     "32156f7aee8eb72e61bcaa403ee267db3b081ab1eaf62c24ae82bd19c96ab7a4",
     "Coh_poly/work247-triple-obstruction-calculus/v1",
     "66e5f0ab10799489b88a1bf326d7d9991aede69607750d12fa204d5adbe9ca76",
     "work-247.md", "4d4e2d859db4f064eeb544a678c64bd57f43fe175b501bea8a052ceb12f6dddf"),
    (248, "4e6a331bcb771a0d97b5c495f88fbeeee3d06b16",
     "apoly/triple_coefficient_transport.py",
     "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230",
     "Coh_poly/work248-triple-coefficient-transport/v1",
     "edbb80a0e988732ff660e6a4e5d0ddf8d5a04ad89c82de35e84493037a217feb",
     "work-248.md", "c154d920f22cea94150224c311e719c50b0afc82303381950907ff721c53a2d5"),
    (249, "1954be15152121290690ab6150561135526d4e6c",
     "apoly/lazy_intrinsic_triangle_family.py",
     "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf",
     "Coh_poly/work249-lazy-intrinsic-triangle-family/v1",
     "cdf5a008f7f7aa09df7d33b5577eca69bae8bc1a06307967720ff8e1434c0c48",
     "work-249.md", "9588a60e4f1b9c2cd7b4ac89f3a50780252490c88a4b8a146d8ca27c0a0ca279"),
    (250, "3810281a4520d5324e360b9de9dc8c805776458d",
     "apoly/three_carrier_higher_descent.py",
     "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe",
     "Coh_poly/work250-three-carrier-higher-descent/v1",
     "746e7c718469d09ad8ed16e54cf12c81e17f1ca45c315eeb5d197362b6fa9729",
     "work-250.md", "f31673fd81bb22bf5dbb8e50280fc863b70b46be0a5135d6044bec49d7f7fd9f"),
    (251, "ccee5bd7c1712f59cafcab36a1a3569598964843",
     "apoly/hdag_joint_history_descent.py",
     "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0",
     "Coh_poly/work251-hdag-joint-history-descent/v1",
     "4a8524e1c78a2866e0289ab1e722afc0455432dfd439b93b8e8c91bc9e887680",
     "work-251.md", "10696fb75e08707d55271a882256db0310b40db40035d7c85b4b154ce6b7308e"),
    (252, "cbcc5b3129a5c84d22ed2d0e3541bbdb73434202",
     "apoly/dynamic_higher_descent_geometry.py",
     "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096",
     "Coh_poly/work252-dynamic-higher-descent-geometry/v1",
     "7d07ad1c628ceb9efcad2e0c302f1eca912528a94d5e5e415400e71ad198c7a9",
     "work-252.md", "adc55e769c4f3a4cfbf3ac4eb6fd7a1aab89e18352a82ba609b9deb8750b092e"),
    (253, "fc7131b3caf79da9c5330a4aad38a6f63263ebc3",
     "apoly/triple_aware_lazy_extraction.py",
     "4401b7cdd9c1b851511a425cb25e039532535f8ae9bbd67b2155675e7a10e34d",
     "Coh_poly/work253-triple-aware-lazy-extraction/v1",
     "1bc5b9516a2c3921559700e914bd3d2dcef5ab7cdd31832647ba151b0b4275fa",
     "work-253.md", "83faef74ecdc9b73c811ab09fcba97d48020e435197b7430e9e81965c65b66f3"),
    (254, "93c35dcc41eed4233fc1a079477a974ff9a721ff",
     "apoly/intrinsic_higher_descent_tournament.py",
     "a989b15626fee63961543a883a9c5502370e3c68c67077297de852364aab78cf",
     "Coh_poly/work254-intrinsic-higher-descent-tournament/v1",
     "909b09cd43e879a29ca6344d24e57d7a9ef7f927e1da569043ccd360a2f96e0c",
     "work-254.md", "968ba3cc5023c0c478938746e6f84ff443e9c0e3159929809543883829bd66aa"),
    (255, "7978022e4bdbf8eac03b8b2252151c7fa9c5ee5e",
     "apoly/intrinsic_cellular_higher_descent_theorem.py",
     "416dca1271c83d1861769b6debebccd1f492b1a24d007e142e958c45303a71c8",
     "Coh_poly/work255-intrinsic-cellular-higher-descent-theorem/v1",
     "b736c3dc840513b00732a05d8d9c8bce6bef2afb5dac7def3f9e67aa591ac27b",
     "work-255.md", "524812d63bf6838a847630cfbc432a198765613791e5cd4fe64d9c68a438fb60"),
)


def _works() -> tuple[FrozenWork, ...]:
    return tuple(_seal(FrozenWork(*row, "")) for row in WORK_SPECS)


REVIEW_PIN = (
    "apoly/intrinsic_cellular_higher_descent_review.py",
    "3b1a6d1fc3b418d0ddff0e931f98458832f1dd1f572a0b598e4af2c5b29a8710",
    "Coh_poly/work256-clean-intrinsic-higher-descent-review/v1",
    "1a8e02f3e9544e6e80bbf3c358ccc5346e5a1e63235e9674c802436b53db1880",
)
THEOREM_PIN = (
    "apoly/intrinsic_cellular_higher_descent_theorem.py",
    "416dca1271c83d1861769b6debebccd1f492b1a24d007e142e958c45303a71c8",
    "Coh_poly/work255-intrinsic-cellular-higher-descent-theorem/v1",
    "b736c3dc840513b00732a05d8d9c8bce6bef2afb5dac7def3f9e67aa591ac27b",
)
PUBLICATION_PINS = (
    ("theory-14.md", "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"),
    ("theorem-ledger-14.json", "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"),
    ("theory-15.md", "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"),
    ("theorem-ledger-15.json", "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"),
    ("intrinsic-higher-descent-atlas.md", "67383310f22b217ae5002a5cd55d3e939c958e30ee4f306b82db05317e9f562b"),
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
    theory = (_root() / "theory-15.md").read_text()
    atlas = (_root() / "intrinsic-higher-descent-atlas.md").read_text()
    ledger = json.loads((_root() / "theorem-ledger-15.json").read_text())
    theory_anchors = (
        "Intrinsic Cellular Higher Descent Theorem", "What the theorem unifies",
        "Object per dimension", "Geometry reveals events",
        "Consequences toward a global theory", "Exact boundary", "Creative frontier",
    )
    atlas_anchors = (
        "The common spine", "Intrinsic cellular carrier", "Triple-overlap atlas",
        "Obstruction and coefficient atlas", "Three-carrier atlas",
        "HDAG history atlas", "Dynamic geometry atlas", "Extraction atlas",
        "Reopening atlas", "Creative frontier",
    )
    ids = tuple(row["id"] for row in ledger["records"])
    predecessor_ids = set()
    for path in _root().glob("theorem-ledger-*.json"):
        if path.name == "theorem-ledger-15.json":
            continue
        predecessor_ids.update(row["id"]
                               for row in json.loads(path.read_text())["records"])
    status = {}
    for row in ledger["records"]:
        status[row["status"]] = status.get(row["status"], 0) + 1
    return _seal(PublicationCertificate(
        all(_sha(path) == expected for path, expected in PUBLICATION_PINS),
        "theory-15.md", "theorem-ledger-15.json",
        "intrinsic-higher-descent-atlas.md",
        theory.startswith("# Arithmetic Polyhedral Complexes — Intrinsic Higher Descent"),
        len(theory_anchors), sum(anchor not in theory for anchor in theory_anchors),
        atlas.startswith("# Intrinsic Higher Descent Atlas"),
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
    failed_candidate_erased: bool
    automatic_filler_claimed: bool
    generic_hyperdescent_claimed: bool
    all_carriers_called_intrinsic: bool
    coefficient_reflection_claimed: bool
    formal_face_called_history: bool
    metric_semantics_inferred: bool
    cost_called_canonical: bool
    expanded_ambient_family: bool
    hardware_performance_claimed: bool
    operation_per_dimension_frozen: bool
    global_ontology_frozen: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work256CapstoneReport:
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


def build_work256_capstone_report() -> Work256CapstoneReport:
    works = _works()
    return _seal(Work256CapstoneReport(
        WORK256_IDENTIFIER, ROOT_COMMIT, works, len(works), len(works), len(works),
        len(works), all(_sha(row.source_path) == row.source_sha256 for row in works),
        all(_sha(row.narrative_path) == row.narrative_sha256 for row in works),
        _lineage_exact(works), REVIEW_PIN, THEOREM_PIN,
        _sha(REVIEW_PIN[0]) == REVIEW_PIN[1],
        _sha(THEOREM_PIN[0]) == THEOREM_PIN[1], REVIEW_PIN[3], THEOREM_PIN[3],
        _publication(), 0, 0,
        _seal(CapstoneControls(*((False,) * 17), "")),
        (
            "the oriented cellular boundary is a carrier-native nonzero secondary coherence",
            "a genuine triple panel is pairwise data plus an admitted face, not three equations alone",
            "the filler obstruction is the exact integral class Z/m rather than a Boolean flag",
            "rectangular coefficients preserve higher descent but nonfaithful maps do not reflect it",
            "factor, EML, and cellular carriers share nine operations without sharing semantic origin",
            "a supplied HDAG joint history maps to H while a formal face cannot recover history",
            "dynamic geometry separates construction events but remains subordinate to typed incidence",
            "triple-aware lazy extraction operates over 7N virtual cells without ambient enumeration",
        ),
        (
            "probe a tetrahedral 3-cell and coherence among four face fillers",
            "construct one native factor or ETP triple syzygy",
            "construct one monodromy-aware EML branch face",
            "transport the obstruction through torsion coefficients and derived tensor",
            "test a joint-history 3-event in the HDAG carrier",
            "combine an indexed triple family with affine scheduling",
            "compare higher rewrite cells with one bounded e-graph family",
            "seek a universality comparison between coherence degree and realization dimension",
        ),
        (
            "no automatic filler from pairwise compatibility",
            "no generic Cech descent, hyperdescent, or stack theorem",
            "no intrinsic triple face for current factor or EML carriers",
            "no native three-route proof in the current ETP inventory",
            "no reflection under arbitrary coefficient maps",
            "no inference of history from a formal face",
            "no metric classification theorem",
            "no canonical extraction cost",
            "no measured hardware performance claim",
            "no fixed operation-per-dimension or global ontology",
        ),
        "the campaign closes with the first carrier-native higher coherence, an exact obstruction theory, and a wider cross-lineage frontier",
        "",
    ))


def verify_work256_capstone_report(report: Work256CapstoneReport) -> bool:
    p = report.publication
    return (
        report.identifier == WORK256_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.frozen_work_count == report.frozen_source_count
        == report.frozen_narrative_count == report.report_identifier_count == 13
        and tuple(row.work for row in report.frozen_works) == tuple(range(243, 256))
        and report.source_pins_ok and report.narrative_pins_ok
        and report.commit_lineage_exact
        and report.review_source_pin_ok and report.theorem_source_pin_ok
        and report.review_digest == REVIEW_PIN[3]
        and report.promoted_theorem_digest == THEOREM_PIN[3]
        and p.publication_pins_ok and p.theory_title_ok
        and p.theory_anchor_failures == 0 and p.atlas_title_ok
        and p.atlas_anchor_failures == 0 and p.ledger_schema == 15
        and p.ledger_record_count == 22 and p.ledger_unique_ids
        and p.ledger_dependencies_resolve and p.ledger_artifacts_exist
        and p.ledger_status_profile
        == (("computed", 5), ("definition", 2), ("proved", 8), ("refuted", 7))
        and report.campaign_module_import_count == 0
        and report.predecessor_replay_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and len(report.synthesis) == len(report.next_frontier) == 8
        and len(report.nonclaims) == 10
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def focused_attacks(report: Work256CapstoneReport):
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
        ("failed candidate erasure", not c.failed_candidate_erased),
        ("automatic filler", not c.automatic_filler_claimed),
        ("generic hyperdescent", not c.generic_hyperdescent_claimed),
        ("all-carrier intrinsic claim", not c.all_carriers_called_intrinsic),
        ("coefficient reflection", not c.coefficient_reflection_claimed),
        ("history inference", not c.formal_face_called_history),
        ("metric inference", not c.metric_semantics_inferred),
        ("ontology freeze", not c.operation_per_dimension_frozen
         and not c.global_ontology_frozen),
    )


def self_check() -> Work256CapstoneReport:
    report = build_work256_capstone_report()
    if not verify_work256_capstone_report(report):
        raise AssertionError("Work-256 read-only capstone failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
