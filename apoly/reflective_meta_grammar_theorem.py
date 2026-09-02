"""Work 795: Theory 53 publication checker and theorem-ledger generator."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re


IDENTIFIER = "Coh_poly/work795-reflective-meta-grammar-theorem/v1"
ARCHIVE_PATH = "evidence/reflective-meta-grammar-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-53.json"
EXPECTED_ARCHIVE_SHA256 = "2937bd944d6ba9353a9d80c22a0ce678f73fa765183a5bb9eb5ecd56288d69bf"
EXPECTED_LEDGER_SHA256 = "5d39078bdb5f92ecb86419343b8a696852bc2a2ccdb27876d1aa23858e2c48fe"
EXPECTED_REPORT_DIGEST = "084dc21d3db4ddab111c5b8d87173cb7bfb32f3106c094f95337f991a79d2b63"

WORK_HASHES = (
    "015e185b1479573ea3f51f8e0c4208e140fc138cef58c302de7c65f110dc55e9",
    "1d9446ff57f7f0432017913bea3d5dce5a69b0f480c4074df3c6db5e4c802844",
    "b9ad1ee8923b84739c67a9c8616d1568b5a9b3eede9a538b58346d25905309ab",
    "16301f5b4cfeb84f862a1afaefab6dd78a49548d31b1685f6b4741bff210c995",
    "1e363466c9e10065514be904186b099fba0141ebaee6b5c4925dc675caf15a45",
    "406b2b890daae9e38899e413282f0ec7cf33cc8cdd1d168ab4c2e755700dd89c",
    "ebea49b199d1e9cd9dff08f465d03f9ada720712f37c118a13cc131b62fd611a",
    "5ab00c0776c16c566c2d6bf03e7ab902f2d3785a1a0fea1bc6b4fc729d69f129",
    "88a9a5ffc0409c3d2e5a7153295d0497776beb2d42aacd5e999ee76e8c1ac97e",
    "41704fde6590873f1aadb2a983d44eca88c0ea1250d48157053cfd6ca4532f1c",
    "45a1dabe242705d0b1eb08208e2a56261557ae8e881a12eda92828904534d5b7",
    "46bfed33778482d4028f59bc025603145877412f216aaae21d51627ece3d418c",
    "8ad6b594a81aa4263c2401c8c7d717be820c34ff9336b27ce2db33c3223bc6c1",
    "05ac7aa2875752bc47272bf54737a3b323d16d3f95d76cdcba66f039c7827556",
    "5242c3453870423b90200ac4b22472bb670c23fbb965c7210bd0d04d76153e80",
    "659cae587ae10c00ede7cee7130c8e916a4fe17872f8efe102800332fc7055c4",
    "f5252965c6de377b916e017fbafb97c1b855f647eac5ead5be1cfab13a9ee180",
    "a8c5a4dbaf4c6867936664644678e954641b9cf3bb6b03c11becdfa0276b24a1",
)

EVIDENCE_NAMES = (
    "reflective-meta-grammar-charter-v1", "observer-meta-grammar-v1",
    "arbitrary-separator-chart-v1", "typed-path-groupoid-grammar-v1",
    "lazy-geometric-chart-v1", "parallel-route-enumerator-v1",
    "typed-residual-signatures-v1", "minimal-linear-residual-completion-v1",
    "cross-category-residual-completion-v1", "weighted-route-attribution-v1",
    "pareto-observer-fingerprints-v1", "path-groupoid-homological-sieve-v1",
    "monomial-branch-residual-completion-v1", "cellular-calculus-systems-v1",
    "transfer-path-integral-fold-v1", "blind-reflective-grammar-search-v1",
    "reflective-grammar-cleanroom-v1", "reflective-meta-grammar-formal-v1",
)

EVIDENCE_HASHES = (
    "af5500b45665e5f41c2c1d97bedd1e6d79e7b58466134832a4d6a56eaa3d4cd9",
    "8cfc435a36b0547d11c8cf03dc1e13116090085458a682669b6a57adf604c7b0",
    "607629181835a822e24286fee109adc1bde18253225c276d48ae49f4b65869e1",
    "54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50",
    "9bb62a26416759eec5b6472284d4a9d45c0572ad7d1b2de8e5b3f868154da314",
    "08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73",
    "122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7",
    "b3cea2807808cedec20b516dcd9c3a2d25a447098311f4ed06a0839e39ff590b",
    "ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45",
    "aceeb7459eec70cef48963230ef1ff7fee2833d9d5474b1f6d264234a9adbb98",
    "3c60ad6d023b8789709094a002b2196b62a4899022b8b3ece75953f011ef1808",
    "94e05f50399f1effc844cb8cc6fce90805e1bc7edafe933b6364047f2e17ea39",
    "6cb4604d85261116e305652081f0da7ed5a1413d54ab8e4b70c3fa37b4cac624",
    "d4754a0dc5966e664d60953d899c531159ceea99ac4b14fba8f1ddcf2790bef9",
    "6747ccc8c47f165cb23e4b43b9f34aa113eff6df89cb034aba7f1c655c907e9c",
    "9dbf2ee8326f3244a984a54811fa3ef779f61a3517417c80235c5580db90f97f",
    "7a7f9d6d3409b44f8b08b5554dcace50cf5733d0144a484121d23c6b8762f77c",
    "6c1e42dfca97c3c7ec22cd1c066a1ebaee14f65dc3e5d320b6c6ef92017c2c13",
)

MODULE_PATHS = (
    "apoly/reflective_meta_grammar_charter.py", "apoly/observer_meta_grammar.py",
    "apoly/arbitrary_separator_chart.py", "apoly/typed_path_groupoid_grammar.py",
    "apoly/lazy_geometric_chart.py", "apoly/parallel_route_enumerator.py",
    "apoly/typed_residual_signatures.py", "apoly/minimal_linear_residual_completion.py",
    "apoly/cross_category_residual_completion.py", "apoly/weighted_route_attribution.py",
    "apoly/pareto_observer_fingerprints.py", "apoly/path_groupoid_homological_sieve.py",
    "apoly/monomial_branch_residual_completion.py", "apoly/cellular_calculus_systems.py",
    "apoly/transfer_path_integral_fold.py", "apoly/blind_reflective_grammar_search.py",
    "apoly/reflective_grammar_cleanroom.py", "apoly/reflective_meta_grammar_formal.py",
)

MODULE_HASHES = (
    "7db3ce5b3edbe4e89984426eed1a193a630319336f0565d40534ba3b499c9b8b",
    "2f60dbcf9b5d576d48f2f827d3e3d7baaef80ac94b6474b9143ef144fb533ea0",
    "83bb61ebf91d168ae6fb99d5257828bb3d6ce9661b53406898b758d7035d4d42",
    "066a7b00b65ffb9039aa418610a34357e195f1bad90e5d782c97e610dd4c9b9b",
    "b7a923467778f8e6edcab4f5ed0482309c7704f5f0ad8f98f592b812fea560f6",
    "ff6943196b897dd4ab9fe45f46c74c8a9dcf9d7e74b361546f26f0b25c5d1fdb",
    "0f87ea02f006ec871ad7ab8cb5c76de0b8e9394ff96667a588b64aaed68036a2",
    "c72e171f4cb74bc59e0fc83faaeddcc52d3bc7a69ee6f312b27006e9e8ec6cd2",
    "c1e19d7c2a49339be13abdfb00a49634f578f303449f71add09329a0e9644eb0",
    "74707ad9dec7351571bf8186e421ee0f306e50308c4504cb5c283d80f698f880",
    "4a4bbd51eecc9ca0d0314010cf31fe543346bd30c3043a505aacbd4c4919adcf",
    "33a106fd1c849b17066f409bd00500a4ebe36549aab0ccb14393efc4541b1d29",
    "eb422ecb98c4497a70e4d900bd625247d123d8b8c6fd1252b954c5f92d7d8703",
    "b1dd202f3e57c95994e0ac4da02c2ccba513bb795d058cde313b1ef94c188bf0",
    "7fe5f01368121df72ec271c6488654369d49e49de25124ed4e6b849ff289934e",
    "e0a8c15b6b33ff7a4f5c7fe430dff1adeb93250fd38d45459bec4b0c63f04f76",
    "3ad6f26030f5a09c5f341a9526d1d0db31714b9806c05b1ca01698ae6f019e5d",
    "3c5e38a6861242f877e9c55f71f55d2677dc86621a8e034c00c9c256bd2390b4",
)

DOC_PINS = (
    ("theory-53.md", "065947ed63c9196c6eceb0821028e48f49a0b89679aaf802a561685576e66429"),
    ("reflective-meta-grammar-observer-atlas.md", "43c0c7d01a292ea55043a167922a61fd882f431674a97d41d93a6b62e4f40330"),
    ("reflective-geometric-meta-grammar.md", "dfbdc1710ee883e2247cff76edd9bb8b47423b72693b1c2111bee5d18bd5200b"),
    ("typed-complex.md", "8117e3c69257964f3c03d94048fb856a4e99a8d1398e4847fdc03648fd60cf63"),
    ("operation-fold-geometry.md", "f3e0d6df5f2ecfc52693b7ab4a2cf254cd7bfc8260d89356f9e964bfc9389940"),
    ("geometric-relation-chart.md", "cba78467f3066fde90067ded79be6abc099b48108518ad61e8870cfbcf05a3c3"),
    ("smooth-weighted-relation-chart.md", "f672bcd9f3ae28cd98752b642ccc10f6c525bbc8af564388552d0477ebc0e2e0"),
    ("distortion-associahedral-atlas.md", "113d0bcada5f2de4da4c834ba93d880e8e1849a4f5d7a055f3faa3eed007e0e0"),
    ("env-lean/EnvLean/ReflectiveMetaGrammar.lean", "57091179efa0f5ee3e6fcedf772c1990e9aeb009c38b98d02f8b8e5d13c946e9"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class TheoremRecord:
    id: str
    kind: str
    status: str
    statement: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def tr(number, kind, status, statement, scope, dependencies=(), work=None):
    artifacts = () if work is None else (
        f"work-{work}.md", f"evidence/{EVIDENCE_NAMES[work - 777]}.json",
    )
    return TheoremRecord(f"T53.{number}", kind, status, statement, scope, tuple(dependencies), artifacts)


RECORDS = (
    tr(1, "reflective-charter", "promoted-definition", "A reflective chart item retains support, arbitrary separator, types, guards, observer packet, path representation, residual, and provenance.", "declared Theory 53 grammar", work=777),
    tr(2, "meta-grammar-productions", "promoted-definition", "Nine extensible production families act on typed observer packets.", "finite declared production registry", ("T53.1",), 777),
    tr(3, "adversarial-boundary", "verified-control-set", "Sixteen mutations delimit typing, descent, jets, transport, ranking, and promotion.", "frozen campaign controls", ("T53.1",), 777),
    tr(4, "observer-meta-grammar", "proved-bounded", "All 25 Theory 52 observers and 25 adapters embed in the typed production grammar.", "frozen Theory 52 atlas", ("T53.2",), 778),
    tr(5, "observer-feedback-core", "proved-graph", "The observer graph has one nontrivial SCC containing ETP cell, typed relation, cycle space, and holonomy.", "25-node directed graph", ("T53.4",), 778),
    tr(6, "coefficient-separation", "promoted-boundary", "Additive, linear, permutation, and proof-groupoid coefficients share an interface without becoming one sort.", "declared coefficient registry", ("T53.4",), 778),
    tr(7, "arbitrary-separator-gluing", "proved-bounded", "Natural join and hiding are elimination-order independent across arbitrary separators.", "five fixtures and 58 orders", ("T53.1",), 779),
    tr(8, "rank-skip-separation", "proved-counterexample", "A semantic rank skip is not an iterated differential.", "depths two through eight", ("T53.7",), 779),
    tr(9, "paired-phantom-repair", "proved-bounded", "Paired cylinders give square-zero acyclic incidence repair while one-sided repairs fail.", "seven rank-skip depths", ("T53.8",), 779),
    tr(10, "typed-path-grammar", "proved-bounded", "Composition, inversion, whiskering, and filling are type-safe in four coefficient categories.", "finite path grammar panels", ("T53.6",), 780),
    tr(11, "root-relative-filling", "proved-family", "A degree-d root boundary fills in the sheet representation only after the d-fold loop.", "tested root-sheet representations", ("T53.10",), 780),
    tr(12, "potential-flatness", "proved-bounded", "Potential square, pentagon, and hexagon transports have identity holonomy; a shear mutation does not.", "four finite loop fixtures", ("T53.10",), 780),
    tr(13, "lazy-chart-packing", "proved-bounded", "Twenty binary choices pack 2^20 derivations into 21 chart items.", "finite independent-choice grammar", ("T53.1",), 781),
    tr(14, "higher-coherence-packing", "proved-bounded", "Cubical subset states retain all independent rewrite orders without enumerating n! histories.", "finite independent rewrites", ("T53.13",), 781),
    tr(15, "virtual-indexed-support", "proved-bounded", "A billion-instance support remains symbolic while one local tile materializes.", "single virtual family fixture", ("T53.13",), 781),
    tr(16, "parallel-route-enumeration", "proved-bounded-independent", "Two enumerators agree on 106 routes, four parallel groups, and one cycle.", "length at most eight in the frozen grammar", ("T53.10", "T53.13"), 782),
    tr(17, "additive-residual-cocycle", "proved-general-formal", "Linear residuals obey the twisted composition cocycle.", "rings and compatible linear contexts", ("T53.10",), 783),
    tr(18, "group-residual-cocycle", "proved-general-formal", "Group residuals obey the conjugated nonabelian composition law.", "arbitrary groups", ("T53.10",), 783),
    tr(19, "typed-residual-families", "promoted-synthesis", "Eight residual families share comparison syntax but retain native algebra.", "declared residual registry", ("T53.6", "T53.17", "T53.18"), 783),
    tr(20, "minimal-linear-completion", "proved-general-formal", "The least intermediate dimension of a linear residual completion is rank delta.", "finite-dimensional linear maps", ("T53.17",), 784),
    tr(21, "context-relative-residual", "proved-counterexample", "Postcontext can lower residual rank, so minimal completion is context-relative.", "six finite context panels", ("T53.20",), 784),
    tr(22, "witness-invariant-fibration", "promoted-synthesis", "Based witnesses recover alternatives while invariant quotients compare them.", "eight coefficient settings", ("T53.19",), 785),
    tr(23, "invariant-collisions", "proved-controls", "Trace/determinant, cycle type, and cardinality shadows do not generally reconstruct based residuals.", "1,073 exact lenses", ("T53.22",), 785),
    tr(24, "weighted-route-attribution", "proved-bounded", "Inside/outside first derivatives equal brute-force route attribution.", "84 derivative panels", ("T53.13",), 786),
    tr(25, "weighted-route-Hessian", "proved-bounded", "Second route derivatives recover interactions and positive log-weight covariance.", "1,008 second-derivative panels", ("T53.24",), 786),
    tr(26, "observer-hitting-sets", "proved-bounded", "Seventeen observers have 32 minimum hitting sets of size seven on twelve collision families.", "frozen collision tournament", ("T53.19",), 787),
    tr(27, "Pareto-nonscalarization", "proved-formal-control", "A nondominated observer fingerprint need not be selected by any positive linear scalarization.", "explicit three-point fixture", ("T53.26",), 787),
    tr(28, "homological-sieve", "promoted-method", "Homology selects independent cycle probes but never certifies flat transport.", "five graphs and ten words", ("T53.10",), 788),
    tr(29, "H1-trivial-holonomy", "proved-counterexample-formal-shadow", "A commutator is H1-trivial yet can have nonidentity GL2 or permutation holonomy.", "explicit path-groupoid representations", ("T53.28",), 788),
    tr(30, "representation-relative-attachment", "promoted-scoped", "Every nonempty H1-trivial attaching word escalates to its typed representation test.", "finite sieve plus general attachment rule", ("T53.28", "T53.29"), 788),
    tr(31, "monomial-normalization-packet", "proved-family", "For y^d=x^m, normalization has gcd(d,m) branches with uniform inertia length d/g.", "complex monomial plane curves", ("T53.19",), 789),
    tr(32, "discriminant-residual-completion", "proved-conditional-family-formal-arithmetic", "Discriminant order equals normalized ramification plus twice delta.", "standard monomial normalization/discriminant formulas", ("T53.31",), 789),
    tr(33, "branch-intersection-delta", "proved-conditional-family", "Delta splits into intrinsic branch delta and pairwise branch intersections.", "complex monomial plane curves", ("T53.31",), 789),
    tr(34, "cellular-Stokes", "proved-bounded", "Cellular boundary/coboundary pairing satisfies finite Stokes identities.", "six oriented finite complexes", ("T53.8",), 790),
    tr(35, "cellular-integrability", "proved-finite-and-formal-criterion", "A 1-cochain is exact iff it is closed and every complete H1 period vanishes.", "finite connected cellular cochains with complete period basis", ("T53.28", "T53.34"), 790),
    tr(36, "affine-solution-fiber", "proved-general-formal", "Solutions of df=alpha form an affine fiber over ker d.", "linear cellular systems", ("T53.35",), 790),
    tr(37, "calculus-fold-naturality", "proved-bounded", "Chain/cochain folds preserve Stokes pairings exactly when their naturality squares commute.", "25 form-descent and 45 pairing panels", ("T53.34",), 790),
    tr(38, "transfer-lumpability", "proved-finite", "TQ=QB is the exact finite transfer-fold gate.", "four-state polynomial transfer fixture", ("T53.17",), 791),
    tr(39, "path-integral-EML-jets", "proved-finite", "A lumpable fold preserves the full path polynomial and all formal exponential-action jets.", "56 path panels and six moment rows", ("T53.38",), 791),
    tr(40, "iterated-residual-telescope", "proved-general-formal", "A^nQ-QB^n is the sum of all propagations of AQ-QB.", "every unital associative ring", ("T53.17", "T53.38"), 791),
    tr(41, "quotient-dynamics-spectrum", "proved-finite", "The quotient convergence mode is 3^-n and its characteristic polynomial factors the microscopic one.", "one four-to-two state quotient", ("T53.38",), 791),
    tr(42, "blinded-reflective-search", "validated-method", "Three label-blind typed grammars surface heldout-stable opaque review requests without promotion.", "28,830 integer, 192 Boolean, and 108 word queries", ("T53.24", "T53.26", "T53.28"), 792),
    tr(43, "plural-search-reservoir", "validated-method", "A bounded short-exact reservoir retains useful candidates hidden by one Pareto order.", "Work 792 review queue", ("T53.27", "T53.42"), 792),
    tr(44, "independent-reconstruction", "proved-cleanroom", "Eleven opaque candidates reconstruct as three mathematical families and all sixteen attacks are caught.", "standard-library clean room", ("T53.3", "T53.32", "T53.35", "T53.40", "T53.42"), 793),
    tr(45, "formal-meta-grammar-spine", "proved-Lean", "Twenty-eight Lean theorems formalize the stable algebraic spine without proof escapes.", "Lean 4.33.0", ("T53.17", "T53.18", "T53.20", "T53.35", "T53.40", "T53.44"), 794),
    tr(46, "general-residual-universality", "open-category", "Characterize canonical or minimal residual completion beyond finite-dimensional linear maps.", "broader coefficient categories", ("T53.19", "T53.22")),
    tr(47, "global-relation-stack", "open-unification", "Determine whether the global relation object is a typed 2-category, stack, fibration, or hybrid.", "all active lineages", ("T53.4", "T53.22", "T53.30")),
    tr(48, "scalable-incidence-chart", "open-algorithm", "Scale arbitrary-separator packing to native incidence hypergraphs and real workloads.", "external charts and compiler benchmarks", ("T53.7", "T53.13", "T53.16")),
    tr(49, "higher-homological-sieve", "open-topology", "Add local coefficients, spectral sequences, or persistent path-groupoid representations.", "global relation complexes", ("T53.28", "T53.30")),
    tr(50, "general-ramification-monodromy", "open-singularity", "Extend the monomial completion through conductor, different, inertia, and nearby cycles.", "broader singularities and finite covers", ("T53.31", "T53.32", "T53.33")),
    tr(51, "differential-graded-object-dimension", "open-calculus", "Build DGA/sheaf-valued object-per-dimension systems with Stokes integration and boundary problems.", "general cellular ring diagrams", ("T53.34", "T53.35", "T53.36")),
    tr(52, "continuous-path-dynamics", "open-analysis-dynamics", "Extend transfer folds to continuous path measures, spectra, zeta functions, and attractor partitions.", "continuous and chaotic systems", ("T53.39", "T53.40", "T53.41")),
    tr(53, "guarded-EML-superoptimization", "open-analytic-compiler", "Test lazy EML refinement with branch semantics, approximation error, and hardware extraction.", "real workloads", ("T53.15", "T53.39", "T53.42")),
    tr(54, "enriched-ETP-rank-skip", "open-higher-category", "Upgrade representation-relative ETP to enriched polygraphs with arbitrary-rank attachment.", "general path groupoids and higher cells", ("T53.8", "T53.9", "T53.30")),
    tr(55, "metric-associahedral-amplituhedron", "open-positive-metric", "Relate retained metric defects and coherence transport to genuine amplituhedron residues.", "positive geometry and realizations", ("T53.14", "T53.25", "T53.27")),
    tr(56, "derived-solution-systems", "open-derived", "Treat nonlinear and differential-algebraic systems by derived solution spaces and obstruction towers.", "systems of equations", ("T53.35", "T53.36", "T53.46")),
    tr(57, "external-reflective-corpus", "open-discovery", "Run the grammar on genuinely unknown external mathematics with independent adjudication.", "unseen corpora", ("T53.42", "T53.43", "T53.44")),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def ledger_payload():
    closed = tuple(row for row in RECORDS if not row.status.startswith("open-"))
    opened = tuple(row for row in RECORDS if row.status.startswith("open-"))
    payload = {
        "format_version": 1,
        "theory": "Theory 53",
        "title": "Reflective geometric meta-grammars and typed residual completion",
        "records": RECORDS,
        "summary": {"records": len(RECORDS), "closed_or_scoped": len(closed), "open": len(opened)},
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2, sort_keys=True) + "\n").encode()


def all_source_pins():
    works = tuple((f"work-{number}.md", value) for number, value in zip(range(777, 795), WORK_HASHES))
    evidence = tuple((f"evidence/{name}.json", value) for name, value in zip(EVIDENCE_NAMES, EVIDENCE_HASHES))
    modules = tuple(zip(MODULE_PATHS, MODULE_HASHES))
    return works + evidence + modules + DOC_PINS


def source_rows():
    rows = []
    for path, expected in all_source_pins():
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def archive_body(row):
    return row.get("report", row)


def evidence_payload():
    pins = source_rows()
    archives = tuple(json.loads((root() / f"evidence/{name}.json").read_text()) for name in EVIDENCE_NAMES)
    bodies = tuple(archive_body(row) for row in archives)
    theory = (root() / "theory-53.md").read_text()
    atlas = (root() / "reflective-meta-grammar-observer-atlas.md").read_text()
    lean = (root() / "env-lean/EnvLean/ReflectiveMetaGrammar.lean").read_text()
    ids = tuple(row.id for row in RECORDS)
    positions = {identifier: index for index, identifier in enumerate(ids)}
    dependencies_ordered = all(
        dependency in positions and positions[dependency] < index
        for index, row in enumerate(RECORDS) for dependency in row.dependencies
    )
    artifacts_exist = all((root() / artifact).exists() for row in RECORDS for artifact in row.artifacts)
    ledger_raw = ledger_bytes()
    ledger_committed = (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_raw
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    inherited_checks = sum(body["check_count"] if "check_count" in body else body["checks"] for body in bodies)
    checks = {
        "sixty_three_source_pins_exact": len(pins) == 63 and all(row["exact"] for row in pins),
        "eighteen_evidence_archives": len(archives) == 18,
        "all_archives_pass": all(body["failures"] == 0 for body in bodies),
        "two_hundred_eighty_eight_inherited_checks": inherited_checks == 288,
        "all_inherited_checks_pass": sum(body["passed"] for body in bodies) == 288,
        "eighteen_work_titles": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(777, 795)),
        "fifty_seven_ledger_records": len(RECORDS) == 57,
        "record_ids_sequential": ids == tuple(f"T53.{number}" for number in range(1, 58)),
        "record_ids_unique": len(set(ids)) == 57,
        "dependencies_resolve_backward": dependencies_ordered,
        "all_declared_artifacts_exist": artifacts_exist,
        "forty_five_closed_or_scoped": sum(not row.status.startswith("open-") for row in RECORDS) == 45,
        "twelve_open_reopenings": sum(row.status.startswith("open-") for row in RECORDS) == 12,
        "every_record_scoped": all(row.scope for row in RECORDS),
        "ledger_bytes_match": ledger_committed,
        "ledger_sha_frozen": not EXPECTED_LEDGER_SHA256 or hashlib.sha256(ledger_raw).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_has_twenty_five_equations": all(f"53.{number}" in theory for number in range(1, 26)),
        "theory_states_freeze_rule": "Freeze evidence, not ontology" in theory,
        "theory_has_explicit_frontier": "## 13. Explicit frontier" in theory,
        "theory_names_reflection_boundary": "Reflection makes candidate relations visible" in theory,
        "atlas_has_twelve_lineage_rows": all(name in atlas for name in ("poly complex", "ETP", "EML", "fold", "factorization", "object-per-dimension", "Work2 topology", "metrics", "associahedra", "path integrals/dynamics", "systems of equations", "compiler/search")),
        "atlas_has_residual_selector": "## Residual and completion selector" in atlas,
        "charter_marks_Theory53_closure": "## 13. Theory 53 closure" in (root() / "reflective-geometric-meta-grammar.md").read_text(),
        "typed_complex_updated": "Theory 53 reflective meta-grammar" in (root() / "typed-complex.md").read_text(),
        "fold_document_updated": "Theory 53: residual-complete iterative folds" in (root() / "operation-fold-geometry.md").read_text(),
        "relation_chart_updated": "Theory 53 reflective geometric enrichment" in (root() / "geometric-relation-chart.md").read_text(),
        "smooth_chart_updated": "Theory 53 generative continuation" in (root() / "smooth-weighted-relation-chart.md").read_text(),
        "metric_atlas_updated": "Theory 53 coherence packing" in (root() / "distortion-associahedral-atlas.md").read_text(),
        "twenty_eight_Lean_theorems": len(theorem_names) == 28,
        "Lean_has_no_proof_escape": all(not re.search(pattern, lean, flags=re.MULTILINE) for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "blind_search_remains_nonpromoting": bodies[15]["search_output_ingested"] is False and bodies[15]["candidate_search_called_proof"] is False,
        "cleanroom_has_sixteen_attacks": len(bodies[16]["attacks"]) == 16 and all(row["caught"] for row in bodies[16]["attacks"]),
        "formal_spine_published": any(row.kind == "formal-meta-grammar-spine" and row.status == "proved-Lean" for row in RECORDS),
        "three_bridge_families_published": all(any(row.kind == kind for row in RECORDS) for kind in ("discriminant-residual-completion", "cellular-integrability", "iterated-residual-telescope")),
        "historical_work_replays_zero": all(body.get("historical_work_replays", 0) == 0 for body in bodies),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ledger": {"path": LEDGER_PATH, "sha256": hashlib.sha256(ledger_raw).hexdigest(), "records": len(RECORDS)},
        "inherited": {"archives": len(archives), "checks": inherited_checks, "historical_work_replays": 0},
        "publication": {
            "theory": "theory-53.md",
            "atlas": "reflective-meta-grammar-observer-atlas.md",
            "living_documents": tuple(path for path, _ in DOC_PINS[2:8]),
            "formal_spine": DOC_PINS[-1][0],
        },
        "status_counts": {status: sum(row.status == status for row in RECORDS) for status in sorted({row.status for row in RECORDS})},
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ledger_path: str
    ledger_sha256: str
    source_pins: int
    archives: int
    inherited_checks: int
    records: int
    closed_or_scoped: int
    open_records: int
    Lean_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), LEDGER_PATH,
        payload["ledger"]["sha256"], len(payload["source_pins"]), payload["inherited"]["archives"],
        payload["inherited"]["checks"], payload["ledger"]["records"],
        sum(not row.status.startswith("open-") for row in RECORDS),
        sum(row.status.startswith("open-") for row in RECORDS), 28,
        payload["check_count"], payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "Theory-53-publishes-a-typed-generative-relation-chart-with-residual-completion-three-reconstructed-bridges-and-reflection-bounded-by-independent-proof", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.archives, report.inherited_checks) == (63, 18, 288),
        (report.records, report.closed_or_scoped, report.open_records) == (57, 45, 12),
        report.Lean_theorems == 28,
        report.checks == report.passed,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 795 reflective meta-grammar theorem", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2, sort_keys=True))
