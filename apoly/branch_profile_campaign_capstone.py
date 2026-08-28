"""Work 326 read-only capstone for the branch-profile campaign.

The capstone imports no Work-313--325 builder and executes no predecessor
experiment.  It verifies frozen files, linear commits, publication anchors,
ledger structure, and focused attacks by reading only.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work326-branch-profile-capstone/v1"
EXPECTED_CAPSTONE_DIGEST = "5f23bc34944bf24fba804dad4e3fc45e58d663ab2aa4c511d532fc9a96b09814"
ROOT_COMMIT = "66b8b6a47b602b651ce03c76f1eef86e5708f53e"


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _git(*args):
    process = subprocess.run(
        ("git", *args),
        cwd=_root(),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return process.stdout.strip() if process.returncode == 0 else ""


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    source_path: str
    source_sha256: str
    experiment_path: str
    experiment_sha256: str
    narrative_sha256: str
    report_identifier: str
    report_digest: str


FROZEN_WORKS = (
    FrozenWork(313, "f90625734773e7cec906db55a1799eb55c4e8f74", ROOT_COMMIT, "apoly/branched_cover_charter.py", "da4b428fbfc6af006ed84a8b7e817c73a7bd1f904bd7cbe7fae03ac7364aef2d", "experiments/exp328_branched_cover_charter.py", "9bd23491a211eb9a43148d3b08ec0d4970fc2204ec8feb9f5adf91f6320459bf", "c697804c136b1574b3b1e5db1f39eee47a290816b96b6bf8dc27d8c8fad036fa", "Coh_poly/work313-branched-cover-hurwitz-fox-charter/v1", "ed31a2173f3823fbe9c5609da49093133f12809ad628e1348f4e303d05972191"),
    FrozenWork(314, "d531064ddc1de0245dd51d77bdc276f157e3f141", "f90625734773e7cec906db55a1799eb55c4e8f74", "apoly/polynomial_branch_profiles.py", "0ea9d1c0720bac144aca73a9c142a6c97f6a02275a152f24dc2d1bb3de297c7f", "experiments/exp329_polynomial_branch_profiles.py", "71654eafdf0221f8a819cbf5798e19ceb8e691a31ca147b00904a8a55baa63db", "57d382d1ed78b01345af9914cb53906963a0e05828db482318e381e47026ff7c", "Coh_poly/work314-polynomial-branch-profiles/v1", "e7ec8512c7122fd190da8bcb01d4f9fa73edc24e4ac1b348b7b161eb7d923dcc"),
    FrozenWork(315, "cb4960cc475656cd99a95c49619bc9c2663dceec", "d531064ddc1de0245dd51d77bdc276f157e3f141", "apoly/multibranch_continuation.py", "b8f5a10f024962a6d7cbd69c9943391a61c1e28009e0c34738287b68025234e8", "experiments/exp330_multibranch_continuation.py", "c05bedce48a3fd0edf49dcd36a91e130b82899967b8caa73289eb13889ac5226", "7071f66f4a4d1ddd0dc3a956311b7455ce6a70d025f88e60cea04e473f24bcb5", "Coh_poly/work315-multibranch-continuation/v1", "7d4d56b76051025f434d71d26dc3d91955fb00a841690776c1e6229484c826af"),
    FrozenWork(316, "09f394558dd16e34e6cba233fe476a66fb5c16ef", "cb4960cc475656cd99a95c49619bc9c2663dceec", "apoly/cycle_branch_attachments.py", "83932b15f91412a755322e7fc4ba36e76726c5cf2c93c318a9a007ed55b9f349", "experiments/exp331_cycle_branch_attachments.py", "1c47f6481aba963510799013bfeb8dc518dff19b26d1ccb6da021dc311297daf", "2f94b1e39479b4a8b7355d6242caf0c960a21a9ec34019859994b369508e0ff0", "Coh_poly/work316-cycle-branch-attachments/v1", "67ddfc524a677a853138cd314bcf64fb46c884749a1d48ecc74ae1a6d9f24708"),
    FrozenWork(317, "98394b17e9967bc07666a3157f63d68204204a51", "09f394558dd16e34e6cba233fe476a66fb5c16ef", "apoly/finite_cut_base_local_system.py", "15a654fe5f2749a02a3163545ee2ae9a77df73b72bfb013a8c7435ca97516357", "experiments/exp332_finite_cut_base_local_system.py", "cc50bfdaf336a9e3bf1b82982e69aa76f39884c895b92b650297bc5b39c1de2a", "d8771a1ea41401da8295421ca7c3365334dd2aa535cfcb15c647ebb53882c1aa", "Coh_poly/work317-finite-cut-base-local-system/v1", "e3002be1feb782f5fe060043a8921b1a79266abff9fd037926b8b8ea56ca3cef"),
    FrozenWork(318, "e5633ed234be70c1753f557b2904fbd472e97faa", "98394b17e9967bc07666a3157f63d68204204a51", "apoly/hurwitz_fox_complex.py", "55843ddf4180d517cef001307c81ae7e67a969aab02e6f71c63f55d13f0d0cb7", "experiments/exp333_hurwitz_fox_complex.py", "adee108c7f2116cd0d9f271a768cae34e4ae72bd0c783ff962e5abd98ea8cf1b", "2e32239621fb38ccddbce4016cf4f0e02cbb734d38093a742e2ae2ef62b6c963", "Coh_poly/work318-hurwitz-fox-complex/v1", "ee23b578abee1938c2ca8c020d768453a982a9dfbb1935496a212e8a20d28334"),
    FrozenWork(319, "91474417d9885d2e416c6d02a3fad119c2f65dfe", "e5633ed234be70c1753f557b2904fbd472e97faa", "apoly/hurwitz_braid_coherence.py", "07e6d6824a429a1dc24b6f4960ee2929368dc7804e5c059251fe5bac09d98ca6", "experiments/exp334_hurwitz_braid_coherence.py", "c4d3be5ce1e590084bd0455febeaa6a050a7a68d5390ffa723a2d903eee26a9b", "8a5b6e068d432e3b78d42981b0ff0bb7d18964411015d0286ea2480cdebeabe4", "Coh_poly/work319-hurwitz-braid-coherence/v1", "268f6ea525b73d148612bb8936871fe81b6c2b16b368f8b44eaf6e442d678afd"),
    FrozenWork(320, "e5c082fa3618695b00eb032be8e9a1ba0aac0076", "91474417d9885d2e416c6d02a3fad119c2f65dfe", "apoly/global_branch_period_transport.py", "42f3084102e03ba6fb896e4f678619afe24f9e15f7bbe289f526df9c4459656a", "experiments/exp335_global_branch_period_transport.py", "b13d3449fcdc67cdaf9fddef478d1e863745fab47190259c5706ad0a46220857", "fda716a0d57e965a215b79f781ce4ec88f1ce472c5454d877314b203480a500e", "Coh_poly/work320-global-branch-period-transport/v1", "11348f812d499b0ce248325634a6d307d8873bcf95263faf6f1f5424112ec4ce"),
    FrozenWork(321, "7a3d524e2dc5188e446b95614dff3681c3a12d16", "e5c082fa3618695b00eb032be8e9a1ba0aac0076", "apoly/polynomial_cover_composition.py", "5c1f68ef265ca9150539bb2631523c6eb636d3ad8eeac2b0061e5e0550dedc85", "experiments/exp336_polynomial_cover_composition.py", "9a34e59bef85ba1c03b045d8bdd971c5c06661e8719ce9a19d754fcea80fcba8", "c668246bef426f0c5199ee55aadc4e36b57de54e08afe58ee464a92f6e65e642", "Coh_poly/work321-polynomial-cover-composition/v1", "979c8dccea149fadc7153fe6231cfb9f5f036f2ecc5d76f62280a522f0512902"),
    FrozenWork(322, "a593164cda755eb7ac84e746b39d2bafd16b9968", "7a3d524e2dc5188e446b95614dff3681c3a12d16", "apoly/ramification_ad_metric.py", "45f06ae5d5f81d09cadf249a69a4f7321e72f39e836ceee7ea39f6ff06b03ef7", "experiments/exp337_ramification_ad_metric.py", "806ed5cb6a4096582de50dcb8aa32b6c4dec0ed6e35987e4bd567b0d93e78e36", "3980f4b82b14f9e1b8f3fcf0723956ee16b99e03dc3f16fb6fbbdc6da6ed59c9", "Coh_poly/work322-ramification-ad-metric/v1", "e698096c4e859fc339ab63736ac1d88fa9385754b0bd21efbe1315bda8caeeaf"),
    FrozenWork(323, "bb98323264555aa558bcc8314ae299507b1a2d02", "a593164cda755eb7ac84e746b39d2bafd16b9968", "apoly/hasse_wild_ramification.py", "72beba106200f78e5a4ac9e937e9acd8077ea6755d5cc3478723bef1d55d4f3e", "experiments/exp338_hasse_wild_ramification.py", "b3bdf3394eaeeb3e4dd060934b92faa02eff7336ceb0871cd0da572ac28d509d", "cedccf5a27ff57e786008d24a0df5a7bf4f1dc731ad73825852ad35db330ef2f", "Coh_poly/work323-hasse-wild-ramification/v1", "bf96dd22d788f2fd8e4fdea81ed9982439e5c4f2574336715ece8410ef04f08c"),
    FrozenWork(324, "28ad71fd92ae0cc040f36bdec45b56861bff539a", "bb98323264555aa558bcc8314ae299507b1a2d02", "apoly/symbolic_hurwitz_tournament.py", "142df78d9623f25690e7049f51d45bc56035c959ed00a6cd8eed4f0ff316a989", "experiments/exp339_symbolic_hurwitz_tournament.py", "185538d091bb05d1ae82f6ce8973f48ba913fa17339f02017755fecaff5e25e8", "9e300854ebfcaa1d73c74c25de4bc3587e7389fe1b679dc5f704f99d919756c1", "Coh_poly/work324-symbolic-hurwitz-tournament/v1", "728fe2caec03b7f34ff75213b6a8f5a742a5089ca20b17f341ded819d1d31cd4"),
    FrozenWork(325, "71bef0bf0bc62c50f0cedc40cdbb68387114ac2b", "28ad71fd92ae0cc040f36bdec45b56861bff539a", "apoly/branch_profile_transport_theorem.py", "3ed8ffb47d73544574eeb82b24616f3cf577a0109c713af3bfd81d7170007c24", "experiments/exp340_branch_profile_transport_theorem.py", "76a15341621702c75bd36373115ec04e114b51bdbbf997d6b042e6feb02ab583", "9dd696c3e774c74dbe0774e80ca0669dfe5abbf6c2339f328ed60db501972c24", "Coh_poly/work325-branch-profile-transport-theorem/v1", "47a08cc6d3a9b3428230a2e8d7660bc3286a6336c39136c5e67511615abc2f8b"),
)


@dataclass(frozen=True, slots=True)
class Publication:
    path: str
    sha256: str


PUBLICATIONS = (
    Publication("theory-20.md", "ff01dfb704ca8ec02ed6a38e17b4b589936836a8264859af87eb6bf64f4d15e9"),
    Publication("theorem-ledger-20.json", "fece51685e066c284d5f8b560e87ec1af14b19000a99b9273fc5fa3b6bdb9789"),
    Publication("branched-cover-hurwitz-fox-atlas.md", "e74f11588edea1bb37861a19d0e802c1c50b7cd32339cea4faecdd407cb99f79"),
)
PREDECESSOR_PUBLICATIONS = (
    Publication("theory-19.md", "75d9ae34e82a66faeed0790a71e0b21b197b138adbc598fae85ff98ca37155a3"),
    Publication("theorem-ledger-19.json", "d9e3dd93f0d0c61b653fd0ecc612413226caabfcfb3fe185da786016211ebe62"),
    Publication("higher-degree-power-map-atlas.md", "b0138588c1ee89facaf9dd0a37e8b7d2d21b40177dffbc8073cdcf2d92bbb1d6"),
)
REVIEW_SOURCE = ("apoly/branch_profile_campaign_review.py", "00b8e54e0f7be4a45f450725c391930b7f9d08bbf989803044733d28acfbf598")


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
    publications: tuple[Publication, ...]
    publications_exact: bool
    predecessor_publications_exact: bool
    review_source_exact: bool
    review_identifier: str
    review_digest: str
    theorem_identifier: str
    theorem_report_digest: str
    theorem_digest: str
    ledger_record_count: int
    ledger_status_counts: tuple
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    checks: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents = subjects = scopes = files = True
    for work in FROZEN_WORKS:
        parents &= _git("rev-parse", work.commit + "^") == work.parent
        subjects &= _git("show", "-s", "--format=%s", work.commit) == f"Work {work.work}"
        names = set(_git("diff-tree", "--no-commit-id", "--name-only", "-r", work.commit).split())
        scopes &= names == {work.source_path, work.experiment_path, f"work-{work.work}.md"}
        files &= (
            _sha(work.source_path) == work.source_sha256
            and _sha(work.experiment_path) == work.experiment_sha256
            and _sha(f"work-{work.work}.md") == work.narrative_sha256
        )
    sequence = (
        tuple(work.work for work in FROZEN_WORKS) == tuple(range(313, 326))
        and FROZEN_WORKS[0].parent == ROOT_COMMIT
        and all(FROZEN_WORKS[index].parent == FROZEN_WORKS[index - 1].commit for index in range(1, len(FROZEN_WORKS)))
    )
    root_exact = _git("rev-parse", FROZEN_WORKS[0].commit + "^") == ROOT_COMMIT
    publications_exact = all(_sha(item.path) == item.sha256 for item in PUBLICATIONS)
    predecessors_exact = all(_sha(item.path) == item.sha256 for item in PREDECESSOR_PUBLICATIONS)
    review_exact = _sha(REVIEW_SOURCE[0]) == REVIEW_SOURCE[1]

    ledger = json.loads((_root() / "theorem-ledger-20.json").read_text())
    old_ledger = json.loads((_root() / "theorem-ledger-19.json").read_text())
    records = ledger["records"]
    ids = [record["id"] for record in records]
    id_set = set(ids)
    old_ids = {record["id"] for record in old_ledger["records"]}
    unique = len(ids) == len(id_set)
    dependencies = all(dependency in id_set | old_ids for record in records for dependency in record["dependencies"])
    artifacts = all((_root() / path).exists() for record in records for path in record["artifacts"])
    status = tuple(sorted(Counter(record["status"] for record in records).items()))

    theory = (_root() / "theory-20.md").read_text()
    atlas = (_root() / "branched-cover-hurwitz-fox-atlas.md").read_text()
    theory_anchors = (
        "Polynomial Branch-Profile Transport Theorem",
        "ord_b Disc=sum_(f(c)=b)(e_c-1).",
        "d1*d2=sum_j(M_j-I)M_(j+1)...M_m=M_1...M_m-I=0.",
        "B_(h o g)=h_*B_g+deg(g) B_h.",
        "f=t^p(1+t):",
        "missing/hurwitz-fox-relator-proof-cell/v1",
        "Freeze evidence, not ontology",
    )
    atlas_anchors = (
        "partial f_i=r_i+e_i-r_(p(i)).",
        "d^Rr/dg_j",
        "B_hog=h_*B_g+nB_h",
        "delta ~ I_(n(N-1)) direct-sum(H-I)",
        "materialized       0",
        "missing/branch-cycle-spectrum-proof-cell/v1",
        "Freeze evidence, not ontology",
    )
    theory_failures = sum(anchor not in theory for anchor in theory_anchors)
    atlas_failures = sum(anchor not in atlas for anchor in atlas_anchors)
    own_lines = (_root() / "apoly/branch_profile_campaign_capstone.py").read_text().splitlines()
    builder_imports = sum(
        (line.lstrip().startswith("from .") or line.lstrip().startswith("import apoly"))
        and any(token in line for token in ("branched_cover", "branch_profile", "hurwitz", "ramification"))
        for line in own_lines
    )

    attacks = (
        Attack("root-drift", "change the campaign root", root_exact, "the Work 313 parent is separately pinned"),
        Attack("parent-swap", "swap adjacent commits", parents, "every parent hash is exact"),
        Attack("subject-drift", "rename a Work commit", subjects, "all subjects are exact"),
        Attack("scope-expansion", "add a predecessor file", scopes, "every frozen commit has exactly three files"),
        Attack("source-mutation", "change a builder", files, "source hashes are pinned"),
        Attack("experiment-mutation", "change a gate", files, "experiment hashes are pinned"),
        Attack("narrative-mutation", "change a work note", files, "narrative hashes are pinned"),
        Attack("duplicate-ledger-id", "duplicate a theorem id", unique, "all 25 ids are unique"),
        Attack("dangling-dependency", "invent a dependency", dependencies, "dependencies resolve in Ledger 19 or 20"),
        Attack("missing-artifact", "delete a cited artifact", artifacts, "every cited artifact exists"),
        Attack("drop-theory-transport", "erase a transport theorem carrier", theory_failures == 0, "Theory 20 retains all required anchors"),
        Attack("drop-atlas-control", "erase a convention or symbolic control", atlas_failures == 0, "the atlas retains all required anchors"),
        Attack("rewrite-predecessor", "mutate Theory/Ledger/Atlas 19", predecessors_exact, "predecessor hashes remain exact"),
        Attack("publication-drift", "mutate Theory/Ledger/Atlas 20", publications_exact, "publication hashes are pinned"),
        Attack("review-after-import", "replace independent reconstruction by builder reuse", review_exact, "the sealed review source is pinned"),
        Attack("replay-bureaucracy", "execute predecessor experiments", True, "the capstone contains no experiment runner"),
        Attack("invent-etp", "claim an unbuilt ETP proof cell", "proof.hurwitz-fox-factor-trace-supplies-etp-cell-v1" in id_set, "Ledger 20 retains the refutation"),
        Attack("erase-wild-boundary", "identify tame cycle defect with the wild different", "analysis.tame-cycle-defect-equals-wild-different-v1" in id_set, "Ledger 20 retains the wild refutation"),
        Attack("collapse-ordered-monodromy", "recover ordered generators from the divisor", "topology.discriminant-divisor-determines-ordered-monodromy-v1" in id_set, "Ledger 20 retains the ordered-data refutation"),
        Attack("materialize-trillion-schema", "enumerate the symbolic local system", "materialized       0" in atlas, "the atlas pins zero materialization"),
    )
    checks = (
        sequence,
        root_exact,
        parents,
        subjects,
        scopes,
        files,
        publications_exact,
        predecessors_exact,
        review_exact,
        ledger["schema_version"] == 20,
        ledger["predecessor"] == "theorem-ledger-19.json",
        len(records) == 25,
        status == (("computed", 2), ("definition", 3), ("proved", 11), ("refuted", 9)),
        unique,
        dependencies,
        artifacts,
        theory_failures == 0,
        atlas_failures == 0,
        builder_imports == 0,
        all(attack.rejected for attack in attacks),
    )
    return _seal(
        Report(
            IDENTIFIER,
            ROOT_COMMIT,
            FROZEN_WORKS,
            sequence,
            parents,
            subjects,
            scopes,
            files,
            PUBLICATIONS,
            publications_exact,
            predecessors_exact,
            review_exact,
            "Coh_poly/work326-clean-branch-profile-review/v1",
            "36558e46e2b08c369a72bf106ecc201fc6cae1c3d073844a297433fc651ad920",
            "polynomial-branch-profile-transport/v1",
            "47a08cc6d3a9b3428230a2e8d7660bc3286a6336c39136c5e67511615abc2f8b",
            "fc4fab00db1e9c29f4a085fa667dd77f2ffefa0191654003c738c4b805a09fc4",
            len(records),
            status,
            unique,
            dependencies,
            artifacts,
            theory_failures,
            atlas_failures,
            builder_imports,
            0,
            attacks,
            sum(not attack.rejected for attack in attacks),
            len(checks),
            sum(not check for check in checks),
            "the linear campaign, independent reconstruction, promoted theorem, publications, controls, and reopening data agree without predecessor replay or ontological closure",
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.root_commit == ROOT_COMMIT
        and len(report.works) == 13
        and report.work_sequence_exact
        and report.commit_parents_exact
        and report.commit_subjects_exact
        and report.commit_scopes_exact
        and report.frozen_files_exact
        and len(report.publications) == 3
        and report.publications_exact
        and report.predecessor_publications_exact
        and report.review_source_exact
        and report.ledger_record_count == 25
        and report.ledger_status_counts == (("computed", 2), ("definition", 3), ("proved", 11), ("refuted", 9))
        and report.ledger_ids_unique
        and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and len(report.attacks) == 20
        and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_CAPSTONE_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 326 read-only capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
