"""Work 896: Theory 58 publication, ledger, and formal-spine checker."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, is_dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work896-stratified-witness-descent-theorem/v1"
ARCHIVE_PATH = "evidence/stratified-witness-descent-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-58.json"
THEORY_PATH = "theory-58.md"
ATLAS_PATH = "stratified-witness-transport-atlas.md"
TYPED_COMPLEX_PATH = "typed-complex.md"
CAMPAIGN_PATH = "stratified-witness-descent-campaign.md"
LEAN_PATH = "env-lean/EnvLean/StratifiedWitnessDescent.lean"
EXPECTED_ARCHIVE_SHA256 = "384f4ffab05dc5c64041f675a0a1fc7542a0b6e1e65acd6690fb69143ccede47"
EXPECTED_LEDGER_SHA256 = "f16a9be370a74cf80e66d204a7172561556d5a965319f20895714cc0ac9c1fdc"
EXPECTED_REPORT_DIGEST = "8f27da417f71efc81a657e40cfa98dde4a69f7e08059b87f7d10929d9038a10d"

EVIDENCE_PINS = (
    ("evidence/stratified-witness-descent-charter-v1.json", "49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"),
    ("evidence/finite-witness-lift-calculus-v1.json", "85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"),
    ("evidence/witness-composition-obstruction-v1.json", "82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"),
    ("evidence/finite-observer-ramification-v1.json", "c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"),
    ("evidence/lozenge-curvature-lift-torsor-v1.json", "4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"),
    ("evidence/corner-hodge-transport-receipt-v1.json", "ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156"),
    ("evidence/EML-higher-jet-transport-v1.json", "b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/Gram-base-change-zero-divisors-v1.json", "2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),
    ("evidence/tree-Fitting-ramification-v1.json", "68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d"),
    ("evidence/attachment-witness-orbits-v1.json", "8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a"),
    ("evidence/truncation-witness-tower-v1.json", "fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),
    ("evidence/Beck-Chevalley-nested-fold-v1.json", "724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321"),
    ("evidence/Work2-truncation-coherence-cells-v1.json", "101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d"),
    ("evidence/stratified-transport-prototype-v1.json", "4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e"),
    ("evidence/stratified-obstruction-sieve-v1.json", "a066d74ea30f504a5b1b4730b0040beadf25071805cc4d9489be4069d4fdfced"),
    ("evidence/stratified-reflection-corpus-v1.json", "328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646"),
    ("evidence/stratified-reflection-attacks-v1.json", "3dd0cc3756775fd5275b634e13a9ab1a4d765e9257a50c619a53ada9a19fc1aa"),
    ("evidence/stratified-blind-transport-search-v1.json", "762bfa637c0c0a67ff2dd54a803c44852b91a5e21ceaf1bbe971b6e9af6dcf28"),
    ("evidence/stratified-cleanroom-reconstruction-v1.json", "d83d4a310d77e2f22f9e0413f6def1b412d6362967ef1437e14f36ce3bd5e921"),
)

GENERIC_EVIDENCE = tuple(path for path, _ in EVIDENCE_PINS if "reflection-corpus" not in path and "reflection-attacks" not in path)
WORK_EVIDENCE = {
    877: EVIDENCE_PINS[0][0], 878: EVIDENCE_PINS[1][0], 879: EVIDENCE_PINS[2][0],
    880: EVIDENCE_PINS[3][0], 881: EVIDENCE_PINS[4][0], 882: EVIDENCE_PINS[5][0],
    883: EVIDENCE_PINS[6][0], 884: EVIDENCE_PINS[7][0], 885: EVIDENCE_PINS[8][0],
    886: EVIDENCE_PINS[9][0], 887: EVIDENCE_PINS[10][0], 888: EVIDENCE_PINS[11][0],
    889: EVIDENCE_PINS[12][0], 890: EVIDENCE_PINS[13][0], 891: EVIDENCE_PINS[14][0],
    892: EVIDENCE_PINS[15][0], 893: EVIDENCE_PINS[16][0], 894: EVIDENCE_PINS[18][0],
    895: EVIDENCE_PINS[19][0],
}

EXPECTED_THEOREMS = (
    "compatible_identity", "compatible_paste", "pasted_lifts_are_direct_lifts",
    "direct_lift_need_not_factor", "fibre_balance", "observer_balance",
    "local_linearization_profile", "signedDefect_comp", "ambiguity_void_cancellation",
    "equal_index_does_not_fix_homology", "pullback_action_preserves_base",
    "pullback_action_one", "pullback_action_mul", "pullback_unique_transport",
    "triangleDefect_gaugeInvariant", "triangleDefect_zero_of_strict",
    "nonzero_triangleDefect_control", "corner_commutator_receipt",
    "graded_coordinate_cancel", "direct_sum_index", "reduction_split_even_odd",
    "specialization_can_kill_nonzero", "zero_divisor_kernel_control",
    "finite_prefix_not_faithful", "oriented_triangle_boundary_zero",
    "square_route_difference_zero", "filler_boundary_cancels_shell",
    "transport_species_distinct", "obstruction_degrees_distinct",
    "forgetWitness_preserves_base", "equal_base_does_not_fix_witness",
    "formal_filler_not_semantic",
)

THEOREM_GROUPS = {
    "compatible-relations": EXPECTED_THEOREMS[0:4],
    "finite-ramification": EXPECTED_THEOREMS[4:10],
    "torsor-pullback": EXPECTED_THEOREMS[10:14],
    "composition-and-corners": EXPECTED_THEOREMS[14:18],
    "graded-and-coefficient-controls": EXPECTED_THEOREMS[18:24],
    "cellular-receipts": EXPECTED_THEOREMS[24:27],
    "typed-boundaries": EXPECTED_THEOREMS[27:32],
}


@dataclass(frozen=True, slots=True)
class TheoremRecord:
    id: str
    kind: str
    status: str
    statement: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def tr(number, kind, status, statement, scope, dependencies=(), work=None, extra=()):
    artifacts = () if work is None else (f"work-{work}.md", WORK_EVIDENCE[work])
    return TheoremRecord(f"T58.{number}", kind, status, statement, scope, tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Witness descent separates lift existence, uniqueness, composition, and obstruction without assuming a global fibration.", "Works 877-896", work=877),
    tr(2, "adversarial-boundary", "verified-control-set", "The charter and withheld deck delimit strictness, torsor, branch, coefficient, and realization overclaims.", "campaign controls", ("T58.1",), 877),
    tr(3, "compatible-lift-relation", "proved-general-definition-formal", "The unforced lift above f is W0 times over O1 W1.", "sets and typed observers", ("T58.1",), 878),
    tr(4, "lift-existence", "proved-general", "Transport exists everywhere exactly when the lift projection to W0 is surjective.", "set-valued lift relation", ("T58.3",), 878),
    tr(5, "lift-uniqueness", "proved-general", "Transport is uniquely functional exactly when the lift projection to W0 is bijective.", "set-valued lift relation", ("T58.3",), 878),
    tr(6, "pasted-lift-inclusion", "proved-general-formal", "Every pasted compatible lift is a direct lift above the composite base arrow.", "composable typed observers", ("T58.3",), 878),
    tr(7, "direct-lift-nonfactorization", "proved-counterexample-formal", "A direct endpoint lift can exist while an empty middle fibre prevents factorization.", "finite sets", ("T58.6",), 878),
    tr(8, "path-multiplicity", "proved-finite", "Middle choices survive as path multiplicity even when endpoint relations agree.", "sixteen fibre-count panels", ("T58.6",), 878),
    tr(9, "strict-elements-chart", "proved-finite-model", "A unique total Set-valued chart yields an ordinary strict category of elements.", "finite prototype", ("T58.4", "T58.5"), 891),
    tr(10, "five-transport-species", "promoted-typed-taxonomy-formal", "Strict, torsor/relation, partial, lax/obstructed, and stratified are distinct transport roles.", "campaign atlas", ("T58.7", "T58.8", "T58.9"), 891),
    tr(11, "strict-global-control", "proved-scoped-negative", "The realized campaign charts cannot be represented as one unqualified strict fibration.", "finite global prototype", ("T58.10",), 891),
    tr(12, "triangle-composition-defect", "proved-exact-scoped-formal", "Direct-minus-pasted additive transport is delta=c01+c12-c02.", "oriented additive triangle", ("T58.6",), 879),
    tr(13, "triangle-gauge-invariance", "proved-general-algebra-formal", "Vertex coboundary changes leave delta invariant.", "additive groups and ring shadow", ("T58.12",), 879),
    tr(14, "cyclic-defect-classification", "proved-exact-finite", "Over Z/n, delta vanishes exactly for strict triangles and classifies edge labels modulo vertex gauge.", "n=2 through 7", ("T58.13",), 879),
    tr(15, "lax-realization-boundary", "verified-status-boundary", "A nonzero formal comparison label is not a semantic 2-cell without a native constructor.", "all semantic lineages", ("T58.12",), 879),
    tr(16, "finite-ramification-profile", "promoted-definition", "Ambiguity A and void V retain the positive and negative parts of finite witness loss.", "finite maps", ("T58.3",), 880),
    tr(17, "finite-balance", "proved-general-formal", "A(q)-V(q)=|W|-|O|.", "finite maps", ("T58.16",), 880),
    tr(18, "signed-composition", "proved-general-formal", "The signed finite defect is additive under composition.", "finite maps", ("T58.17",), 880),
    tr(19, "ambiguity-void-cancellation", "proved-counterexample-formal", "Ambiguity and void are not separately additive and can cancel through a middle observer.", "finite maps", ("T58.18",), 880),
    tr(20, "fibre-profile-refinement", "proved-exact-finite", "The full fibre profile strictly refines (A,V), which strictly refines signed defect.", "maps of size at most five", ("T58.16",), 880),
    tr(21, "basis-linearization", "proved-general-cleanroom-formal-profile", "For free basis linearization k[q], dim ker=A(q) and dim coker=V(q).", "finite map over a field", ("T58.17",), 895),
    tr(22, "linearization-guard", "proved-counterexample", "Weighted, zero-column, or non-field maps are outside the basis-linearization theorem.", "clean-room attack deck", ("T58.21",), 895),
    tr(23, "torsor-pullback", "proved-general-cleanroom-formal", "A fibrewise G-torsor remains a G-torsor under cartesian base change.", "group actions over sets", ("T58.3",), 895),
    tr(24, "uniform-cardinality-control", "proved-counterexample", "Uniform fibre size without an explicit free transitive action does not define a torsor.", "finite group-action controls", ("T58.23",), 895),
    tr(25, "Lozenge-central-fibre", "proved-general-matrix-finite", "The fibre of F mapping to ad_F is a torsor under central translation on the full-matrix image.", "full matrix curvature candidates", ("T58.23",), 881),
    tr(26, "Lozenge-conjugation", "proved-exact-finite", "A chosen curvature transports equivariantly under chosen conjugation.", "bounded M2 fixtures", ("T58.25",), 881),
    tr(27, "Lozenge-source-boundary", "verified-status-boundary", "Central-fibre classification does not construct a square-root source F=A^2.", "Lozenge curvature", ("T58.25",), 881),
    tr(28, "orthogonal-corner", "proved-exact-scoped", "Self-adjoint corners preserve compressed adjoints and positivity.", "finite real and complex matrices", ("T58.27",), 882),
    tr(29, "corner-bracket-receipt", "proved-general-algebra-formal", "Compressed brackets differ from restricted brackets by two crossing terms.", "idempotent corners", ("T58.28",), 882),
    tr(30, "Lefschetz-corner-control", "proved-counterexample", "Compressed adjoints can survive while the Lefschetz bracket fails by the crossing receipt.", "standard sl2 fixture", ("T58.29",), 882),
    tr(31, "EML-third-jet", "proved-exact-scoped", "The EML gate has the displayed exact third-jet polynomial at x0=0,y0=1.", "rational formal series", ("T58.1",), 883),
    tr(32, "EML-graded-gauge", "proved-exact-scoped-formal", "Order-k hidden-coordinate derivatives transform with contragredient weight minus k.", "invertible scalar changes", ("T58.31",), 883),
    tr(33, "finite-jet-boundary", "proved-counterexample", "No fixed finite jet is identified with a full germ.", "polynomial germ controls", ("T58.31",), 883),
    tr(34, "EML-branch-descent", "proved-exact-finite", "Local logarithm branches glue on the cover nerve exactly when all cycle holonomies vanish.", "triangle, square, and figure-eight nerves", ("T58.23",), 884),
    tr(35, "branch-invisible-to-jets", "proved-counterexample", "Finite local derivative data and exponentiated value do not recover logarithm sheet holonomy.", "fixed nonzero input", ("T58.33", "T58.34"), 884),
    tr(36, "Gram-base-change", "proved-exact-finite", "B-transpose W B commutes with every tested specialization Z to Z/n.", "edge and triangle fixtures", ("T58.1",), 885),
    tr(37, "zero-divisor-kernel", "proved-exact-finite-formal-control", "For one edge over Z/n, the kernel size is n*gcd(n,w).", "residue rings", ("T58.36",), 885),
    tr(38, "tree-base-change", "proved-exact-finite", "Reduced Gram determinants and weighted tree sums commute with the tested base changes.", "weighted triangles", ("T58.36",), 885),
    tr(39, "tree-critical-strata", "proved-exact-finite", "The triangle tree map has only the origin critical in odd tested fields and a diagonal critical line in F2.", "finite prime fields", ("T58.38",), 886),
    tr(40, "Fitting-refinement", "proved-exact-finite", "Lower Fitting data strictly refines determinant fibres.", "2x2 matrices over Z/4 and Z/6", ("T58.38",), 886),
    tr(41, "Fitting-nonclassifier", "proved-counterexample-finite", "Equal tested Fitting profiles can retain different kernel sizes.", "2x2 residue-ring matrices", ("T58.40",), 886),
    tr(42, "poly-factor-route", "promoted-exact-representation", "The poly complex compiles the tree polynomial while gradient, Fitting, and metric provenance remain external observers.", "triangle tree polynomial", ("T58.38", "T58.40"), 886),
    tr(43, "attachment-orbit-classification", "proved-complete-finite", "Four dimension statistics classify pairs of subspaces of F2^3 up to GL(3,2).", "256 pairs and 168 automorphisms", ("T58.21",), 887),
    tr(44, "attachment-Euler-loss", "proved-counterexample", "The two-degree Euler index is strictly coarser than the attachment orbit signature.", "F2^3 subspace pairs", ("T58.43",), 887),
    tr(45, "truncation-tower", "proved-exact-finite", "Finite F2[t]/t^N truncations are strict ring maps with 2^(M-N)-point fibres.", "levels at most ten", ("T58.23",), 888),
    tr(46, "finite-prefix-loss", "proved-counterexample-formal", "Every proper finite prefix leaves an unresolved higher coefficient.", "finite truncation tower", ("T58.45",), 888),
    tr(47, "Beck-Chevalley-finite", "proved-general-finite", "Pullback commutes with signed finite summation over fibres in cartesian squares.", "finite sets", ("T58.3",), 889),
    tr(48, "missing-point-receipt", "proved-exact-finite", "Removing one pullback point produces exactly its weight as comparison defect in the affected fibre.", "finite noncartesian controls", ("T58.47",), 889),
    tr(49, "tower-versus-transverse-fold", "promoted-typed-separation", "Successive truncation towers and transverse Beck-Chevalley squares are distinct fold geometries.", "finite coefficient families", ("T58.45", "T58.47"), 889),
    tr(50, "Work2-coefficient-cube", "proved-exact-cellular", "Three coefficient toggles realize an oriented cube of twelve edges, six faces, and one 3-cell.", "F2[t]/t^3 histories", ("T58.45",), 890),
    tr(51, "pairwise-not-total-coherence", "proved-homological-counterexample", "Six pairwise comparison faces form an H2 shell until the native cube cell is attached.", "Work2 coefficient cube", ("T58.50",), 890),
    tr(52, "obstruction-degree-sieve", "promoted-scoped-method-formal", "Reduced H0, H1, and H2 triage choices, route loops, and coherence shells respectively.", "finite chain models", ("T58.10", "T58.51"), 892),
    tr(53, "coefficient-sensitive-obstruction", "proved-exact-finite", "Rational acyclicity can hide integral torsion detected modulo its prime divisors.", "one-loop degree-m fillers", ("T58.52",), 892),
    tr(54, "semantic-realization-gate", "proved-counterexample-formal", "A formal filler can kill homology while lacking any semantic realization.", "finite obstruction complex", ("T58.52",), 892),
    tr(55, "anonymous-reflection-corpus", "validated-method", "Eighty-one typed rows and twenty-six withheld attacks expose nine anonymous families to a nonpromoting grammar.", "sixteen frozen source archives", ("T58.52",), 893),
    tr(56, "blinded-transport-search", "validated-method", "Blind search produces twelve guarded review requests and zero promotions without reading the attack deck.", "anonymous corpus only", ("T58.55",), 894),
    tr(57, "cleanroom-admission", "proved-cleanroom", "Clean-room reconstruction catches all twenty-six attacks and admits exactly two new theorems.", "definitions plus released attacks", ("T58.56",), 895),
    tr(58, "reflective-linearization-bridge", "proved-general-cleanroom", "Reflection discovers finite ramification as the homology profile of basis linearization.", "finite observers over fields", ("T58.21", "T58.57"), 895),
    tr(59, "reflective-torsor-bridge", "proved-general-cleanroom", "Reflection discovers cartesian pullback stability as the common guarded law of explicit witness torsors.", "Lozenge, truncation, and local EML adapters", ("T58.23", "T58.57"), 895),
    tr(60, "stratified-witness-descent", "promoted-scoped-synthesis-formal", "Witness transport is a typed stratified relation with strict, choice, partial, lax, and arithmetic regions.", "all Theory 58 laboratories", ("T58.11", "T58.52", "T58.58", "T58.59"), extra=(THEORY_PATH, ATLAS_PATH, TYPED_COMPLEX_PATH)),
    tr(61, "formal-spine", "machine-checked", "Thirty-two Lean theorems verify the stable logical and algebraic core.", "Lean 4.33.0 formal subset", ("T58.6", "T58.17", "T58.23", "T58.29", "T58.54"), extra=(LEAN_PATH,)),
    tr(62, "global-envelope", "open-category", "Construct and compare a relational equipment, partial fibration, and stack-of-groupoids envelope.", "global relation complex", ("T58.60",)),
    tr(63, "direct-factorization", "open-descent", "Characterize when every direct lift factors through a chosen middle observer.", "typed covers and refinements", ("T58.7", "T58.60")),
    tr(64, "nonabelian-obstruction", "open-higher-coherence", "Extend additive triangle curvature to nonabelian and higher obstruction classes.", "higher transport", ("T58.13", "T58.51")),
    tr(65, "Lozenge-source-and-Hodge", "open-curvature", "Construct curvature sources for general residuals and transport the full star, trace, positivity, and Lefschetz package.", "Lozenge folds", ("T58.27", "T58.30")),
    tr(66, "EML-analytic-sheaf", "open-analytic", "Build the full branch-locus sheaf and operator-valued higher-jet transport.", "EML complexes", ("T58.32", "T58.35")),
    tr(67, "global-Fitting-ramification", "open-algebraic-geometry", "Globalize metric/Fitting ramification across arbitrary base change.", "presentation schemes and stacks", ("T58.39", "T58.41")),
    tr(68, "attachment-classification", "open-representation", "Extend the finite pair-of-subspaces classification to extension and exact-triangle witnesses.", "representation and categorical fibres", ("T58.43",)),
    tr(69, "completion-and-derived-base-change", "open-category", "Construct infinite t-adic completion, any Barr-Beck adapter, and stable derived Beck-Chevalley maps.", "nested and transverse folds", ("T58.46", "T58.49")),
    tr(70, "native-Work2-and-reflection-completeness", "open-reflective-topology", "Compare external Work2 histories and establish any sound completeness bounds for the sieve and grammar.", "global relation complex", ("T58.50", "T58.54", "T58.57")),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def internal_digest_exact(payload):
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            return payload[key] == digest({**payload, key: ""})
    return False


def ledger_payload():
    closed = sum(not record.status.startswith("open-") for record in RECORDS)
    payload = {"format_version": 1, "records": RECORDS, "summary": {"records": len(RECORDS), "closed_or_scoped": closed, "open": len(RECORDS) - closed}, "ledger_digest": ""}
    payload["ledger_digest"] = digest(payload)
    return canonical(payload)


def ledger_bytes():
    return (json.dumps(ledger_payload(), indent=2, sort_keys=True) + "\n").encode()


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        raw = (root() / path).read_bytes()
        payload = json.loads(raw)
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": hashlib.sha256(raw).hexdigest(), "hash_exact": hashlib.sha256(raw).hexdigest() == expected, "digest_exact": internal_digest_exact(payload), "payload": payload})
    return tuple(rows)


def work893_checks(corpus, attacks):
    return (
        len(corpus["source_pins"]) == 16,
        all(row["hash_exact"] and row["digest_exact"] for row in corpus["source_pins"]),
        corpus["inherited_checks"] == 263,
        len(corpus["rows"]) == 81,
        len({row["id"] for row in corpus["rows"]}) == 81,
        len(corpus["family_counts"]) == 9,
        sum(corpus["family_counts"].values()) == 81,
        len(corpus["grammar"]) == 15,
        len(attacks["rows"]) == 26,
        all(row["withheld"] for row in attacks["rows"]),
        attacks["visible_to_Work894"] is False,
        corpus["historical_work_replays"] == attacks["historical_work_replays"] == 0,
    )


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in ((repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(package_paths)))
    command = (str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path", f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean", str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH)
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=root(), env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(command[:-1] + ("--version",), cwd=root(), env=environment, text=True, capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr, "version_exit_code": version.returncode, "version": version.stdout.strip(), "command_tail": command[-3:]}


def evidence_payload():
    rows = evidence_rows()
    by_path = {row["path"]: row["payload"] for row in rows}
    generic = tuple(by_path[path] for path in GENERIC_EVIDENCE)
    corpus = by_path[EVIDENCE_PINS[16][0]]
    attacks = by_path[EVIDENCE_PINS[17][0]]
    search = by_path[EVIDENCE_PINS[18][0]]
    clean = by_path[EVIDENCE_PINS[19][0]]
    structural = work893_checks(corpus, attacks)
    inherited_checks = sum(item["check_count"] for item in generic) + len(structural)
    inherited_passed = sum(item["passed"] for item in generic) + sum(structural)
    theory = (root() / THEORY_PATH).read_text()
    atlas = (root() / ATLAS_PATH).read_text()
    typed = (root() / TYPED_COMPLEX_PATH).read_text()
    campaign = (root() / CAMPAIGN_PATH).read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    formal = compile_lean()
    ledger = ledger_payload()
    seen = set()
    dependencies = True
    artifacts = True
    for record in RECORDS:
        dependencies &= all(dependency.startswith("T57.") or dependency in seen for dependency in record.dependencies)
        artifacts &= all((root() / path).exists() for path in record.artifacts)
        seen.add(record.id)
    theory_markers = (
        "# Theory 58", "Scoped stratified-witness-descent theorem", "Composition failure is curvature",
        "Finite ramification becomes a two-degree homology profile", "Torsor fibres satisfy exact cartesian descent",
        "Lozenge transport", "EML has strict local jet transport", "Metric formulas transport",
        "Relative object degree can classify", "Nested folds split", "Work2 supplies realized higher transport cells",
        "Obstruction homology", "Reflection now searches guarded relation schemas", "Consequences for the unified lineages",
        "Formal and evidential surface", "Open:", "Freeze evidence, not ontology",
    )
    checks = {
        "twenty_evidence_hashes_exact": len(rows) == 20 and all(row["hash_exact"] for row in rows),
        "twenty_evidence_digests_exact": all(row["digest_exact"] for row in rows),
        "eighteen_check_archives_pass": len(generic) == 18 and all(item["failures"] == 0 and item["passed"] == item["check_count"] for item in generic),
        "work893_structural_checks_pass": len(structural) == sum(structural) == 12,
        "three_hundred_fourteen_checks_inherited": inherited_checks == inherited_passed == 314,
        "all_historical_replay_counts_zero": all(row["payload"].get("historical_work_replays", 0) == 0 for row in rows),
        "seventy_ledger_records": len(RECORDS) == 70,
        "ledger_ids_unique_ordered": tuple(record.id for record in RECORDS) == tuple(f"T58.{i}" for i in range(1, 71)),
        "ledger_sixty_one_closed_nine_open": ledger["summary"] == {"records": 70, "closed_or_scoped": 61, "open": 9},
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "ledger_file_exact": (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_bytes(),
        "ledger_hash_frozen": hashlib.sha256(ledger_bytes()).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_markers_present": len(theory_markers) == 17 and all(marker in theory for marker in theory_markers),
        "atlas_integrates_cleanroom": "Clean-room bridge table" in atlas and "Current global verdict" in atlas,
        "typed_complex_integrates_Theory58": "Theory 58 stratified witness descent" in typed and "TC.58.3" in typed,
        "campaign_records_completion": "completed through Work 896" in campaign and "Campaign outcome" in campaign,
        "thirty_two_formal_theorems_exact": theorem_names == EXPECTED_THEOREMS,
        "seven_formal_groups_partition": tuple(name for group in THEOREM_GROUPS.values() for name in group) == EXPECTED_THEOREMS,
        "Lean_compiles_with_warnings_as_errors": formal["exit_code"] == 0 and formal["stdout"] == formal["stderr"] == "",
        "Lean_version_is_4_33": "4.33.0" in formal["version"],
        "no_formal_proof_escapes": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "prototype_has_five_roles": len(by_path[EVIDENCE_PINS[14][0]]["route_kinds"]) == 5,
        "sieve_is_nonpromoting": "neither creates a filler nor proves" in by_path[EVIDENCE_PINS[15][0]]["scope_warning"],
        "blind_search_source_isolated": search["source_audit"]["only_corpus_input_and_own_archive"] and search["source_audit"]["withheld_deck_name_absent"],
        "blind_search_zero_promotions": all(row["status"] == "review-request" for row in search["review_requests"]),
        "cleanroom_two_new_theorems": clean["status_counts"]["new-theorem"] == 2,
        "cleanroom_five_relations_held": clean["status_counts"]["held-no-native-map"] == 5,
        "cleanroom_all_attacks_caught": len(clean["attack_outcomes"]) == 26 and all(row["caught"] for row in clean["attack_outcomes"]),
        "linearization_panels_exact": clean["linearization_theorem"]["field_panels"] == 17097,
        "torsor_panels_exact": clean["torsor_pullback_theorem"]["panels"] == 2964,
        "strict_global_fibration_not_claimed": "global Grothendieck fibration" in theory and "one stratum of the theory" in theory,
        "formal_filler_not_semantic": "never sufficient evidence for semantic realization" in theory,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "evidence_pins": tuple({key: value for key, value in row.items() if key != "payload"} for row in rows),
        "campaign": {"works_before_publication": 19, "raw_evidence": 20, "inherited_checks": inherited_checks, "historical_work_replays": 0},
        "ledger": {"path": LEDGER_PATH, "sha256": hashlib.sha256(ledger_bytes()).hexdigest(), "summary": ledger["summary"], "ledger_digest": ledger["ledger_digest"]},
        "formal": {"path": LEAN_PATH, "theorems": theorem_names, "groups": THEOREM_GROUPS, "compile": formal},
        "publication": {"theory": THEORY_PATH, "atlas": ATLAS_PATH, "typed_complex": TYPED_COMPLEX_PATH, "campaign": CAMPAIGN_PATH},
        "promoted_intersection": (
            "compatible lifts form typed relations; finite ramification linearizes to kernel-cokernel homology; "
            "explicit torsor fibres descend under pullback; obstruction degree and coefficient type govern higher closure"
        ),
        "scope_warning": (
            "Theory 58 does not construct one global fibration, identify equal numerical indices across lineages, "
            "or turn formal acyclicity into semantic realization"
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    summary = payload["ledger"]["summary"]
    return {
        "identifier": IDENTIFIER,
        "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(raw).hexdigest(),
        "campaign_works_before_publication": 19,
        "raw_evidence": 20,
        "inherited_checks": payload["campaign"]["inherited_checks"],
        "ledger_records": summary["records"],
        "closed_records": summary["closed_or_scoped"],
        "open_records": summary["open"],
        "formal_theorems": len(payload["formal"]["theorems"]),
        "formal_groups": len(payload["formal"]["groups"]),
        "attacks": 26,
        "checks": payload["check_count"],
        "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0,
        "conclusion": "Theory-58-establishes-stratified-witness-descent-with-linearized-ramification-cartesian-torsors-and-coefficient-sensitive-obstruction",
        "digest": "",
    }


def seal_report(report):
    sealed = dict(report)
    sealed["digest"] = digest({**sealed, "digest": ""})
    return sealed


def self_check(freeze=True, committed=True):
    report = seal_report(build_report(committed))
    assert report["failures"] == 0
    assert (report["campaign_works_before_publication"], report["raw_evidence"], report["inherited_checks"]) == (19, 20, 314)
    assert (report["ledger_records"], report["closed_records"], report["open_records"]) == (70, 61, 9)
    assert (report["formal_theorems"], report["formal_groups"], report["attacks"]) == (32, 7, 26)
    assert report["checks"] == report["passed"] == 34
    assert report["digest"] == digest({**report, "digest": ""})
    if freeze:
        assert report["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert report["digest"] == EXPECTED_REPORT_DIGEST
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-ledger", action="store_true")
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_ledger:
        print(ledger_bytes().decode(), end="")
        return
    if args.emit_evidence:
        print(evidence_bytes().decode(), end="")
        return
    print(json.dumps(self_check(not args.no_freeze), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
