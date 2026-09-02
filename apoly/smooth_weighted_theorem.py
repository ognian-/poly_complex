"""Work 775: Theory 52 publication checker and theorem-ledger generator."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re


IDENTIFIER = "Coh_poly/work775-smooth-weighted-theorem/v1"
ARCHIVE_PATH = "evidence/smooth-weighted-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-52.json"
EXPECTED_ARCHIVE_SHA256 = "b5f6ce2b3f1425c1885155845eed03cd8f2cb6549a0db96843850707977b6df1"
EXPECTED_LEDGER_SHA256 = "97754af106654694c95eed9006b4019ed7df9c9a30793c3dea9693d4c4e8441c"
EXPECTED_REPORT_DIGEST = "7c8b11722ad036f9c2ddfceb11a19db2dee267a76833fbae717c30e12d7514ce"

WORK_HASHES = (
    "810d2e62f32bbae6bdb17a207d7e7600fcd180e8b5774a83398f668b19badaff",
    "73bf71dcdfc4282fc41736fa32d2061fa6da2336473b90626d590f11f0c13619",
    "d3ef60e53e37778bfb653ad8d9a64dee74bea9f602af2e4b0f0191ac422e3b78",
    "80eabee5364dad52412d695bfa052ff4f2416035afe467e3d2af0c99e2850c52",
    "c3584a980480ddc05378dee80d178458a14a5ecb06c1608adc7e7cd82833b65c",
    "cbcd7e6d0f46e3ea8cf142c8a1584baa716761164cc337465673834157172837",
    "766e4ef46af48ecb9b1241947f9eb202a9b5c8d0e34877a882b9cbb582c137ea",
    "04647348c201c702dcc4fffe04c260163508d8c88c7860108c44ea535f54163e",
    "6e4639e815bb5610a17f956d5c3bcaff066cc5b2104fcde46ea6b29c7dd78b5b",
    "926966bebc12d98fa2af1f0679654acf05116fff8108072c83cff230b0ec2546",
    "0037e0f533404e1ee68a1f29cca293bfcc4e9f4c80a88bec61a57573e31df380",
    "bfbd44ccea7cd131887ed2fbeb0584a390392c832e01f857886e56b7205d327f",
    "89d5d873440a3a8c6a7d02630e9780b04bfb5529c375ef9c5faaac667c348a78",
    "907e10f088f45d4fe246b911bad1759e125438c2c058ffbf2d772e8bf8eb425e",
    "bc521b8285d6c77eb6f923e3a6a029fe47a0d8dbe58e0f581d17275f10d36fe9",
    "f84921e0682aa6f9a38b80cbeeece4fe2d0f9eee275ae5d2a014c196bb504159",
    "3fafdc4dadc36ecc2198da8458f878848eae0c5778aad37175bf10a43d81a9e3",
)

EVIDENCE_NAMES = (
    "smooth-weighted-chart-charter-v1", "harmonic-catalan-adapter-v1",
    "weighted-inside-outside-jets-v1", "harmonic-catalan-chart-v1",
    "finite-generated-diffeology-v1", "plot-sheaf-descent-v1",
    "d-topology-homology-v1", "smooth-fold-jacobian-v1",
    "metric-gradient-transport-v1", "second-jet-connection-v1",
    "ramification-discriminant-v1", "associahedral-smooth-holonomy-v1",
    "integrated-smooth-weighted-chart-v1", "reflective-homological-sieve-v1",
    "cross-lineage-transport-panel-v1", "smooth-weighted-cleanroom-v1",
    "smooth-weighted-formal-v1",
)

EVIDENCE_HASHES = (
    "712582fc7f4babb72d61401c1dcd9a626ab964f671833de7e917ee6fdcf13e97",
    "4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120",
    "eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef",
    "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2",
    "51ed56d36395251f90c190803ee499aed7ea96edadf2e43ed07401c642545be1",
    "f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0",
    "b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab",
    "66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287",
    "819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357",
    "604e5b9dc865c604d94a37241c66ea93a538e73bf0de68789c0deb6813fe0b96",
    "df0c6b1604874c7aa1e92f43d34d5899d9404a9bfc2a4fbe9bb75660063a2fe1",
    "128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525",
    "a847411a60eb6e61c07d8a7b8e30455e21275fe082428041d313bfab395b634c",
    "caa9ef157e09923888529eb5a6ac8b3900ae68f2b8fe4ce0fc281d96c3c3ee77",
    "51b1484505c60300f8b5a9c4465e58c3736dee6ed750c2b88e567d01cd42a022",
    "6b8f838a89ef05463cd875b6d3d94472e70301b856603f3f4a87b73d1b66d844",
    "3330317cfbd71b8435bf3c70925e870d720423a794948c6dcfeb7fbbf0155dde",
)

MODULE_PATHS = (
    "apoly/smooth_weighted_chart_charter.py", "apoly/harmonic_catalan_adapter.py",
    "apoly/weighted_inside_outside_jets.py", "apoly/harmonic_catalan_chart.py",
    "apoly/finite_generated_diffeology.py", "apoly/plot_sheaf_descent.py",
    "apoly/d_topology_homology.py", "apoly/smooth_fold_jacobian.py",
    "apoly/metric_gradient_transport.py", "apoly/second_jet_connection.py",
    "apoly/ramification_discriminant.py", "apoly/associahedral_smooth_holonomy.py",
    "apoly/integrated_smooth_weighted_chart.py", "apoly/reflective_homological_sieve.py",
    "apoly/cross_lineage_transport_panel.py", "apoly/smooth_weighted_cleanroom.py",
    "apoly/smooth_weighted_formal.py",
)

MODULE_HASHES = (
    "1518e453aee7ff0700da9a3d9aa6e3a3257ed8dd06bc6051a2137c58644bab8f",
    "aabc33962ad76256ecdbaf62bef9804d6a8ec09b072e4735c0f11eba53cd9277",
    "acde89f925b4a221c866c2f29b1023be65331dfe3bb261c5178924c3c68e2bd6",
    "c74aabd1519d2ee9ddcc269d5a301c3a42840518a6f7265071802f117bbcfb20",
    "52c0424884d23c425c9ae591728e44abfcbec7437265384edb15a3fe852b2fde",
    "f25e8fa01d8010c4f413692ffe0df58fa9083a5adf00617438b711d4734f59fe",
    "8818db8894f9f7ff44430a4c74cc5fd0f02ee3bee244c3106d081fadac188cf2",
    "7968ed716e706a4c5bd3a75ba7f582426415fe0a27e71e5d4dacf3263ee3f870",
    "d381e4d4a3b0bf99f1b14c930599d2e927b9b4bbee70876c968fbca9a38ab247",
    "2e1b15a877595c025e11f7c3b034be5a9854dc30b28b2b89b4e43d267b1a4d72",
    "bc14b9c3e2b8f2ad64972c63713b2bbcb133afa4b49f76c772a12059853f58e5",
    "56c3b6d479ed43c1107952d5559bd9dedd846edb2aa93087b3b76e8163e9e409",
    "951e5ccc4823fffc9d888a9adade9f466d437e821af4a83491fe0ef5eac0b056",
    "624c83ea90be88f36cab155c6223e569ec00a1a7cc056961deb6c788112d2733",
    "a34bcf38cdc87ce3f23376e45a9f16baed770a34d4c79d4d845f3c6be7ac97c1",
    "e8db46b920844d0c7c905ac04acc76ffa71d4b208c7199f3128761489de78b03",
    "a2426800bb54201ea9375201398fe0dceaad6291a9ef29f499efc430b450a68e",
)

DOC_PINS = (
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
    ("smooth-weighted-chart-observer-atlas.md", "179d924f4d56013f1b9e93e51c4eb6587ddfae039e5f926b4ab5880111c6888a"),
    ("smooth-weighted-relation-chart.md", "e09223b334bcd4946ef5e48fbcc82f0e2c9bd5664196cdcd7b340e6e8316fbaa"),
    ("typed-complex.md", "f96908546f3b85536844bad199ecf95ea05f6a3651eb85890e15af503bd0c4ea"),
    ("operation-fold-geometry.md", "2e345313801e0190a3e76ecb3fb85eb562631b8530fcf495765096dc4d7277a7"),
    ("distortion-associahedral-atlas.md", "507e70a878d959f381ba4349f34efe79f831560135e72604761c341018defc47"),
    ("geometric-relation-chart.md", "da575fe67c9c0708e14383adbc8e2e8288958a210afc13371f24e259f6ccf331"),
    ("env-lean/EnvLean/SmoothWeightedTransport.lean", "ea039dd7789e11b9b70956c55d6cd7bbadef20f083a741afb4f637c79839e72a"),
)


def root():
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
        f"work-{work}.md", f"evidence/{EVIDENCE_NAMES[work-758]}.json")
    return TheoremRecord(f"T52.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts)


RECORDS = (
    tr(1, "smooth-weighted-charter", "promoted-definition", "A smooth weighted relation chart separates discrete typed relations, generated smooth plots, and topological/homological shadows.", "finite declared chart schemas", work=758),
    tr(2, "differential-typing", "promoted-boundary", "Differentials, gradients, second jets, Hessians, and Jacobian determinants require distinct typed structure.", "declared finite-dimensional smooth models", ("T52.1",), 758),
    tr(3, "harmonic-Catalan-convolution", "verified-exact", "The parameterized Catalan convolution shifts A_x to A_(x+1).", "130 rational value/first/second derivative instances", ("T52.1",), 759),
    tr(4, "half-integer-harmonic-adapter", "verified-exact", "Half-integer binomial and harmonic derivative formulas agree with the parameter adapter.", "81 bridge and 60 harmonic rows", ("T52.3",), 759),
    tr(5, "weighted-inside-two-jets", "proved-bounded", "Inside sum/product recursion transports exact first and second jets.", "polygon derivation charts through the nonagon", ("T52.1",), 760),
    tr(6, "weighted-outside-reconstruction", "proved-bounded", "Outside propagation reconstructs first and second sensitivities of the root state sum.", "84 productions and 429 derivations", ("T52.5",), 760),
    tr(7, "positive-log-partition", "proved-bounded", "The log-partition Hessian is expected local log Hessian plus score covariance for positive weights.", "60 positive distributions", ("T52.5",), 760),
    tr(8, "Catalan-shift-action", "proved-polynomial-panel", "Catalan convolution acts as x to x+1 and iterates through five shifts.", "coefficient and two-jet grids in Work 761", ("T52.3", "T52.5"), 761),
    tr(9, "finite-generated-diffeology", "proved-bounded", "Declared affine plots close under constants, precomposition, products, and tested locality.", "finite rational affine generators", ("T52.1",), 762),
    tr(10, "quotient-plot-lift", "proved-bounded", "Surjective linear quotient plots lift, while plots outside nonsurjective images are rejected.", "16 lifts and six nonlifts", ("T52.9",), 762),
    tr(11, "plot-sheaf-descent", "proved-bounded", "Compatible value, branch, and jet sections glue on the finite plot covers.", "156 gluing rows", ("T52.9",), 763),
    tr(12, "finite-sheaf-comparison", "proved-bounded", "Finite C-tilde/D-tilde value-sector triangles commute with explicit comparison maps.", "twenty triangles", ("T52.11",), 763),
    tr(13, "jet-sheaf-shadow-separation", "proved-counterexample", "Distinct jet sheaves can share one topological value shadow.", "explicit two-sheaf finite fixture", ("T52.11", "T52.12"), 763),
    tr(14, "finite-D-topology", "proved-bounded", "Generated plots determine the tested finite D-topologies.", "finite path, polygon, and filled-cell models", ("T52.9",), 764),
    tr(15, "D-shadow-homology", "proved-bounded", "Specialization nerves recover path, cycle, figure-eight, and filling homology.", "eight finite models and a 2-regular cycle screen", ("T52.14",), 764),
    tr(16, "polynomial-fold-descent", "proved-polynomial", "A polynomial factors through a surjective linear fold exactly when its linear and Hessian coefficients annihilate the kernel.", "32 descents and 18 rejects", ("T52.10",), 765),
    tr(17, "tangent-kernel-necessity", "promoted-qualified", "Global fold descent implies Jacobian-kernel containment.", "smooth factorization plus formal linear theorem", ("T52.16",), 765),
    tr(18, "tangent-kernel-insufficiency", "proved-counterexample", "Jacobian-kernel containment at one point does not imply global descent.", "q=x and F=x+y squared at the origin", ("T52.17",), 765),
    tr(19, "induced-quotient-gradient", "proved-linear", "The induced quotient metric transports gradients exactly.", "120 rational metric panels", ("T52.16", "T52.2"), 766),
    tr(20, "metric-section-residual", "proved-linear", "Arbitrary target metrics and right inverses leave explicit horizontal or vertical residuals.", "119 nonzero mismatch and twelve section panels", ("T52.19",), 766),
    tr(21, "full-second-chain-rule", "proved-polynomial-panel", "A composite Hessian contains both the pulled-back outer Hessian and the derivative-weighted inner Hessians.", "96 exact multivariate panels", ("T52.5",), 767),
    tr(22, "connection-corrected-Hessian", "proved-coordinate-panel", "A connection correction restores tensorial Hessian transport under nonlinear coordinates.", "36 noncritical one-dimensional panels", ("T52.21", "T52.2"), 767),
    tr(23, "critical-Hessian", "proved-qualified", "At critical points the raw Hessian loses its connection correction and transforms tensorially.", "twelve critical controls", ("T52.22",), 767),
    tr(24, "determinant-line-ramification", "proved-polynomial-panel", "Equal-dimensional Jacobian rank loss is an intrinsic determinant-line section; divisor status needs nonzero nonunit codimension-one regularity.", "five maps and twenty frame changes", ("T52.17",), 768),
    tr(25, "maximal-minor-rank-ideal", "proved-polynomial-panel", "Rectangular rank loss is carried by the maximal-minor ideal and may have higher codimension.", "five maps and 57 frame-rank rows", ("T52.24",), 768),
    tr(26, "root-ramification-discriminant", "proved-family", "For z to z^d, derivative ramification and the discriminant of t^d-x have order d-1.", "degrees two through seven", ("T52.24",), 768),
    tr(27, "potential-connection-flatness", "proved-finite", "Potential edge transports telescope around the tested ambiguity cycle generators.", "square, pentagon, and two figure-eight cycles", ("T52.15",), 769),
    tr(28, "gauge-holonomy", "proved-linear", "Loop holonomy changes by basepoint conjugacy under gauge transformations.", "four flat and four curved rational matrix cycles", ("T52.27",), 769),
    tr(29, "holonomy-metric-residual", "proved-counterexample", "Equal endpoints do not imply flat or metric-compatible filling; a one-edge defect retains both residuals.", "four curved cycles and nineteen metric edges", ("T52.19", "T52.28"), 769),
    tr(30, "weighted-associahedral-flatness", "proved-polynomial-panel", "Two Catalan shifts agree under both bracketings and carry flat weighted transport.", "six parameters and sixty coefficients", ("T52.8", "T52.27"), 769),
    tr(31, "residual-observer-lattice", "promoted-bounded-synthesis", "The admitted smooth chart is a residual-complete lattice of typed observers, not one scalar or linear tower.", "25 nodes, 25 adapters, thirteen lineages", ("T52.13", "T52.20", "T52.25", "T52.29"), 770),
    tr(32, "forgetful-observer-collisions", "proved-seven-controls", "Value, topology, covector, second-jet, endpoint, real-zero-set, and H1 shadows each forget independently visible data.", "seven exact collision fixtures", ("T52.31",), 770),
    tr(33, "composite-smooth-fold-route", "proved-polynomial-panel", "Descent, kernel annihilation, quotient gradient, second jet, and rank ideal compose without erasing their residuals.", "60 linear and 36 nonlinear panels", ("T52.16", "T52.19", "T52.21", "T52.25"), 770),
    tr(34, "candidate-blind-homological-sieve", "validated-method", "Homology and residual enrichment rank visibility without label access or theorem promotion.", "36 opaque candidates, twelve review targets, six ablations", ("T52.15", "T52.31"), 771),
    tr(35, "Catalan-path-group-representation", "proved-truncated-family", "Invertible Catalan convolution powers represent integer parameter transport and commute with all iterated derivatives.", "coefficients through twelve, jets through four, 25 group-law panels", ("T52.8", "T52.34"), 772),
    tr(36, "outside-dual-metric-separation", "proved-finite-linear", "Outside is dual rather than inverse transport and flatness does not imply metric compatibility.", "twelve adjoint/Hessian panels plus formal controls", ("T52.6", "T52.19", "T52.35"), 772),
    tr(37, "typed-root-path-representations", "promoted-scoped", "Root sheets, additive discriminant winding, and exponentiated holonomy are distinct path-group representations or quotients.", "degrees two through eight and 175 composition rows", ("T52.26", "T52.28", "T52.34"), 772),
    tr(38, "representation-relative-ETP-filling", "promoted-scoped-formal", "A path relation admits a flat ETP filling only when the selected typed representation kills its boundary loop.", "linear, permutation, and additive models; clean-room audit; 23 Lean theorems", ("T52.27", "T52.35", "T52.37"), 774),
    tr(39, "global-diffeological-sheaf-adjunction", "open-sheaf", "Extend the finite plot/sheaf adapters to genuine diffeological and topological sites with explicit unit/counit corrections.", "general sites and sheafification", ("T52.9", "T52.12")),
    tr(40, "Catalan-analytic-connection", "open-analysis", "Determine analytic continuation and singular parameter geometry of the Catalan jet connection.", "untruncated series and complex parameters", ("T52.35",)),
    tr(41, "nonlinear-covariant-fold", "open-smooth-geometry", "Construct functorial metric and covariant-Hessian residuals for nonlinear quotient folds.", "beyond polynomial panels", ("T52.20", "T52.22", "T52.33")),
    tr(42, "ramification-monodromy-comparison", "open-algebraic-topology", "Relate ramification ideals, discriminant winding, inertia, and monodromy without scalar collapse.", "general finite covers", ("T52.25", "T52.37")),
    tr(43, "local-system-enriched-ETP", "open-higher-category", "Upgrade representation-relative filling to an enriched 2-functor or polygraphic calculus.", "general path groupoids and higher cells", ("T52.38",)),
    tr(44, "relation-chart-Hodge-curvature", "open-metric", "Develop Hodge and curvature observers and determine their behavior under relative folding.", "global relation charts", ("T52.29", "T52.31")),
    tr(45, "differential-integral-object-per-dimension", "open-calculus", "Extend relative dimensions to forms, Stokes integration, and differential-algebraic systems.", "general cellular ring diagrams", ("T52.21", "T52.38")),
    tr(46, "factorization-branch-local-systems", "open-factorization", "Connect factorization fibers to normalization, nearby cycles, or constructible branch sheaves.", "general algebraic relation cells", ("T52.25", "T52.37")),
    tr(47, "positive-amplituhedron-transport", "open-positive-geometry", "Transport determinant-line, metric, and path residuals across genuine amplituhedron residue correspondences.", "positive presentation fibers", ("T52.24", "T52.29", "T52.38")),
    tr(48, "unknown-corpus-reflective-sieve", "open-discovery", "Test preregistered observer ranking on genuinely unknown relation corpora with independent adjudication.", "external mathematical corpora", ("T52.34",)),
    tr(49, "typed-chart-superoptimization", "open-application", "Compare virtual typed charts and higher coherence with e-graphs and polyhedral compilers.", "real workloads and hardware costs", ("T52.31", "T52.34")),
    tr(50, "global-stratified-relation-stack", "open-unification", "Determine whether the global relation object is a stratified or diffeological stack of typed representations.", "all active lineages", ("T52.31", "T52.38", "T52.39", "T52.43")),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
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
        "theory": "Theory 52",
        "title": "Smooth weighted observer lattices and typed transport groupoids",
        "records": RECORDS,
        "summary": {"records": len(RECORDS), "closed_or_scoped": len(closed),
                    "open": len(opened)},
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2, sort_keys=True) + "\n").encode()


def all_source_pins():
    works = tuple((f"work-{number}.md", hash_value)
                  for number, hash_value in zip(range(758, 775), WORK_HASHES))
    evidence = tuple((f"evidence/{name}.json", hash_value)
                     for name, hash_value in zip(EVIDENCE_NAMES, EVIDENCE_HASHES))
    modules = tuple(zip(MODULE_PATHS, MODULE_HASHES))
    return works + evidence + modules + DOC_PINS


def source_rows():
    rows = []
    for path, expected in all_source_pins():
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    evidence = tuple(json.loads((root() / f"evidence/{name}.json").read_text())
                     for name in EVIDENCE_NAMES)
    theory = (root() / "theory-52.md").read_text()
    atlas = (root() / "smooth-weighted-chart-observer-atlas.md").read_text()
    Lean = (root() / "env-lean/EnvLean/SmoothWeightedTransport.lean").read_text()
    ids = tuple(row.id for row in RECORDS)
    positions = {identifier: index for index, identifier in enumerate(ids)}
    dependencies_ordered = all(
        dependency in positions and positions[dependency] < index
        for index, row in enumerate(RECORDS) for dependency in row.dependencies)
    artifacts_exist = all((root() / artifact).exists()
                          for row in RECORDS for artifact in row.artifacts)
    ledger_raw = ledger_bytes()
    ledger_committed = ((root() / LEDGER_PATH).exists()
                        and (root() / LEDGER_PATH).read_bytes() == ledger_raw)
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", Lean,
                                     flags=re.MULTILINE))
    checks = {
        "fifty_nine_source_pins_exact": len(pins) == 59 and all(row["exact"] for row in pins),
        "seventeen_evidence_archives": len(evidence) == 17,
        "all_archives_pass": all(row["failures"] == 0 for row in evidence),
        "two_hundred_ninety_one_inherited_checks": sum(row["check_count"] for row in evidence) == 291,
        "all_inherited_checks_pass": sum(row["passed"] for row in evidence) == 291,
        "seventeen_work_titles": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(758, 775)),
        "fifty_ledger_records": len(RECORDS) == 50,
        "record_ids_sequential": ids == tuple(f"T52.{number}" for number in range(1, 51)),
        "record_ids_unique": len(set(ids)) == 50,
        "dependencies_resolve_backward": dependencies_ordered,
        "all_declared_artifacts_exist": artifacts_exist,
        "thirty_eight_closed_or_scoped": sum(not row.status.startswith("open-") for row in RECORDS) == 38,
        "twelve_open_reopenings": sum(row.status.startswith("open-") for row in RECORDS) == 12,
        "every_record_scoped": all(row.scope for row in RECORDS),
        "ledger_bytes_match": ledger_committed,
        "ledger_sha_frozen": not EXPECTED_LEDGER_SHA256 or hashlib.sha256(ledger_raw).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_has_twenty_five_equations": all(f"52.{number}" in theory for number in range(1, 26)),
        "theory_states_freeze_rule": "Freeze evidence, not ontology" in theory,
        "theory_has_explicit_frontier": "## 13. Explicit frontier" in theory,
        "theory_names_typed_path_groupoid": "path-groupoid representation must stay typed" in theory,
        "atlas_has_eleven_lineage_rows": all(name in atlas for name in ("poly", "ETP", "EML", "fold", "factorization", "object-per-dimension", "Work2 topology", "metric", "associahedron", "positive/amplituhedron", "compiler/search")),
        "atlas_has_coefficient_selector": "## Transport coefficient selector" in atlas,
        "charter_marks_Theory52_closure": "## 13. Theory 52 closure" in (root() / "smooth-weighted-relation-chart.md").read_text(),
        "typed_complex_updated": "Post–Theory-51 smooth observer lattice" in (root() / "typed-complex.md").read_text(),
        "fold_document_updated": "Theory 52: smooth folds" in (root() / "operation-fold-geometry.md").read_text(),
        "metric_atlas_updated": "Theory 52 smooth connection" in (root() / "distortion-associahedral-atlas.md").read_text(),
        "relation_chart_updated": "Theory 52 smooth weighted enrichment" in (root() / "geometric-relation-chart.md").read_text(),
        "twenty_three_Lean_theorems": len(theorem_names) == 23,
        "Lean_has_no_proof_escape": all(not re.search(pattern, Lean, flags=re.MULTILINE) for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "observer_lattice_published": any(row.kind == "residual-observer-lattice" for row in RECORDS),
        "typed_transport_published": any(row.kind == "typed-root-path-representations" for row in RECORDS),
        "relative_ETP_published": any(row.kind == "representation-relative-ETP-filling" and row.status == "promoted-scoped-formal" for row in RECORDS),
        "reflection_remains_nonpromoting": evidence[-4]["promoted_candidates"] == [],
        "cleanroom_has_thirteen_attacks": len(evidence[-2]["adversarial_controls"]) == 13,
        "historical_work_replays_zero": all(row.get("historical_work_replays") == 0 for row in evidence),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_raw).hexdigest(),
                   "records": len(RECORDS)},
        "inherited": {"archives": len(evidence), "checks": 291,
                      "historical_work_replays": 0},
        "publication": {"theory": "theory-52.md",
                        "atlas": "smooth-weighted-chart-observer-atlas.md",
                        "living_documents": tuple(path for path, _ in DOC_PINS[2:7]),
                        "formal_spine": DOC_PINS[-1][0]},
        "status_counts": {status: sum(row.status == status for row in RECORDS)
                          for status in sorted({row.status for row in RECORDS})},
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
    ledger_raw = ledger_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        LEDGER_PATH, hashlib.sha256(ledger_raw).hexdigest(),
        len(payload["source_pins"]), payload["inherited"]["archives"],
        payload["inherited"]["checks"], len(RECORDS),
        sum(not row.status.startswith("open-") for row in RECORDS),
        sum(row.status.startswith("open-") for row in RECORDS), 23,
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        0, "Theory-52-publishes-a-residual-observer-lattice-and-typed-path-groupoid-interface-with-thirty-eight-scoped-results-and-twelve-live-reopenings", ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.archives, report.inherited_checks) == (59, 17, 291),
        (report.records, report.closed_or_scoped, report.open_records) == (50, 38, 12),
        report.Lean_theorems == 23,
        report.checks == report.passed == 35,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 775 smooth weighted theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
