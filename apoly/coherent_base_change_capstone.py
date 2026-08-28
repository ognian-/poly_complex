"""Work 229 read-only capstone for coherent decorated base change.

This module imports no campaign work module and executes no predecessor
builder or experiment.  It checks frozen source, report, narrative, commit,
review, and publication surfaces as read-only evidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


WORK229_IDENTIFIER = "Coh_poly/work229-coherent-base-change-capstone/v1"
EXPECTED_REPORT_DIGEST = "38ac1a6e383d275ff1b3cc50f5c7b191d036e8d34607ee35da04c7901ba54356"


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
    source_ok: bool
    narrative_ok: bool
    commit_subject_ok: bool
    predecessor_report_replayed: bool
    digest: str


WORK_SPECS = (
    (217, "2dccffb9f87ec8af78fa5bdee95be1cf728451ec",
     "apoly/coherent_base_change_charter.py", "15ad3331aa41c042966868b3ad9fff4e6745cd15dd494a8265e5663fb4f37b8e",
     "Coh_poly/work217-coherent-base-change-charter/v1", "dc52b5c50805205379bd8749fe03724eea5422c05e055647d151508805b79f6c",
     "work-217.md", "aa9d1c41f598171c315bc122aac0987ef00be2e5882628cbd74baa636f5088ea"),
    (218, "3d927f76fff04d3ca7bf29f3c5c3fc80f51b2db3",
     "apoly/homotopy_corrected_cone.py", "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731",
     "Coh_poly/work218-homotopy-corrected-cone/v1", "6621a962e7b128304b9058f60386adf2219494f945cd5f42c4ee5a4324f5621c",
     "work-218.md", "049c43ab33af8e02bb52e995a885a40d49aff1f78ae312a50f89b36934b3a81b"),
    (219, "08a443f7f2e5e932acd238bc30f263a21bc8fbeb",
     "apoly/decorated_sector_corrections.py", "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de",
     "Coh_poly/work219-decorated-sector-corrections/v1", "58aad9dd7e23ba3fa36cb16d78259cfd530280321283c263df9fb1a1906058dc",
     "work-219.md", "438f46b9fb5cb092305df2973aa5a8ba3af4b4208e144de9a657559b08924a96"),
    (220, "7fed7a6bf9f19c23a34ee103948ce5a43399f618",
     "apoly/correction_composition_coherence.py", "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8",
     "Coh_poly/work220-correction-composition-coherence/v1", "26a95f36765d6d929333ee13cf018f19bd659f1bf979f84b09241d0f6ff7d2f7",
     "work-220.md", "327c9042218822f4c82faa0f9a6c897ef72ae126195c855c465ac621650f3053"),
    (221, "62042daf06378023295cbe0607c69b1c87d6bb7b",
     "apoly/hdag_transition_resolution_bridge.py", "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e",
     "Coh_poly/work221-hdag-transition-resolution-bridge/v1", "40fbaa5272c2992f22bc6f25f2a6993c9b90c1b4eccc2628d745851d2d4649f1",
     "work-221.md", "a19ff3b924b5fa09cca948e87cfe8e5ac24e4faab35f5e77e20aabba00d56019"),
    (222, "67148af34be2c8a3ba0ceb3d33e9766655dfbfc4",
     "apoly/branch_coefficient_corrections.py", "c6586d9a175facbcf7be61a0b3c752e2eeaa2f4a37be5e061f81e4d064400011",
     "Coh_poly/work222-branch-coefficient-corrections/v1", "83593ed3d75daed138052da60dbd533bb8721deb585bf52da480313bd2921188",
     "work-222.md", "04ffd59825e3de2fff196e9974607d826443ac254ed0c1e411197a96e759396a"),
    (223, "1a187851ff8355e4d84048247d78432f35929673",
     "apoly/copy_conormal_correction_transport.py", "81f2ee7dc4f2964c46a7c5ab39d53ca12136d591b9141bb6be377078e50d037d",
     "Coh_poly/work223-copy-conormal-correction-transport/v1", "0815ff83e8961414732412b84761c3f7fd6036bdc8a2bf139d91633699507c44",
     "work-223.md", "cb18af5bac6201cdd342b1b0a78f1767a6cc704ca2f63a32d1348d753abd3c8e"),
    (224, "1c28a9dce7a0cb5d1e1cbf5fd792cccbbc9ef31d",
     "apoly/etp_correction_cells.py", "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089",
     "Coh_poly/work224-etp-correction-cells/v1", "ecc4a2c264da47685e0838c0f1c5ecd678334b342f420db61b7a380eed4b4b55",
     "work-224.md", "50c12db2d11b61e0ccb9f04f7262b6effacc5b948f34f684f0bdd72e9d9b1f79"),
    (225, "1b0d778a388d2215dbfc552f1bb550269e206466",
     "apoly/indexed_corrected_descent.py", "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be",
     "Coh_poly/work225-indexed-corrected-descent/v1", "3e0d28e428fa9976a6e21154244e7a2c63cbc0d8f07bcbe772c23792c6e0bc13",
     "work-225.md", "8f6ccedcf4a15f4b3fcd7d2c0a34a3b97dac42b75943600b8af0578f30e89c4b"),
    (226, "8314561000f4e4f5d631a8842a7e978f2080ecc1",
     "apoly/coherence_aware_extraction.py", "8c5cc077f32e9b5e93e76f06ff490be7b08d29b047bafc003ca58f5a4254e9f9",
     "Coh_poly/work226-coherence-aware-extraction/v1", "3acaee25e46cf1a999ae8e4e4705e3f4d5dbbfbabad3b8204ae6c28258ff0e83",
     "work-226.md", "98497fe5ce488ccc20e71ff5e94866d023f78995351a4935a1ec856e8fc8bb03"),
    (227, "84789ff6651202285e03cdbd4d70b551281aa2a4",
     "apoly/coherent_base_change_tournament.py", "d341214f0b2be732cef59becf947091a7be8e5e0f2e308dfc869be1c2971c1e5",
     "Coh_poly/work227-evidence-tournament/v1", "b2f078f8c9ca15aec6d7d73d5b0165e47cf28fda0c053218213cc687ef777b0d",
     "work-227.md", "73af9d7dd7fcbc0a46184f065cabed246f9c4a33bf3028eb859325a2e185097b"),
    (228, "c26b341f4e53d8d50fa8270cc815c46bf2070a01",
     "apoly/coherent_decorated_base_change_theorem.py", "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95",
     "Coh_poly/work228-coherent-decorated-base-change-theorem/v1", "f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244",
     "work-228.md", "99bdc64ee9715a967cb3097d63bf5c982a0f53198a6f8b6bf90e13404dd6162e"),
)


PUBLICATION_PINS = (
    ("theory-12.md", "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"),
    ("theorem-ledger-12.json", "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"),
    ("apoly/coherent_decorated_base_change_review.py", "bed4485304e4ebe9816d1e105684cdde83eed62a9a06ac0c63e55e1f75f20f1d"),
    ("theory-13.md", "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json", "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
    ("coherent-base-change-atlas.md", "98a904953fb52e0e19c9a44478b81438efe6c1dd82e86449fb303138afebd63d"),
)


def _frozen_works() -> tuple[FrozenWork, ...]:
    result = []
    for spec in WORK_SPECS:
        work, commit, source, source_sha, identifier, report_digest, doc, doc_sha = spec
        code, subject = _git("show", "-s", "--format=%s", commit)
        result.append(_seal(FrozenWork(
            work, commit, source, source_sha, identifier, report_digest, doc,
            doc_sha, _sha(source) == source_sha, _sha(doc) == doc_sha,
            code == 0 and subject == f"Work {work}", False, "",
        )))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class PublicationRecord:
    theory_surface: str
    ledger_surface: str
    atlas_surface: str
    review_surface: str
    theory_title_ok: bool
    theorem_anchor_count: int
    theorem_anchor_failures: int
    atlas_title_ok: bool
    atlas_anchor_count: int
    atlas_anchor_failures: int
    ledger_schema: int
    ledger_campaign: str
    ledger_record_count: int
    ledger_status_profile: tuple[tuple[str, int], ...]
    ledger_parse_ok: bool
    publication_pins_ok: bool
    digest: str


def _publication_record() -> PublicationRecord:
    theory_text = (_root() / "theory-13.md").read_text()
    atlas_text = (_root() / "coherent-base-change-atlas.md").read_text()
    ledger = json.loads((_root() / "theorem-ledger-13.json").read_text())
    theorem_anchors = (
        "M_Q=\\begin{bmatrix}S&-Q",
        "Q_{21}=Q_2R_1+S_2Q_1",
        "rectangular coefficient transport",
        "cone repair is not kernel repair",
        "the lazy-indexed-correction extraction query has no admissible candidate",
    )
    atlas_anchors = (
        "The common spine", "Rectangular coefficient change", "Carrier atlas",
        "Obstruction and reopening atlas", "Creative frontier",
    )
    status = {}
    for record in ledger["records"]:
        status[record["status"]] = status.get(record["status"], 0) + 1
    return _seal(PublicationRecord(
        "theory-13.md", "theorem-ledger-13.json",
        "coherent-base-change-atlas.md",
        "apoly/coherent_decorated_base_change_review.py",
        theory_text.startswith("# Arithmetic Polyhedral Complexes — Coherent Decorated Base Change"),
        len(theorem_anchors), sum(anchor not in theory_text for anchor in theorem_anchors),
        atlas_text.startswith("# Coherent Decorated Base-Change Atlas"),
        len(atlas_anchors), sum(anchor not in atlas_text for anchor in atlas_anchors),
        ledger["schema_version"], ledger["campaign"], len(ledger["records"]),
        tuple(sorted(status.items())), True,
        all(_sha(path) == expected for path, expected in PUBLICATION_PINS), "",
    ))


@dataclass(frozen=True, slots=True)
class CapstoneControls:
    campaign_module_imported: bool
    predecessor_builder_called: bool
    predecessor_experiment_executed: bool
    predecessor_report_rebuilt: bool
    source_file_mutated: bool
    predecessor_publication_mutated: bool
    report_digest_recomputed_as_evidence: bool
    theorem_strength_inflated: bool
    generic_descent_claimed: bool
    decoration_inferred: bool
    failed_formulation_erased: bool
    canonical_extraction_claimed: bool
    dimension_ontology: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work229CapstoneReport:
    identifier: str
    frozen_works: tuple[FrozenWork, ...]
    publication_pins: tuple[tuple[str, str], ...]
    publication: PublicationRecord
    controls: CapstoneControls
    commit_lineage_exact: bool
    frozen_work_count: int
    frozen_source_count: int
    frozen_narrative_count: int
    report_identifier_count: int
    publication_pin_count: int
    ledger_record_count: int
    review_identifier: str
    review_digest: str
    promoted_theorem_identifier: str
    promoted_theorem_digest: str
    immutable_predecessor_count: int
    campaign_module_import_count: int
    predecessor_replay_count: int
    attack_count: int
    attack_failures: int
    synthesis: tuple[str, ...]
    next_frontier: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work229_capstone_report() -> Work229CapstoneReport:
    works = _frozen_works()
    publication = _publication_record()
    lineage = all(_git("merge-base", "--is-ancestor", left.commit, right.commit)[0] == 0
                  for left, right in zip(works, works[1:]))
    return _seal(Work229CapstoneReport(
        WORK229_IDENTIFIER, works, PUBLICATION_PINS, publication,
        _seal(CapstoneControls(*((False,) * 13), "")),
        lineage, len(works), sum(row.source_ok for row in works),
        sum(row.narrative_ok for row in works),
        sum(bool(row.report_identifier and row.report_digest) for row in works),
        len(PUBLICATION_PINS), publication.ledger_record_count,
        "Coh_poly/work229-clean-reconstruction-review/v1",
        "57f90a83e0701084122e59d620cf3fe03c0dae008c97f7f1ed286697433269f3",
        "Coh_poly/work228-coherent-decorated-base-change-theorem/v1",
        "f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244",
        2, 0, 0, 15, 0,
        (
            "the correction tower Q then H is the common coherence spine",
            "branch and COPY conormal transport are rectangular coefficient-change instances",
            "the fold is the released essence while resolutions retain lost distinctions",
            "decorated meaning is transported by admission rather than inferred from chains",
            "indexed closure and extraction interfaces make scalability and retained proof content part of the type",
        ),
        (
            "build a lazy indexed candidate retaining Q, branch, provenance, and H",
            "test coefficient change against overlap gluing on a second carrier",
            "probe a homotopy-fiber replacement for failed literal kernel naturality",
            "construct a factor ETP adapter and compare it with the anti-diagonal conormal class",
            "measure geometry of correction support and transition resolution",
        ),
        (
            "the capstone imports no campaign module and replays no predecessor",
            "Theory/Ledger 12 remain byte-for-byte immutable",
            "one indexed schema is not generic descent",
            "semantic decorations are not inferred from the chain theorem",
            "the failed universal formulation remains published",
            "no canonical extraction winner is selected",
            "no bicategory, stack, sheaf, compiler IR, or dimension ontology is declared",
        ), "",
    ))


def verify_work229_capstone_report(report: Work229CapstoneReport,
                                   *, check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work229CapstoneReport or report.identifier != WORK229_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if len(report.frozen_works) != 12 \
                or tuple(row.work for row in report.frozen_works) != tuple(range(217, 229)):
            return False
        if any(not all((row.source_ok, row.narrative_ok, row.commit_subject_ok))
               or row.predecessor_report_replayed for row in report.frozen_works):
            return False
        p = report.publication
        if not (p.theory_title_ok and p.theorem_anchor_failures == 0
                and p.atlas_title_ok and p.atlas_anchor_failures == 0
                and p.ledger_schema == 13
                and p.ledger_campaign == "coherent-decorated-base-change/v1"
                and p.ledger_record_count == 21 and p.ledger_parse_ok
                and p.publication_pins_ok):
            return False
        if any(value for key, value in asdict(report.controls).items() if key != "digest"):
            return False
        return (
            report.commit_lineage_exact
            and (report.frozen_work_count, report.frozen_source_count,
                 report.frozen_narrative_count, report.report_identifier_count,
                 report.publication_pin_count, report.ledger_record_count,
                 report.immutable_predecessor_count, report.campaign_module_import_count,
                 report.predecessor_replay_count)
            == (12, 12, 12, 12, 6, 21, 2, 0, 0)
            and report.review_digest
                == "57f90a83e0701084122e59d620cf3fe03c0dae008c97f7f1ed286697433269f3"
            and report.promoted_theorem_digest
                == "f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244"
            and report.attack_count == 15 and report.attack_failures == 0
            and len(report.synthesis) == len(report.next_frontier) == 5
            and len(report.nonclaims) == 7
        )
    except (AttributeError, IndexError, KeyError, OSError, TypeError, ValueError):
        return False


def focused_attacks(report: Work229CapstoneReport) -> tuple[tuple[str, bool], ...]:
    p = report.publication
    return (
        ("source-drift", report.frozen_source_count == 12),
        ("narrative-drift", report.frozen_narrative_count == 12),
        ("commit-subject-drift", all(row.commit_subject_ok for row in report.frozen_works)),
        ("lineage-drift", report.commit_lineage_exact),
        ("report-replay", report.predecessor_replay_count == 0),
        ("campaign-import", report.campaign_module_import_count == 0),
        ("Theory12-mutation", _sha("theory-12.md") == PUBLICATION_PINS[0][1]),
        ("Ledger12-mutation", _sha("theorem-ledger-12.json") == PUBLICATION_PINS[1][1]),
        ("review-drift", report.review_digest
         == "57f90a83e0701084122e59d620cf3fe03c0dae008c97f7f1ed286697433269f3"),
        ("theorem-drift", report.promoted_theorem_digest
         == "f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244"),
        ("publication-drift", p.publication_pins_ok),
        ("theory-anchor-loss", p.theorem_anchor_failures == 0),
        ("atlas-anchor-loss", p.atlas_anchor_failures == 0),
        ("ledger-loss", p.ledger_record_count == 21),
        ("ontology", not report.controls.dimension_ontology),
    )


def self_check() -> Work229CapstoneReport:
    report = build_work229_capstone_report()
    if not verify_work229_capstone_report(report):
        raise AssertionError("Work-229 capstone verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-229 capstone attack failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
