"""Work 815: Theory 54 publication, ledger, atlas, and formal-spine checker."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work815-exact-ranked-reflection-theorem/v1"
ARCHIVE_PATH = "evidence/exact-ranked-reflection-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-54.json"
LEAN_PATH = "env-lean/EnvLean/ExactRankedReflection.lean"
EXPECTED_ARCHIVE_SHA256 = "7453310ef30e7e88b84fe8050e952152128847fcc8472eb3a857ff1d2933fc8b"
EXPECTED_LEDGER_SHA256 = "381f789aa71e6869bf74b927bdf3db425cd33fdacb3c36700f17d93bb96aeb36"
EXPECTED_REPORT_DIGEST = "41495426b32f7f7ad6dacdd404eb73c0997496d96a5e4f939d20ba83aae2b6a6"

WORK_HASHES = (
    "b54b1f4364b94cafb7e11d327eaa01b42925ddaf9f487f7ad016e771b9719750",
    "9eefee8333ce327c5b05c56ce9982a204e45bca36b5a4fc0a77ab4fdb4f64589",
    "8f3eaef736bf8df030b7798b72a11af6dfbbabcfc49a8637ead0c6e19c2d6562",
    "38d11c1a3cbd7d098f7e3460a2ac5b15112e0fc70b2ccca0cf31a225e1737ff4",
    "edd8552294641c414bf8e83ec41ed1fc59034b7bbfbf1a153f1f507ac5647013",
    "b1d4793747c3cd3109cad911011f5afe14ebf3cd924bb2488b5f741023c5c674",
    "0d3acc9fd7d39d8bf9b44c95e26959c2b953976cf057c0f35bc7e3f4a2f713a6",
    "eec6dfc0d4a5ef9c8c82e421b462e22676139042d92eb3b023646183a1b31c43",
    "9f7906bc9c37069f41988b8ac262cec0e2916c3d7405b2e0fef98701da3dbd2b",
    "634ee3e95a6b58e0f38b1059761f8ec842022740e3d14cefe6913d7726bd7ea2",
    "8d6c8249df453e28e6a00f6344f582a24c0b0f595234da2ff0078765e792a2bd",
    "7a0b08e722b8c04d9a9a62a46dea6ed3aff24e57e89f14bb27448be013771c04",
    "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64",
    "e2d226d35fb33080a40c69b781aa46f0862b153e04a3fb9b23920f1ff2869754",
    "a9002ed1f838ac6a99ae509f76cf1cfbc0643992d105954a8e1b47bbba87c325",
    "11dfb09dbdcdbc468d9c55deba9ece6970ec95a3a5b831e896946374bca36550",
    "d14e85a0e4ff67ce32ef9fa5aee14e5b6302d2ca21314a48e4af03316ce528f0",
    "3b8e64d230764275f0046f5a831ae96e76bb9bb3b6f405a112e77dcbd67ccb1f",
)

EVIDENCE_NAMES = (
    "exact-ranked-reflection-charter-v1", "exact-ranked-relation-core-v1",
    "rank-gap-convolution-sieve-v1", "sequential-exact-attachment-v1",
    "attachment-creator-killer-v1", "localized-curvature-repair-v1",
    "relation-core-deformation-v1", "deformation-integration-solidification-v1",
    "exact-phase-moduli-v1", "path-groupoid-local-system-coherence-v1",
    "rank-phase-attachment-persistence-v1", "Fourier-Hodge-visibility-v1",
    "EML-ETP-branch-coherence-v1", "twisted-fold-dynamics-v1",
    "cyclotomic-attachment-geometry-v1", "ranked-reflective-chart-v1",
    "blind-ranked-reflection-search-v1", "ranked-reflection-cleanroom-v1",
)

EVIDENCE_HASHES = (
    "11d9378ed8c4ae613272c9f6bdbcb6288fc1bc59920468bcf381bb611aceaa60",
    "a2a9148fb94fb0b2ebd8c502b7a122d6f51fa659b89c9a98854b428d2ede2c5a",
    "b0983e6a70bf34f4bb9b2c611373771040a2336d0265bfc2a51e120fa1dd76f9",
    "9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593",
    "590123aa500839c9dc1628cc828b5fbe607a26ce05b706e6ffd825dc8dc5b3ae",
    "8cc1f38efe352c73b655ed3ed98527d452a8b441093464f7915cf1338e11ca8d",
    "97011d1f7d61a18788708c0566a32642da8114c0318a95a0f164b2329809bf12",
    "4b9fdcab7702f289bbba1b339cbf5b54db94f8cb14d47c7a8fd662700144cd5b",
    "cac9741f8ce22918b85b0f3493e13003b122929c5588ece7c4e0b8f5fcfbd10b",
    "4092b514a8e41f3330e0c97b3a1e0b05f4dbd91820ac2e7142351d596524fbf4",
    "77e8f217cbb99f9364b1ae5e13c2e5ac18f4db125255c2e6c3a9a5790e6fc47d",
    "a160b97be6ea7dbab4e57c016df60947bced8d627a7e57c71ab543e68817f276",
    "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c",
    "352a1efedb3b638da0d2f536be16970495cfff048e978c850ea981142b52c8f3",
    "ab69b2c72f15ed2bd4e862bc83111ac4953453637672ba226cdf47980113a3c2",
    "cbce8711e69a2f86a0ee176fa87748c24ad5406a569c38ce16af38263424c750",
    "2a47225e4e0524c847e8c7bd1a7cc2c2a64dd59ba1b22e82b43ae98de467b01e",
    "45151e832444cb79081f6d9dbd0b677e28c9192dfc3c788e142327c5262dfd6a",
)

MODULE_PATHS = (
    "apoly/exact_ranked_reflection_charter.py",
    "apoly/exact_ranked_relation_core.py",
    "apoly/rank_gap_convolution_sieve.py",
    "apoly/sequential_exact_attachment.py",
    "apoly/attachment_creator_killer.py",
    "apoly/localized_curvature_repair.py",
    "apoly/relation_core_deformation.py",
    "apoly/deformation_integration_solidification.py",
    "apoly/exact_phase_moduli.py",
    "apoly/path_groupoid_local_system_coherence.py",
    "apoly/rank_phase_attachment_persistence.py",
    "apoly/Fourier_Hodge_visibility.py",
    "apoly/EML_ETP_branch_coherence.py",
    "apoly/twisted_fold_dynamics.py",
    "apoly/cyclotomic_attachment_geometry.py",
    "apoly/ranked_reflective_chart.py",
    "apoly/blind_ranked_reflection_search.py",
    "apoly/ranked_reflection_cleanroom.py",
)

MODULE_HASHES = (
    "b3881d554524ffb5dbb7f2892de6d63b56649c4cc197b7f9edde333005748fb3",
    "16a523bd8c39348a0050987f55097bfc0202ddadd502b2f89d969b0ad49cffdb",
    "cd452d10a7abd812cd0a5dfb1c934ea75ba1f3b409b4a8079f2bbb5975c73d93",
    "35b0e012558dc8e688988c397e3b05387ad70ad28494d24e4e23760958876fbb",
    "5dd7d7d0f82fef963e1329d8da19aab9dd881d5374f4b398beac0eed3a4fc7dd",
    "57112c5cdfa370bf972056fc61a89f62766278d9ec9cbb2e37dae45db1415c2e",
    "3c143eab9361f6f0c8fa94bd69eb755d18ec4b3d885f4a4459858d49d26596d7",
    "46d1be8eef3b9d3657c21d135f13f466e01ea1b2c47d7ac447a4819ac8c51b57",
    "48e8719314ef850cbe3fa48b4a1707692bbec0a563fb1f894afff09e5f7b671f",
    "b06781bc09f746a55963b904175c37e5cd7ac6845423a2c54a5326a088ac25a3",
    "f3a153b59a760619bf91e05b66c31f29efbe3ce7d64e8b8059204d01b9f8ab89",
    "f9fb10c9a01fd05dbaa5eb4a2faea0ca1d5bfe5f5d0496afdf674f53e8ccf118",
    "120300e6010e47c67a7b47ab56bfa3916eb1600278777eeaf2a3392c03c233e0",
    "4fe7ce81bccfa95270a1fe843b9f3c79c8f76e37881a02517f6686fa1ba0ce21",
    "24016653d1a208dfe248f5a8627171155d9ffc0415394b8aecc43f5ae406ce3f",
    "b46472ed2dc0ec18caeaf61c7bc92c6b5d2edd259d8e33810f11ee424b7c89a8",
    "c9cf29cced139fd9419932da86eff96cc641a1413220b1a7dc928d37af5f4efa",
    "51980ed179d9bbb872aa9f2fb4f6ee4c83d830bbabfab1d917670b20c7075996",
)

DOC_PINS = (
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
    ("exact-ranked-reflection-atlas.md", "5be0ae75f569abfd3b4b4c423d41922e1801f398481b3dd44888f64d1b540972"),
    ("exact-ranked-reflection-campaign.md", "58e88bc02ed5941ef465844579a6fbd0e62b4f279ac133c33574805adbb0a70b"),
    ("typed-complex.md", "b425ef4cd9158dc6e503ea56311d7e9f91b7399f75d5066628552a38290dabea"),
    ("reflective-geometric-meta-grammar.md", "d1f149f8ca232b85226302829d7314767de8623875d2ed34ed0c80181527f2a6"),
    ("reflective-meta-grammar-observer-atlas.md", "8d4c1519ed828ae3760a0bf0285bf1b9557b4172829a842ea98bd1e0561aa3b1"),
    (LEAN_PATH, "292692b198f7db384d1d8f743d1921dae04703f73a7c0ef253c5bde01f4a8cba"),
)

EXPECTED_THEOREMS = (
    "realRank_canBeNonintegral", "rankGap_translationInvariant",
    "rankGap_positiveScale", "weightedPacket_factor",
    "weightedPacket_vanishes", "powerWeight_multiplicative",
    "affineWeight_notCharacter", "deformedSquare_expand",
    "tangentSquare_obstruction", "squareZeroTangent_integrates",
    "gaugeTangent_isCycle", "conjugationPreservesSquareZero",
    "zeroBase_tangentNeedNotIntegrate", "foxFactorization",
    "foxBoundary_curvature", "nestedFoxFactorization",
    "nonzeroCurvature_notHomologyAdmissible", "cyclicExtension_iff_dvd",
    "reducedRootExtension_iff_dvd", "phaseOrder_notDifferentialNilpotency",
    "potentialTriangle_hasTrivialHolonomy", "abelianCharacter_killsCommutator",
    "conjugatedFold_of_coefficientDescent", "exactFold_iterates",
    "operatorFold_doesNotImplyCoefficientDescent", "forgetLens_preservesBase",
    "unequalCoefficientResidual_notPackable",
    "sameOperatorResidual_doesNotForcePacking", "nearZero_isNotZero",
    "rankPhase_isNotOrientationSign",
)

THEOREM_GROUPS = {
    "rank-coordinate": EXPECTED_THEOREMS[0:3],
    "gap-character": EXPECTED_THEOREMS[3:7],
    "deformation-gauge": EXPECTED_THEOREMS[7:13],
    "Fox-object-dimension": EXPECTED_THEOREMS[13:17],
    "cyclic-annihilation": EXPECTED_THEOREMS[17:20],
    "phase-path": EXPECTED_THEOREMS[20:22],
    "fold-descent": EXPECTED_THEOREMS[22:25],
    "optional-packing": EXPECTED_THEOREMS[25:28],
    "exactness-controls": EXPECTED_THEOREMS[28:30],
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


def tr(number, kind, status, statement, scope, dependencies=(), work=None,
       extra=()):
    artifacts = () if work is None else (
        f"work-{work}.md", f"evidence/{EVIDENCE_NAMES[work - 797]}.json",
    )
    return TheoremRecord(f"T54.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Exact rank, deformation, and local-system data are optional reflective lenses.", "Theory 54 campaign", work=797),
    tr(2, "adversarial-boundary", "verified-control-set", "Twenty mutations delimit exactness, rank, phase, metric, folding, search, and promotion.", "frozen campaign controls", ("T54.1",), 797),
    tr(3, "rank-dimension-separation", "proved-finite-formal", "Real attachment rank is independent of integral cell dimension.", "ranked core and formal type", ("T54.1",), 798),
    tr(4, "exact-ranked-core", "proved-exact", "The 24-cell relation core has a rational rank-lowering square-zero boundary.", "one finite relation core", ("T54.3",), 798),
    tr(5, "core-homology", "proved-exact", "The ranked core has Betti vector (1,1,0).", "one finite relation core", ("T54.4",), 798),
    tr(6, "gap-decomposition", "promoted-definition", "A distinct-rank boundary decomposes into operators indexed by positive gaps.", "finite distinct real ranks", ("T54.3", "T54.4"), 799),
    tr(7, "gap-convolution", "proved-general-and-finite", "Square-zero separates into zero total-gap convolution packets.", "finite distinct real ranks", ("T54.6",), 799),
    tr(8, "gap-localized-repair", "proved-finite", "A one-incidence mutation creates exactly two localized nonzero gap packets.", "ranked core mutation", ("T54.7",), 799),
    tr(9, "gap-character-preservation", "proved-general-formal", "Monoid-character weights factor out of each fixed-total zero gap packet.", "commutative coefficient rings", ("T54.7",), 814),
    tr(10, "arbitrary-gap-weight-control", "proved-counterexample-formal", "An affine or arbitrary gap weight need not preserve cancellation.", "explicit packet", ("T54.9",), 814),
    tr(11, "exact-attachment-grammar", "proved-exhaustive", "Every generated higher attachment lies in the kernel of the current boundary.", "242 bounded edge cycles", ("T54.4",), 800),
    tr(12, "creator-killer-law", "proved-linear", "A null-homologous attachment creates the next class and a nonzero class kills its class.", "one-cell attachment over Q", ("T54.11",), 801),
    tr(13, "attachment-persistence", "proved-finite", "Creator-first and killer-first orders can share a terminal Betti vector while differing intermediately.", "two finite filtrations", ("T54.12",), 801),
    tr(14, "localized-curvature-repair", "proved-dictionary-unique", "The deleted incidence is the unique square-zero repair in a 192-candidate dictionary.", "declared local repair dictionary", ("T54.8",), 802),
    tr(15, "deformation-tangent", "proved-linear", "Infinitesimal boundary deformations satisfy BA+AB=0.", "fixed-support rational deformation", ("T54.4",), 803),
    tr(16, "deformation-gauge-quotient", "proved-bounded-formal", "The fixture has tangent dimension 20, declared gauge dimension 4, and structural quotient dimension 16.", "restricted diagonal gauge", ("T54.15",), 803),
    tr(17, "finite-deformation-obstruction", "proved-general-formal", "After base and tangent terms vanish, A squared is the straight-line integration obstruction.", "associative rings", ("T54.15",), 804),
    tr(18, "conjugation-integration", "proved-general-formal", "Gauge tangents may fail straight-line integration while their exact conjugation orbit remains square-zero.", "invertible coordinate changes", ("T54.16", "T54.17"), 804),
    tr(19, "exact-phase-moduli", "proved-exhaustive", "Tree gauge leaves N exact mu_N phase classes in the relation-core family.", "N=2,3,4,5", ("T54.4",), 805),
    tr(20, "rank-Euler-phase", "proved-gauge-trivial", "Rank-derived Euler phases are global potentials and add no holonomy.", "declared rank phase", ("T54.19",), 805),
    tr(21, "twisted-homology-jump", "proved-exact", "Trivial and nontrivial exact phase classes can have different twisted Betti vectors.", "mu4 relation core", ("T54.19",), 805),
    tr(22, "matrix-path-separation", "proved-counterexample", "The cellular boundary matrix does not reconstruct attaching words.", "wedge of two loops", ("T54.19",), 806),
    tr(23, "abelian-nonabelian-holonomy", "proved-counterexample-formal-shadow", "A commutator is invisible to U1 but nontrivial in explicit GL2 and permutation systems.", "declared representations", ("T54.22",), 806),
    tr(24, "cyclic-extension-count", "proved-general", "A degree-k attachment admits gcd(k,N) mu_N characters.", "finite cyclic characters", ("T54.19",), 807),
    tr(25, "rank-phase-persistence", "proved-family", "Nontrivial extending characters reappear as twisted H2.", "degree-k circle attachment", ("T54.21", "T54.24"), 807),
    tr(26, "Fourier-gap-reconstruction", "proved-bounded", "A 128-sample DFT reconstructs the 22-atom rank-gap histogram.", "one rational gap lattice", ("T54.6",), 808),
    tr(27, "Hodge-cycle-visibility", "proved-bounded", "The fourth magnetic Hodge moment first separates the surviving four-edge cycle in the fixture.", "mu4 relation core", ("T54.21",), 808),
    tr(28, "near-zero-control", "proved-counterexample-formal", "A small positive Hodge eigenvalue is not an exact harmonic class.", "mu1000 circle", ("T54.27",), 808),
    tr(29, "EML-based-winding", "proved-analytic-family", "EML logarithm continuation retains the integer branch residual -2 pi i w.", "nonzero logarithm input", ("T54.23",), 809),
    tr(30, "branch-forgetting-descendants", "proved-analytic-family", "Exponential readout and first derivative can forget the EML branch residual.", "guarded EML gate", ("T54.29",), 809),
    tr(31, "representation-relative-ETP", "proved-family", "Additive, exponential, and rational-power images have different filling kernels for one winding witness.", "three branch representations", ("T54.29",), 809),
    tr(32, "coefficient-to-operator-descent", "proved-general-formal", "Coefficient descent transports an existing exact fold to the conjugated operator.", "associative rings with declared intertwining", ("T54.18",), 814),
    tr(33, "operator-without-coefficient-descent", "proved-bounded-and-formal-counterexample", "Operator descent need not imply coefficient descent.", "general counterexample plus one mu4 fixture", ("T54.32",), 810),
    tr(34, "twisted-dynamics-sectors", "proved-exhaustive", "The fixture has 16 coefficient descents, 16 extra operator folds, and 224 obstructed phases.", "256 mu4 assignments", ("T54.33",), 810),
    tr(35, "Fox-object-composite", "proved-general-formal", "The adjacent maps z-1 and S_k(z) compose to z^k-1.", "commutative rings", ("T54.24",), 811),
    tr(36, "cyclotomic-stratification", "proved-family", "Cyclotomic factor order classifies finite-character attachment strata.", "degrees through 24 plus standard factorization", ("T54.24", "T54.35"), 811),
    tr(37, "nested-attachment-factorization", "proved-general-formal", "The degree-ab residual factors through degree a and a relative geometric sum.", "commutative rings", ("T54.35",), 811),
    tr(38, "object-per-dimension-exactness", "promoted-synthesis", "Homology is admitted only when the adjacent-dimensional Fox composite vanishes.", "degree-k circle chains", ("T54.25", "T54.35"), 811),
    tr(39, "attachment-metric-potential", "proved-calculus-family", "The unit-circle squared residual has root Hessian 2k squared.", "chosen Euclidean phase realization", ("T54.35",), 811),
    tr(40, "metric-factor-collision", "proved-counterexample", "Distinct cyclotomic strata can share twisted H2 and metric Hessian.", "degree-12 roots", ("T54.36", "T54.39"), 811),
    tr(41, "optional-witness-fibre", "promoted-definition", "Fifteen optional ranked fields extend the eight-field Theory 53 chart without replacing it.", "declared finite chart schema", ("T54.1",), 812),
    tr(42, "safe-ranked-packing", "proved-bounded-formal-shadow", "Single-coordinate witness differences do not pack and forgetting emits a recovery receipt.", "sixteen variants", ("T54.41",), 812),
    tr(43, "blinded-ranked-search", "validated-method", "Five anonymous grammars surface eight heldout-stable review requests without promotion.", "188 bounded candidates", ("T54.41",), 813),
    tr(44, "ranked-observer-ablation", "proved-targeted", "The base separates one of ten targeted collisions and the full optional packet separates all ten.", "synthetic collision panel", ("T54.42", "T54.43"), 813),
    tr(45, "independent-reconstruction", "proved-cleanroom", "Eight opaque requests reduce to six semantic classes while all twenty attacks are caught.", "standard-library clean room", ("T54.2", "T54.43"), 814),
    tr(46, "cyclic-annihilator-bridge", "proved-general-formal-core", "Finite-order filling is order-divides-exponent; cyclic kernel cardinality is gcd.", "finite cyclic groups and character images", ("T54.24", "T54.31", "T54.45"), 814),
    tr(47, "formal-ranked-spine", "proved-Lean", "Thirty Lean theorems formalize the stable exact-ranked algebraic spine without proof escapes.", "Lean 4.33.0", ("T54.9", "T54.17", "T54.32", "T54.35", "T54.37", "T54.42", "T54.46"), extra=(LEAN_PATH,)),
    tr(48, "ranked-witness-fibration", "promoted-synthesis", "Differently faithful exact-ranked witnesses form an optional loss-aware fibre over the reflective chart.", "all Theory 54 scoped results", ("T54.31", "T54.32", "T54.38", "T54.41", "T54.45", "T54.47"), extra=("theory-54.md", "exact-ranked-reflection-atlas.md")),
    tr(49, "universal-gap-stabilizer", "open-algebra", "Classify all universal and fixture-specific weights preserving gap exactness.", "rank-gap convolution systems", ("T54.9", "T54.10")),
    tr(50, "full-deformation-complex", "open-derived", "Compute higher obstruction brackets beyond fixed support and diagonal gauge.", "general typed relation complexes", ("T54.16", "T54.17", "T54.18")),
    tr(51, "higher-local-system-jumps", "open-topology", "Extend jump loci to nonabelian, torsion, and derived local systems.", "general path groupoids", ("T54.23", "T54.25")),
    tr(52, "projective-fold-classification", "open-dynamics", "Classify operator folds without coefficient descent and their positivity defects.", "equivariant and projective transfer systems", ("T54.33", "T54.34")),
    tr(53, "multi-relator-Fox-factorization", "open-factorization", "Extend the attachment residual to Alexander modules and Fitting ideals.", "multiple relators and higher cells", ("T54.35", "T54.36", "T54.37")),
    tr(54, "metric-residual-limits", "open-metric", "Develop controlled Fourier, Hodge, and energy limits without replacing exactness.", "continuous or large finite complexes", ("T54.26", "T54.27", "T54.39")),
    tr(55, "sheaf-EML-ETP-monodromy", "open-analytic", "Lift based branch witnesses to sheaves of germs and compare with enriched ETP.", "multivalued elementary functions", ("T54.29", "T54.31", "T54.46")),
    tr(56, "categorical-witness-fibration", "open-category", "Characterize the optional witness fibre as an indexed category, stack, or higher fibration.", "global relation complex", ("T54.41", "T54.48")),
    tr(57, "external-ranked-corpus", "open-discovery", "Test ranked reflection on genuinely unseen mathematics and workloads.", "external corpora", ("T54.43", "T54.44", "T54.45")),
    tr(58, "proof-coherent-search-packing", "open-reflection", "Attach higher proof cells between duplicate candidate syntaxes.", "reflective grammar search", ("T54.42", "T54.45", "T54.46")),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def ledger_payload():
    closed = tuple(row for row in RECORDS if not row.status.startswith("open-"))
    opened = tuple(row for row in RECORDS if row.status.startswith("open-"))
    payload = {
        "format_version": 1,
        "theory": "Theory 54",
        "title": "Exact-ranked witness fibrations and cyclic attachment geometry",
        "records": RECORDS,
        "summary": {"records": len(RECORDS),
                    "closed_or_scoped": len(closed), "open": len(opened)},
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def all_source_pins():
    works = tuple((f"work-{number}.md", value)
                  for number, value in zip(range(797, 815), WORK_HASHES))
    evidence = tuple((f"evidence/{name}.json", value)
                     for name, value in zip(EVIDENCE_NAMES, EVIDENCE_HASHES))
    modules = tuple(zip(MODULE_PATHS, MODULE_HASHES))
    return works + evidence + modules + DOC_PINS


def source_rows():
    rows = []
    for path, expected in all_source_pins():
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob(
        "*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean")
        + tuple(package_paths)
    ))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=root(), env=environment, text=True,
                            capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",),
                             cwd=root(), env=environment, text=True,
                             capture_output=True, check=False)
    return {
        "command_tail": command[-3:], "exit_code": result.returncode,
        "stdout": result.stdout, "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
    }


def archive_body(row):
    return row.get("report", row)


def evidence_payload():
    pins = source_rows()
    archives = tuple(json.loads((root() / f"evidence/{name}.json").read_text())
                     for name in EVIDENCE_NAMES)
    bodies = tuple(archive_body(row) for row in archives)
    theory = (root() / "theory-54.md").read_text()
    atlas = (root() / "exact-ranked-reflection-atlas.md").read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                                     flags=re.MULTILINE))
    groups = tuple({
        "group": name, "theorems": members,
        "all_present": all(member in theorem_names for member in members),
    } for name, members in THEOREM_GROUPS.items())
    compilation = compile_lean()
    ids = tuple(row.id for row in RECORDS)
    positions = {identifier: index for index, identifier in enumerate(ids)}
    dependencies_ordered = all(
        dependency in positions and positions[dependency] < index
        for index, row in enumerate(RECORDS) for dependency in row.dependencies
    )
    artifacts_exist = all((root() / artifact).exists()
                          for row in RECORDS for artifact in row.artifacts)
    ledger_raw = ledger_bytes()
    ledger_committed = ((root() / LEDGER_PATH).exists()
                        and (root() / LEDGER_PATH).read_bytes() == ledger_raw)
    inherited_checks = sum(body["check_count"] for body in bodies)
    checks = {
        "sixty_one_source_pins_exact": len(pins) == 61 and all(row["exact"] for row in pins),
        "eighteen_evidence_archives": len(archives) == 18,
        "all_archives_pass": all(body["failures"] == 0 for body in bodies),
        "two_hundred_ninety_two_inherited_checks": inherited_checks == 292,
        "all_inherited_checks_pass": sum(body["passed"] for body in bodies) == 292,
        "eighteen_work_titles": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(797, 815)),
        "fifty_eight_ledger_records": len(RECORDS) == 58,
        "record_ids_sequential": ids == tuple(f"T54.{number}" for number in range(1, 59)),
        "dependencies_resolve_backward": dependencies_ordered,
        "all_declared_artifacts_exist": artifacts_exist,
        "forty_eight_closed_or_scoped": sum(not row.status.startswith("open-") for row in RECORDS) == 48,
        "ten_open_reopenings": sum(row.status.startswith("open-") for row in RECORDS) == 10,
        "every_record_scoped": all(row.scope for row in RECORDS),
        "ledger_bytes_match": ledger_committed,
        "ledger_sha_frozen": hashlib.sha256(ledger_raw).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_has_thirty_equations": all(f"54.{number}" in theory for number in range(1, 31)),
        "theory_states_freeze_rule": "Freeze evidence, not ontology" in theory,
        "theory_has_explicit_frontier": "## 13. Explicit frontier" in theory,
        "theory_names_optional_fibre": "optional exact-ranked witness fibre" in theory,
        "atlas_has_fifteen_optional_fields": all(name in atlas for name in (
            "rank_frame", "boundary_exactness", "gap_packet", "attachment_provenance",
            "tangent_mod_gauge", "finite_obstruction", "phase_gauge_class",
            "phase_representation", "local_system_witness", "twisted_homology",
            "Fourier_frame", "Hodge_metric_frame", "coefficient_descent_residual",
            "operator_fold_residual", "polynomial_factor_presentation")),
        "atlas_has_four_bridge_laws": all(name in atlas for name in (
            "Gap-character law", "Cyclic annihilator law", "Two-gate fold law",
            "Fox/object-per-dimension law")),
        "campaign_marks_Theory54_closure": "## 11. Theory 54 closure" in (root() / "exact-ranked-reflection-campaign.md").read_text(),
        "typed_complex_updated": "Theory 54 exact-ranked witness fibration" in (root() / "typed-complex.md").read_text(),
        "meta_grammar_updated": "## 14. Theory 54 exact-ranked extension" in (root() / "reflective-geometric-meta-grammar.md").read_text(),
        "observer_atlas_updated": "## Theory 54 exact-ranked routing" in (root() / "reflective-meta-grammar-observer-atlas.md").read_text(),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_output_empty": compilation["stdout"] == compilation["stderr"] == "",
        "thirty_named_Lean_theorems": theorem_names == EXPECTED_THEOREMS,
        "nine_formal_groups": len(groups) == 9 and all(row["all_present"] for row in groups),
        "Lean_has_no_proof_escape": all(not re.search(pattern, lean, flags=re.MULTILINE) for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "blind_search_remains_nonpromoting": bodies[16]["search_output_ingested"] is False and bodies[16]["candidate_search_called_proof"] is False,
        "cleanroom_has_twenty_attacks": len(bodies[17]["attacks"]) == 20 and all(row["caught"] for row in bodies[17]["attacks"]),
        "cleanroom_promotes_four_general_families": len(bodies[17]["promoted_general_families"]) == 4,
        "historical_work_replays_zero": all(body.get("historical_work_replays", 0) == 0 for body in bodies),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_raw).hexdigest(),
                   "records": len(RECORDS)},
        "inherited": {"archives": len(archives), "checks": inherited_checks,
                      "historical_work_replays": 0},
        "Lean_compilation": compilation,
        "Lean_theorems": theorem_names,
        "Lean_groups": groups,
        "publication": {
            "theory": "theory-54.md",
            "atlas": "exact-ranked-reflection-atlas.md",
            "campaign": "exact-ranked-reflection-campaign.md",
            "formal_spine": LEAN_PATH,
        },
        "status_counts": {status: sum(row.status == status for row in RECORDS)
                          for status in sorted({row.status for row in RECORDS})},
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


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
    Lean_groups: int
    compile_exit_code: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), LEDGER_PATH,
        payload["ledger"]["sha256"], len(payload["source_pins"]),
        payload["inherited"]["archives"], payload["inherited"]["checks"],
        payload["ledger"]["records"],
        sum(not row.status.startswith("open-") for row in RECORDS),
        sum(row.status.startswith("open-") for row in RECORDS),
        len(payload["Lean_theorems"]), len(payload["Lean_groups"]),
        payload["Lean_compilation"]["exit_code"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory54-publishes-an-optional-exact-ranked-witness-fibration-with-cyclic-attachment-geometry-gap-character-transport-and-two-distinct-fold-descent-gates",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.archives,
         report.inherited_checks) == (61, 18, 292),
        (report.records, report.closed_or_scoped,
         report.open_records) == (58, 48, 10),
        (report.Lean_theorems, report.Lean_groups,
         report.compile_exit_code) == (30, 9, 0),
        report.checks == report.passed,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 815 exact ranked reflection theorem", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
