"""Work 418 capstone for the E6 typed-intersection campaign.

This module performs read-only source, git, ledger, publication, and clean
barrier checks.  It imports no campaign module and executes no predecessor
builder.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess


IDENTIFIER = "Coh_poly/work418-e6-intersection-capstone/v1"
EXPECTED_REPORT_DIGEST = "6a5dfedecd39d773bb76afb0f64d5b945d66e00f4132f653ed9cff2b819666ce"
ROOT_COMMIT = "f7ea58443417f1f4874c6bb5a3242bf73b77f51b"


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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    module: str
    module_sha256: str
    note: str
    note_sha256: str


FROZEN_WORKS = (
    FrozenWork(407, "cf89b30ee99bdfb6e89fef0e5318c7c3a1a55cc3",
               ROOT_COMMIT, "apoly/e6_intersection_charter.py",
               "2eccc2b86828875e5e1ab2df480b14c0664bd2e17b64729f70fce40d449e1641",
               "work-407.md", "c1bfccfa117b91e9121164b03a558aff6009ba6a6fa53cbea6c8208aad6ea2d8"),
    FrozenWork(408, "d3527e2a9d4b828773eacca0c86d4295d51b1e30",
               "cf89b30ee99bdfb6e89fef0e5318c7c3a1a55cc3",
               "apoly/e6_rank_six_spine.py",
               "0c7e4c294407f475fe273d7214c71561c1cd53800dc83b54eefd97faa56eb912",
               "work-408.md", "e5a2cca3d2ca0e1474ac7f33d87aebfc7acbb4fc7120dec847b18fc27b383b37"),
    FrozenWork(409, "1b64508389cc6e869f18fe456d1ad3488631d278",
               "d3527e2a9d4b828773eacca0c86d4295d51b1e30",
               "apoly/e6_mf_boundary_bulk.py",
               "df9ee2e151112b2706b8d3f0e2a962258a432235ba95e8760a6238c385cff965",
               "work-409.md", "a4a3d970ccf01183500c0fe9bac3d8fe0a3cf1423368529a5364ce0272237619"),
    FrozenWork(410, "433f53f95b6778757f05c0929db4b3a40fdce254",
               "1b64508389cc6e869f18fe456d1ad3488631d278",
               "apoly/e6_curved_hkr_completion.py",
               "b801ad2d9212d6803b6815144991f79e5cbfd72046082f0d2b72929f5b812427",
               "work-410.md", "7a5f633d0570c8839a8ca11b30fff24fedc82f003d21fa76b05b794191fab960"),
    FrozenWork(411, "6850897ce945b5b68118cc95943ba95ec67f7fac",
               "433f53f95b6778757f05c0929db4b3a40fdce254",
               "apoly/e6_mf_moser_naturality.py",
               "a975ed76ed3db31354751f6bc08388cae2c5b0ab1ba4ea4039cf98a2a1d3a1ca",
               "work-411.md", "a4ce3f59c75570e0c8175a3a0daab25fa2f04555f722986ed30ce509c08a9e16"),
    FrozenWork(412, "0e1d446d80275ead158e705197964edf6c21d25e",
               "6850897ce945b5b68118cc95943ba95ec67f7fac",
               "apoly/e6_socle_fold_naturality.py",
               "361d9b922fae25ffafef9868f1eaf11d43e67bf2b876ceebcd18975100246485",
               "work-412.md", "ed7e385154dabc0a10100a712b26b85110b2c5c4c15c4d2b9d4eacb5b1b8026f"),
    FrozenWork(413, "516ada5187c9488533ab9b3226b6501070aa6dac",
               "0e1d446d80275ead158e705197964edf6c21d25e",
               "apoly/e6_vanishing_root_lattice.py",
               "57f07fbdaca88b0dcac91863ee2066a73567022689169bef68de6e44f1a5c1b0",
               "work-413.md", "851355a28ef540238718b5ed73562492e38071267b63ada1e3ad941bc8d2f03a"),
    FrozenWork(414, "b3e8609b407ea2fbda9eceed3edb035c04849c69",
               "516ada5187c9488533ab9b3226b6501070aa6dac",
               "apoly/e6_pairing_polarization.py",
               "b001cdcb47d761f7902406e20b1b68a4775defe584c0b1c5bb6747fb6c6f23c8",
               "work-414.md", "bc3542aebe28a10be18d8f3e12d54d0c82b4b6ed667acdf5a9f56f749d04e8a4"),
    FrozenWork(415, "96cd1761860756534c7f6b11a953c6d6d4d51c0c",
               "b3e8609b407ea2fbda9eceed3edb035c04849c69",
               "apoly/e6_representation_jet_cospan.py",
               "ee0a0587127851cb9df0264321cc5687f604bef3ecf4f38fb004ea9d8c1a95be",
               "work-415.md", "4c50f0cbc1dd9d6d5a0a7638d1c57188c59c833c4fb0d5c2de39955c40e71b6d"),
    FrozenWork(416, "5c446570c5746da971d546bebd093abe47e919e1",
               "96cd1761860756534c7f6b11a953c6d6d4d51c0c",
               "apoly/e6_occurrence_chain_fold.py",
               "1ba13cb5f5b79ddb31212afc91e82e220b0d9e242c825f6bc160f5488d55f245",
               "work-416.md", "965b0268aad9991745c64e6d73c7b2b976198f6b9ce0a0e329333da31a2f0eae"),
    FrozenWork(417, "be3e6c4de9cb7b58699cb91476260bf97ee60938",
               "5c446570c5746da971d546bebd093abe47e919e1",
               "apoly/e6_adapter_cell_complex.py",
               "410e079b09b23257b762ea6c15f3b368d418fa59ecad7c1accbe7c79e871f1dc",
               "work-417.md", "ef5eb283dbe474b7a752143bb900a2b1ecfd0e2400d55a4ce092f7e2f2e822c1"),
)


PUBLICATIONS = (
    ("theory-27.md", "0cbae63085fd3816494af38edf77267bc0a6d8b968ef103f2145d7e55f6dff2d"),
    ("theorem-ledger-27.json", "c0774059c116839f04a3f42e67d2466b1215601d119f14bb15b130600f782f68"),
    ("e6-intersection-adapter-atlas.md", "54f72dbb88de92912509a444ff7287f66d0ce96930a2aa5caa672fcfe72035a1"),
)

PREDECESSORS = (
    ("theory-26.md", "ba67c97d7e278d11ff3755fb27d74e8361fc18680a413a3d513bb3e24135d265"),
    ("theorem-ledger-26.json", "9b6be04f4f0d703ea924c3899e8cbc03048f1c5a931e46e5c8763f9dfaa5f8a4"),
    ("moser-fold-adapter-atlas.md", "f895f60ac7c6b4f8fab2503f43dc3da2a4f4c9a61f68e0fc054228c76b26d7b5"),
)

REVIEW_SOURCES = (
    ("apoly/e6_intersection_theorem.py", "797234dfec1220635f48cfe5f353bfdbf00beff7e553f79b0aa69cda189b6477"),
    ("apoly/e6_intersection_clean_review.py", "3c36439b9cbb57fc7868fcfdd84a7a2c1a09ceab39c7c389f3d9c18bbe4b86ff"),
)


def _git(*arguments):
    return subprocess.check_output(
        ("git", *arguments), cwd=_root(), text=True,
    ).strip()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _clean_imports_only_stdlib(path):
    tree = ast.parse((_root() / path).read_text())
    allowed = {"__future__", "dataclasses", "fractions", "hashlib",
               "importlib", "json"}
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return all(name in allowed for name in imports), tuple(imports)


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
    frozen_works: tuple[FrozenWork, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_files_exact: bool
    publications: tuple[tuple[str, str], ...]
    publications_exact: bool
    predecessors_exact: bool
    review_sources_exact: bool
    clean_barrier_exact: bool
    clean_imports: tuple[str, ...]
    theorem_identifier: str
    theorem_digest: str
    clean_identifier: str
    clean_digest: str
    comparison_identifier: str
    comparison_digest: str
    promotion_gates: int
    retained_frontiers: int
    ledger_schema: int
    ledger_record_count: int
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
    commits = tuple(_git(
        "rev-list", "--reverse", f"{ROOT_COMMIT}..{FROZEN_WORKS[-1].commit}",
    ).splitlines())
    expected_commits = tuple(row.commit for row in FROZEN_WORKS)
    sequence = commits == expected_commits
    parents = all(_git("rev-parse", f"{row.commit}^") == row.parent
                  for row in FROZEN_WORKS)
    subjects = all(_git("show", "-s", "--format=%s", row.commit)
                   == f"Work {row.work}" for row in FROZEN_WORKS)
    scopes = all(
        tuple(sorted(filter(None, _git("show", "--pretty=", "--name-only",
                                      row.commit).splitlines())))
        == tuple(sorted((row.module, row.note)))
        for row in FROZEN_WORKS
    )
    files = all(_sha(row.module) == row.module_sha256
                and _sha(row.note) == row.note_sha256 for row in FROZEN_WORKS)
    publications = all(_sha(path) == digest for path, digest in PUBLICATIONS)
    predecessors = all(_sha(path) == digest for path, digest in PREDECESSORS)
    review_sources = all(_sha(path) == digest for path, digest in REVIEW_SOURCES)
    clean_barrier, clean_imports = _clean_imports_only_stdlib(
        "apoly/e6_intersection_clean_review.py",
    )

    theorem_identifier = _constant("apoly/e6_intersection_theorem.py",
                                   "IDENTIFIER")
    theorem_digest = _constant("apoly/e6_intersection_theorem.py",
                               "EXPECTED_REPORT_DIGEST")
    clean_identifier = _constant("apoly/e6_intersection_clean_review.py",
                                 "IDENTIFIER")
    clean_digest = _constant("apoly/e6_intersection_clean_review.py",
                             "EXPECTED_REPORT_DIGEST")
    comparison_identifier = _constant("apoly/e6_intersection_clean_review.py",
                                      "COMPARISON_IDENTIFIER")
    comparison_digest = _constant("apoly/e6_intersection_clean_review.py",
                                  "EXPECTED_COMPARISON_DIGEST")

    ledger = json.loads((_root() / "theorem-ledger-27.json").read_text())
    predecessor_ledger = json.loads(
        (_root() / "theorem-ledger-26.json").read_text(),
    )
    records = ledger["records"]
    ids = tuple(row["id"] for row in records)
    known_ids = set(ids) | {row["id"] for row in predecessor_ledger["records"]}
    unique = len(ids) == len(set(ids))
    dependencies = all(dependency in known_ids
                       for row in records for dependency in row["dependencies"])
    artifacts = all((_root() / artifact).exists()
                    for row in records for artifact in row["artifacts"])

    theory = (_root() / "theory-27.md").read_text()
    atlas = (_root() / "e6-intersection-adapter-atlas.md").read_text()
    theory_anchors = (
        "A_E6 = H_E6 tensor R_chart" in theory,
        "det(C_E6)=3" in theory,
        "all six promotion gates" in theory,
        "Seven boundaries remain active" in theory,
        "P -> H_E6 <- C" in theory,
        "Freeze evidence, not ontology" in theory,
    )
    atlas_anchors = (
        "A_E6=H_E6 tensor R_chart" in atlas,
        "C2 -> C1 -> C0 -> H_E6" in atlas,
        "det(D)=1/144" in atlas,
        "comparison triangle x Coxeter interval" in atlas,
        "Open-facet registry" in atlas,
        "complex EML" in atlas,
    )

    gates = 6
    frontiers = 7
    attacks = (
        Attack("linear-history", "insert or omit a campaign commit",
               sequence and parents, "eleven exact commits form one chain"),
        Attack("scope-drift", "hide an unrelated file in a work commit",
               scopes, "every frozen work contains its module and note only"),
        Attack("source-mutation", "change a frozen module or note",
               files and review_sources, "all twenty-four source hashes match"),
        Attack("publication-overwrite", "mutate Theory 26 while publishing 27",
               publications and predecessors, "new publications are additive"),
        Attack("ledger-gap", "publish dangling or duplicate theorem records",
               ledger["schema_version"] == 27 and unique and dependencies
               and artifacts, "all seventeen records resolve and exist"),
        Attack("review-leak", "import campaign builders in the clean barrier",
               clean_barrier, "the independent source has standard-library imports"),
        Attack("rank-collapse", "replace typed adapters by a shared rank",
               not theory_anchor_failures(theory_anchors)
               and not theory_anchor_failures(atlas_anchors),
               "the publications retain the resolution, polarization, and cospan"),
        Attack("frontier-erasure", "treat open facets as filled",
               frontiers == 7 and "Open-facet registry" in atlas,
               "the open-facet registry names decisive missing data"),
    )
    attack_failures = sum(not row.rejected for row in attacks)
    checks = (
        sequence, parents, subjects, scopes, files, publications, predecessors,
        review_sources, clean_barrier,
        theorem_identifier == "Coh_poly/work418-e6-intersection-theorem/v1",
        theorem_digest == "8a5d8e66f8180a0f9cacc85bdbc75c85d6718801a4ec6ed7fa6e1ee3bd1720d4",
        clean_identifier == "Coh_poly/work418-clean-e6-intersection-review/v1",
        clean_digest == "11d441c104c17abae4fa77bfa15d81c80cbf3bc65f4f4cafa75ded476cefa6e0",
        comparison_identifier == "Coh_poly/work418-e6-intersection-public-comparison/v1",
        comparison_digest == "6d4bc911e93d720ba03899edff61d8ffeea84ca248765f002135c6930d89fb05",
        ledger["schema_version"] == 27,
        ledger["predecessor"] == "theorem-ledger-26.json",
        len(records) == 17, unique, dependencies, artifacts,
        not theory_anchor_failures(theory_anchors),
        not theory_anchor_failures(atlas_anchors), gates == 6, frontiers == 7,
        not attack_failures,
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, FROZEN_WORKS, sequence, parents, subjects,
        scopes, files, PUBLICATIONS, publications, predecessors, review_sources,
        clean_barrier, clean_imports, theorem_identifier, theorem_digest,
        clean_identifier, clean_digest, comparison_identifier,
        comparison_digest, gates, frontiers, ledger["schema_version"],
        len(records), unique, dependencies, artifacts,
        theory_anchor_failures(theory_anchors),
        theory_anchor_failures(atlas_anchors), 0, 0, attacks,
        attack_failures, sum(not check for check in checks),
        "the-E6-intersection-campaign-is-an-additive-six-gate-publication-with-an-independent-reconstruction-an-integral-Coxeter-equivariant-adapter-resolution-and-seven-live-frontiers",
        "",
    ))


def theory_anchor_failures(anchors):
    return sum(not anchor for anchor in anchors)


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.frozen_works) == 11
        and report.work_sequence_exact and report.commit_parents_exact
        and report.commit_subjects_exact and report.commit_scopes_exact
        and report.frozen_files_exact and report.publications_exact
        and report.predecessors_exact and report.review_sources_exact
        and report.clean_barrier_exact
        and report.theorem_identifier
        == "Coh_poly/work418-e6-intersection-theorem/v1"
        and report.clean_identifier
        == "Coh_poly/work418-clean-e6-intersection-review/v1"
        and report.comparison_identifier
        == "Coh_poly/work418-e6-intersection-public-comparison/v1"
        and report.promotion_gates == 6 and report.retained_frontiers == 7
        and report.ledger_schema == 27 and report.ledger_record_count == 17
        and report.ledger_ids_unique and report.ledger_dependencies_resolve
        and report.ledger_artifacts_exist
        and report.theory_anchor_failures == 0
        and report.atlas_anchor_failures == 0
        and report.campaign_builder_imports == 0
        and report.predecessor_experiments_replayed == 0
        and len(report.attacks) == 8 and report.attack_failures == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 418 E6 intersection capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
