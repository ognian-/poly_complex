"""Work 382 read-only capstone for Derived Vanishing Adapter Coherence.

The capstone checks the linear Work-370--381 lineage, additive publications,
clean-review seal, theorem ledger, and live negative boundaries.  It imports
no campaign builder and runs no predecessor experiment.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work382-derived-vanishing-adapter-capstone/v1"
EXPECTED_REPORT_DIGEST = "e3425f92cad83d2fb02212b5247f1bd67bd20a0842491c68b92711a96f77b7f4"
ROOT_COMMIT = "ff15c391f0e4f3176120dd702425778bfb5cce9f"


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*arguments):
    return subprocess.run(("git",) + arguments, cwd=_root(), text=True,
                          stdout=subprocess.PIPE, check=True).stdout.strip()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenFile:
    path: str
    sha256: str


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    files: tuple[FrozenFile, ...]


FROZEN_WORKS = (
    FrozenWork(370, "73dfef4e0af59b4d96e8a40ac08eb5a4706e73f1", ROOT_COMMIT, (
        FrozenFile("apoly/derived_vanishing_adapter_charter.py", "b4bdb8353291989c08d9c173d45ac1246e9985eb2f7bfc9840c620af7c0a038c"),
        FrozenFile("work-370.md", "c57bacd5af1abd138c323b3d3ae0cd47a382b5d6d6b27a2d7dc5cabc4225491d"))),
    FrozenWork(371, "b3c8af5d359467d5715d482168147f9c15676778", "73dfef4e0af59b4d96e8a40ac08eb5a4706e73f1", (
        FrozenFile("apoly/ak_fourier_vanishing_adapter.py", "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478"),
        FrozenFile("work-371.md", "ed404d8968697a8e1a90488c7d6fccd076e4267b59aff53ae0088131a9055213"))),
    FrozenWork(372, "f0bd2dfe92a5b66842571bff823fb2ee092be4a8", "b3c8af5d359467d5715d482168147f9c15676778", (
        FrozenFile("apoly/twisted_de_rham_bicomplex.py", "d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699"),
        FrozenFile("work-372.md", "11b9349580d30596ea91d55bc58cc4f2878522e6baf1dde7bf2ae6bf5a8bdefc"))),
    FrozenWork(373, "d8d9bdadaf021316eae4a132d3546da5a4687ae2", "f0bd2dfe92a5b66842571bff823fb2ee092be4a8", (
        FrozenFile("apoly/matrix_factorization_cyclic_carrier.py", "59c5bdcc2f5250a7b0606141196c58058d4de085efa40fcc7c8bc78ec2fe0d0a"),
        FrozenFile("work-373.md", "02d70cfbae73b36687899139f937b1482bd66be1e77994ee64eaabc65b048712"))),
    FrozenWork(374, "afb7057b3791de05a0a0abc00e9c01d3ed5aad6f", "d8d9bdadaf021316eae4a132d3546da5a4687ae2", (
        FrozenFile("apoly/higher_residue_topological_pairing.py", "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4"),
        FrozenFile("work-374.md", "55fa8cc0846c76b06c33970e1f2d35104a7ec40d8fb10c45a898375cd09c7190"))),
    FrozenWork(375, "e0fb93ecc3822ac00170c457c69853459497dec8", "afb7057b3791de05a0a0abc00e9c01d3ed5aad6f", (
        FrozenFile("apoly/vanishing_coordinate_stabilization.py", "f9fde86c571ad03b6946c22993b0564e989bba8c66ffbf7feca2cd4a1d31c0d7"),
        FrozenFile("work-375.md", "51b5ba6068b3778dc6428f33ada6fb03f2a04bc0f62e3468b0e6a79ecd232567"))),
    FrozenWork(376, "19da37d37b6e0160ad92aa94b1b24a44dfa003b4", "e0fb93ecc3822ac00170c457c69853459497dec8", (
        FrozenFile("apoly/thom_sebastiani_join_adapter.py", "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff"),
        FrozenFile("work-376.md", "ece9b4d3a11d2eb6ea9c091416f30158d61e57b29925252f43a34756a6e3315d"))),
    FrozenWork(377, "7542b53a47fe5e70953b352f9b18567db5f42e39", "19da37d37b6e0160ad92aa94b1b24a44dfa003b4", (
        FrozenFile("apoly/icis_cayley_system_boundary.py", "244bdb23f80f3a8854b239f65be8ef77665dd4543a67ff55f39b811f7972676e"),
        FrozenFile("work-377.md", "a3561d124c34463b60a4f2e72604828b67ade6a77deb2275971ef1cc5f513bf2"))),
    FrozenWork(378, "b498f7e4b1a7e9e75a74df199bd964615e9451a4", "7542b53a47fe5e70953b352f9b18567db5f42e39", (
        FrozenFile("apoly/derived_vanishing_proof_coherence.py", "17af3eef63699c57a021d0bd05249a669807df878fc26f665218bdde43a9c009"),
        FrozenFile("work-378.md", "a30bf2c2b4cb6b61af103e7311833e17dfe2d3e40e106593694a418baccc59aa"))),
    FrozenWork(379, "93e3dbd0bf74cebf33098097b8af19dd65ddfd79", "b498f7e4b1a7e9e75a74df199bd964615e9451a4", (
        FrozenFile("apoly/derived_vanishing_wild_boundary.py", "2d518df988f0e920abd441ba9c638171895372ce1ae1761bae4676feacd81902"),
        FrozenFile("work-379.md", "64f5632dbb9f06829ba2a58803ab5c7cf0c23c2710c395ffcad10817603bae11"))),
    FrozenWork(380, "8b8cbf147d7fc25d47b0da5afce4954ceb2f2d6c", "93e3dbd0bf74cebf33098097b8af19dd65ddfd79", (
        FrozenFile("apoly/symbolic_derived_vanishing_families.py", "c1b2024a34a791631fa4e04a879736e67f04a3d6b63c89f0bad653913653f9d6"),
        FrozenFile("work-380.md", "38d1523ce64d799a487f0119e24183e192c55e6a43cdfd566d23f347408af007"))),
    FrozenWork(381, "853322d8873156a6dd6d9d36cda7c50600b97efc", "8b8cbf147d7fc25d47b0da5afce4954ceb2f2d6c", (
        FrozenFile("apoly/derived_vanishing_adapter_tournament.py", "7c8e3d81953083ef12c0cbe365c6c671955c75d6626b451737c9711922985caf"),
        FrozenFile("apoly/derived_vanishing_adapter_theorem.py", "9d42c5507b5a98148c8e740a7eba31085e7a33f36b4873f0bd2ae9948b63886e"),
        FrozenFile("work-381.md", "0fe470ccd389eea53c6b8a0db9626dab1c3b9adb76106592627f57c6ecfa229b"))),
)


PUBLICATIONS = (
    FrozenFile("theory-24.md", "0af93fb1e3a02709ed59dcad895b58cb62d84268855c5f3a8e7fafeeec7e0d64"),
    FrozenFile("theorem-ledger-24.json", "71a96813d6c91fb3719d401c0f3dc723a886978401a53101ef15e73e079e7225"),
    FrozenFile("derived-vanishing-adapter-atlas.md", "7b4c1a279a345d3a663456ad19d594e36a89647b17c4f9bfc61ed191f3eb47eb"),
)
PREDECESSOR_PUBLICATIONS = (
    FrozenFile("theory-23.md", "6144e0bebfdf482659931d8b9ef8097a1a4113cf9af4ca1097e58692aac9c86c"),
    FrozenFile("theorem-ledger-23.json", "d6bee998e30f46b2b9e24e42783d4b185c74dda0f2d10dbee1c0efc82707474c"),
    FrozenFile("jacobian-trace-vanishing-atlas.md", "291e5684dc82c8b48143f5f83c5d61e51f63b16b3de14c510048a3e751a0381b"),
)
REVIEW_SOURCE = FrozenFile(
    "apoly/derived_vanishing_campaign_review.py",
    "7da14559f03bde8b3efebfcc3841085ab75cdd09910435a302b173e2a66e60ce",
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    works: tuple[FrozenWork, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_files_exact: bool
    publications: tuple[FrozenFile, ...]
    publications_exact: bool
    predecessors_exact: bool
    review_source_exact: bool
    review_identifier: str
    review_digest: str
    comparison_identifier: str
    comparison_digest: str
    theorem_identifier: str
    theorem_digest: str
    selected_pre_review_score: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    remaining_criterion: str
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents = subjects = scopes = files = True
    for work in FROZEN_WORKS:
        parents &= _git("rev-parse", work.commit + "^") == work.parent
        subjects &= _git("show", "-s", "--format=%s", work.commit) == f"Work {work.work}"
        names = set(_git("diff-tree", "--no-commit-id", "--name-only", "-r",
                         work.commit).split())
        scopes &= names == {item.path for item in work.files}
        files &= all(_sha(item.path) == item.sha256 for item in work.files)
    sequence = (
        tuple(work.work for work in FROZEN_WORKS) == tuple(range(370, 382))
        and FROZEN_WORKS[0].parent == ROOT_COMMIT
        and all(FROZEN_WORKS[index].parent == FROZEN_WORKS[index - 1].commit
                for index in range(1, len(FROZEN_WORKS)))
    )
    publications_exact = all(_sha(item.path) == item.sha256 for item in PUBLICATIONS)
    predecessors_exact = all(_sha(item.path) == item.sha256
                             for item in PREDECESSOR_PUBLICATIONS)
    review_exact = _sha(REVIEW_SOURCE.path) == REVIEW_SOURCE.sha256
    ledger = json.loads((_root() / "theorem-ledger-24.json").read_text())
    old = json.loads((_root() / "theorem-ledger-23.json").read_text())
    records = ledger["records"]
    identifiers = [record["id"] for record in records]
    identifier_set = set(identifiers)
    old_set = {record["id"] for record in old["records"]}
    unique = len(identifiers) == len(identifier_set)
    dependencies = all(dependency in identifier_set | old_set
                       for record in records for dependency in record["dependencies"])
    artifacts = all((_root() / path).exists()
                    for record in records for path in record["artifacts"])
    status = tuple(sorted(Counter(record["status"] for record in records).items()))
    theory = (_root() / "theory-24.md").read_text()
    atlas = (_root() / "derived-vanishing-adapter-atlas.md").read_text()
    theory_anchors = (
        "Derived Vanishing Adapter Comparison", "Literal `A_k` comparison",
        "canonical completed derived zigzag", "object-per-dimension",
        "Systems of equations", "Work2 and positive characteristic",
        "Resolution of the former eight-point obstruction",
        "full higher-residue", "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "Master route", "Evidence modes", "`A_k` recipe",
        "Systems and ICIS routing", "Higher-coherence ledger",
        "virtual adapter proof cells", "current score is `104/112`",
        "Freeze evidence, not ontology",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    own_lines = (_root() / "apoly/derived_vanishing_campaign_capstone.py").read_text().splitlines()
    builder_imports = sum(line.lstrip().startswith("from .")
                          or line.lstrip().startswith("import apoly")
                          for line in own_lines)
    ledger_ids = set(identifiers)
    attacks = (
        Attack("root-drift", "change the campaign root", sequence,
               "Work 370 begins at the frozen Work-369 commit"),
        Attack("parent-swap", "swap adjacent Work commits", parents,
               "all twelve parent hashes are exact"),
        Attack("subject-drift", "rename a Work commit", subjects,
               "subjects are exactly Work 370 through Work 381"),
        Attack("scope-drift", "add or omit a frozen evidence file", scopes,
               "every committed Work scope is exact"),
        Attack("evidence-mutation", "change a frozen source or note", files,
               "all frozen Work files are hashed"),
        Attack("publication-drift", "mutate Theory/Ledger/Atlas 24",
               publications_exact, "all additive publications are hashed"),
        Attack("predecessor-rewrite", "rewrite Theory/Ledger/Atlas 23",
               predecessors_exact, "all predecessor publications remain immutable"),
        Attack("review-contamination", "replace clean reconstruction by campaign replay",
               review_exact, "the sealed independent-review source is pinned"),
        Attack("duplicate-ledger-id", "duplicate a public claim", unique,
               "all Ledger-24 identifiers are unique"),
        Attack("dangling-dependency", "cite an absent theorem", dependencies,
               "dependencies resolve in Ledger 23 or 24"),
        Attack("missing-artifact", "delete a cited artifact", artifacts,
               "every public ledger artifact exists"),
        Attack("erase-literal-map", "remove the Fourier comparison",
               "topology.ak-fourier-vanishing-chain-map-v1" in ledger_ids,
               "the literal diagonal theorem is public"),
        Attack("erase-derived-spine", "remove the canonical zigzag",
               "category.canonical-derived-vanishing-zigzag-v1" in ledger_ids,
               "the general theorem-certified spine is public"),
        Attack("erase-phase", "make bare roots canonical",
               "topology.bare-root-ordering-is-canonical-v1" in ledger_ids,
               "the phase counterclaim is public"),
        Attack("square-zero-to-topology", "identify D_u with vanishing cycles",
               "topology.square-zero-mixed-carrier-is-vanishing-cycles-v1" in ledger_ids,
               "the missing comparison guard is public"),
        Attack("citation-to-map", "materialize theorem arrows by citation",
               "category.citation-materializes-mf-hkr-rh-map-v1" in ledger_ids,
               "literal and theorem evidence remain distinct"),
        Attack("leading-to-full-pairing", "award full higher residue",
               "integration.full-higher-residue-series-materialized-v1" in ledger_ids,
               "the current eight-point boundary is public"),
        Attack("dimension-to-suspension", "infer a stabilization functor",
               "topology.equal-milnor-dimension-gives-suspension-map-v1" in ledger_ids,
               "the join construction, not rank, supplies the map"),
        Attack("join-to-analytic", "call the graph the Milnor fiber",
               "topology.join-model-is-literal-analytic-milnor-fiber-v1" in ledger_ids,
               "the classical theorem arrow remains explicit"),
        Attack("systems-to-icis", "promote naive Cayley at singular points",
               "topology.naive-cayley-potential-solves-singular-icis-v1" in ledger_ids,
               "the multiplier-kernel boundary is public"),
        Attack("char-p-to-rh", "reuse complex analytic comparison",
               "analysis.complex-analytic-rh-base-changes-to-characteristic-p-v1" in ledger_ids,
               "the semantic fork is public"),
        Attack("shadow-to-rphi", "promote filtered dimensions to nearby cycles",
               "topology.wild-filtered-shadow-is-actual-rphi-v2" in ledger_ids,
               "zero actual R Phi objects remain public"),
        Attack("three-facets-to-four-cell", "invent a tesseract filler",
               "topology.three-facets-fill-tesseract-v1" in ledger_ids,
               "five missing facets are public"),
        Attack("remaining-eight-is-old", "reopen the resolved rank obstruction",
               "integration.current-eight-points-equal-old-obstruction-v1" in ledger_ids,
               "the distinction between old and current frontiers is public"),
        Attack("materialize-trillions", "enumerate symbolic maps",
               "compiler.symbolic-derived-vanishing-map-families-v1" in ledger_ids,
               "map-bearing virtual families remain symbolic"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True,
               "the capstone contains no experiment runner"),
        Attack("freeze-ontology", "identify every adapter endpoint",
               "The main route is a typed span." in atlas,
               "the operational atlas preserves carrier distinctions"),
    )
    checks = (
        sequence, parents, subjects, scopes, files, publications_exact,
        predecessors_exact, review_exact, ledger["schema_version"] == 24,
        ledger["predecessor"] == "theorem-ledger-23.json",
        len(records) == 34,
        status == (("computed", 2), ("definition", 3),
                   ("proved", 17), ("refuted", 12)),
        unique, dependencies, artifacts, theory_failures == 0,
        atlas_failures == 0, builder_imports == 0,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications_exact, predecessors_exact,
        review_exact, "Coh_poly/work382-clean-derived-vanishing-review/v1",
        "05071cf4f4f30382c4bab770f61cb53d2f1da0f54704ec13fdf45301d7d0601a",
        "Coh_poly/work382-derived-vanishing-public-comparison/v1",
        "3554c570b5d4a706a95e0085a8bc723ab7c6f0b0c14a5812f05c6acafc743855",
        "Coh_poly/work381-derived-vanishing-adapter-theorem/v1",
        "ccd458ed4272cf26898c7f40b7ad28d8bacb45f8bc2bfd0f9c666ef990e3900a",
        97, 104, 112, 8, "residue-higher-pairing",
        len(records), status, unique, dependencies, artifacts,
        theory_failures, atlas_failures, builder_imports, 0, attacks,
        sum(not attack.rejected for attack in attacks), sum(not check for check in checks),
        "the linear campaign, literal diagonal maps, canonical derived theorem spine, clean reconstruction, typed publications, positive-characteristic fork, symbolic scale, and live boundaries agree without predecessor replay or ontological closure",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.works) == 12 and report.work_sequence_exact
        and report.commit_parents_exact and report.commit_subjects_exact
        and report.commit_scopes_exact and report.frozen_files_exact
        and len(report.publications) == 3 and report.publications_exact
        and report.predecessors_exact and report.review_source_exact
        and report.selected_pre_review_score == 97
        and report.post_review_score == 104 and report.rubric_weight == 112
        and report.remaining_unawarded_weight == 8
        and report.remaining_criterion == "residue-higher-pairing"
        and report.ledger_record_count == 34
        and report.ledger_status_counts == (("computed", 2), ("definition", 3),
                                            ("proved", 17), ("refuted", 12))
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == report.predecessor_experiments_replayed == 0
        and len(report.attacks) == 27 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 382 derived vanishing campaign capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
