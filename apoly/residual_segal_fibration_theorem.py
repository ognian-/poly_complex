"""Work 978: publish Theory 63 from frozen residual-Segal evidence.

This is a read-only publication checker.  It executes no campaign builder,
search, Lean compiler, network operation, or historical experiment.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import re

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work978-residual-Segal-fibration-theorem/v1"
ARCHIVE_PATH = "evidence/residual-Segal-fibration-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-63.json"
THEORY_PATH = "theory-63.md"
ATLAS_PATH = "residual-segal-fibration-atlas.md"
TYPED_PATH = "typed-complex.md"
FOLD_PATH = "operation-fold-geometry.md"
COMPARISON_PATH = "semantic-comparison-atlas.md"
CAMPAIGN_PATH = "residual-segal-fibration-campaign.md"
LEAN_PATH = "env-lean/EnvLean/ResidualSegalFibration.lean"
EXPECTED_ARCHIVE_SHA256 = "9874e407f3e59b4c3c65313285fa6e5747bfaacb88f3fbc583244a4da9d9dbea"
EXPECTED_LEDGER_SHA256 = "9e1974c9b00ada8e604659f79002b16e5981324349fcd3b521098c9002199c39"
EXPECTED_REPORT_DIGEST = "49746f9e2c42bbad6540bd0ce3cc988ae2d5df9cb81f2e28dda11bf4421d596c"

EVIDENCE_PINS = (
    ("evidence/residual-segal-charter-v1.json", "708d19ec94824cbcb02ce3606cb69d8a46b12148b41a12ac408d399968eefb92"),
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/residual-segal-base-v1.json", "5529afef8bf6cc446759d2ba392e8889e903d5a6c668e80d1a472f10a4f18424"),
    ("evidence/work2-residual-Segal-section-v1.json", "2bd9f259558d34802ec5720a823f0cd88228dc27fb47d04e006649999aa25c1c"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/EML-residual-connection-v1.json", "5f06ee43974a8500eacb53ebf0d8bb07b2c734debe72c58b432a60ce0dba0c5f"),
    ("evidence/semantic-connection-classification-v1.json", "5e29451509ae2425faae8bf8bc300b8fda8c1176a3ddf3fefea9b867d3574be7"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/smooth-GKZ-rank-strata-v1.json", "2df0762c2488d3e1e7f3bf881fd7dab8d758c868f24d5817b047c5107cf8836c"),
    ("evidence/factor-orbit-descent-v1.json", "246bc67227c93c40c3a3e076b462ba7f8c5cfeadcb0b0eb2789e93a29a4935d1"),
    ("evidence/symmetric-factor-ramification-v1.json", "891b4ec1762daa85543c766d6343d18f0f0664f39a343d56ef4ba37460a06955"),
    ("evidence/typed-q-Cech-refinement-v1.json", "b03e3d2c5f50a8d482da0728b1e86efe0b4efee966fdfa2a0ffc671abf260edb"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
    ("evidence/Witt-Catalan-reconstruction-v1.json", "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
    ("evidence/associahedral-harmonic-residual-v1.json", "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"),
    ("evidence/Kahler-frontier-reaudit-v1.json", "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"),
    ("evidence/residual-Segal-reflection-corpus-v1.json", "cfbd2e72be787eba343181da5ebceec5ff30aaf9b0a112b3ad80c3e4e5c4b3a7"),
    ("evidence/residual-Segal-reflection-attacks-v1.json", "3e8442195ebb8b5d59b690bccc2bbeb82bd158db96d1681cfdac4d7ee785af95"),
    ("evidence/residual-Segal-blind-search-v1.json", "c2c4eed070b44aca7066c0937e57e6efbaab35357fb97acf591f5633a0185b51"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
    ("evidence/residual-Segal-formal-v1.json", "f1a4dca5a3cb403a2c8956dfa6219449302cfa2e18acd347ad6121454f0896c5"),
)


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
    artifacts = list(extra)
    if work is not None:
        artifacts.append(f"work-{work}.md")
    return TheoremRecord(
        f"T63.{number}", kind, status, statement, scope,
        tuple(dependencies), tuple(dict.fromkeys(artifacts)),
    )


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "A guarded residual packet separates base, value, proof, phase, metric, factor, descent, connection, curvature, and provenance.", "Works 956-978", ("T62.62",), 956, (CAMPAIGN_PATH,)),
    tr(2, "tree-triangulation", "proved-all-arity", "The recursive base-triangle construction is a bijection between n-leaf planar binary trees and triangulations of the (n+1)-gon.", "all n >= 1", ("T63.1",), 957),
    tr(3, "recursive-inverse", "proved-all-arity", "The base-triangle inverse and recursive tree-to-triangulation map are mutual inverses.", "all n >= 1", ("T63.2",), 957),
    tr(4, "rotation-flip-incidence", "proved-all-arity", "Tree rotations correspond exactly to diagonal flips under the recursive bijection.", "all n >= 2", ("T63.2", "T63.3"), 957),
    tr(5, "operadic-grafting", "proved-all-arity", "Tree grafting corresponds to polygon insertion at the matching boundary edge.", "nonsymmetric operadic composition", ("T63.2", "T63.3"), 957),
    tr(6, "carrier-audit", "verified-finite", "The implementation satisfies inverse, incidence, and graft laws on 626 objects, 1728 edges, and 891 grafts.", "through eight leaves", ("T63.2", "T63.4", "T63.5"), 957),
    tr(7, "path-Segal", "proved-finite-structural", "Composable path strings have exact Segal decomposition through degree three.", "three-truncated path object", ("T63.4",), 958),
    tr(8, "associahedral-fillers", "proved-finite-homology", "Declared square and pentagon fillers kill graph H1 and retain the K5 boundary H2 class.", "five-leaf carrier", ("T63.7",), 958),
    tr(9, "unfilled-parallel-paths", "proved-separation", "Structural paths outside declared boundaries do not acquire semantic fillers.", "finite residual Segal base", ("T63.7", "T63.8"), 958),
    tr(10, "typed-computad", "promoted-scoped-definition", "Relative cells retain distinct square, pentagon, Yang-Baxter, hexagon, and higher-coherence signatures.", "relative degrees 0-3", ("T63.1", "T63.7"), 958),
    tr(11, "Segal-count-control", "proved-counterexample", "Common observed values and correct Segal cardinalities do not construct missing arrows or fillers.", "finite carrier", ("T63.7", "T63.9"), 958),
    tr(12, "Work2-section", "proved-native-adapter", "The frozen Work2 archive maps as 900 provenance-bearing objects and 508 directed arrows in 392 components.", "frozen Work2 archive", ("T63.1",), 959),
    tr(13, "Work2-height-one", "proved-exact-finite", "The global Work2 graph is a height-one forest and supplies no composable pair.", "900-object archive", ("T63.12",), 959),
    tr(14, "parented-event", "proved-native-higher-section", "A supplied common-parent three-event has dimensions (4,6,4,1), boundary ranks (1,3,3,1), and contractible simplex.", "one frozen event over F2,F3,F5", ("T63.12",), 959),
    tr(15, "parent-control", "proved-counterexample", "The same formal shell without a common source parent is not a native Work2 higher cell.", "parented-event interface", ("T63.14",), 959),
    tr(16, "ETP-E4-lift", "proved-native-adapter", "The E4 macro/definition expansion has an oriented provenance-rich degree-two lift.", "frozen ETP fibre", ("T63.10",), 960),
    tr(17, "ETP-Peiffer-lift", "proved-native-adapter", "The E46 sibling-order Peiffer comparison has an oriented degree-two lift.", "frozen ETP fibre", ("T63.10",), 960),
    tr(18, "ETP-open-horns", "verified-open-boundary", "E4 short/long, native square, and native triangle targets remain unfilled with defect rank three.", "five ETP targets", ("T63.16", "T63.17"), 960),
    tr(19, "boundary-shape-nonconservative", "proved-counterexample", "Two independent-square boundary roles can differ in native constructor realizability.", "ETP degree two", ("T63.17", "T63.18"), 960),
    tr(20, "ETP-directedness", "proved-type-boundary", "A supplied ETP cell gives neither its reverse nor a degree-three coherence by completion.", "partial directed section", ("T63.16", "T63.17"), 960),
    tr(21, "EML-exact-edge-cochain", "proved-exact", "Endpoint-defined raw EML edge residuals are the exact cochain dF and have zero face period.", "safe-real pentagon", ("T63.7",), 961),
    tr(22, "EML-jet-exactness", "proved-exact-finite", "First-jet endpoint residuals can be nonzero on every edge while their pentagon sum vanishes.", "safe-real first jets", ("T63.21",), 961),
    tr(23, "addition-horizontal-control", "proved-finite", "Addition has equal values and first jets across every pentagon presentation.", "four-input pentagon", ("T63.21",), 961),
    tr(24, "independent-transport-gate", "proved-separation", "Nonzero endpoint variation is not connection curvature; independent transport is required.", "connection interface", ("T63.21", "T63.22"), 961),
    tr(25, "associativity-horizontality", "proved-all-inputs", "A binary tree-evaluation section is horizontal on every rotation iff the operation is associative.", "all binary operations and contexts", ("T63.4",), 962),
    tr(26, "two-point-operation-audit", "proved-exhaustive-finite", "Exactly eight of sixteen binary operations on a labelled two-point set are associative and horizontal.", "two-element carrier", ("T63.25",), 962),
    tr(27, "poly-Catalan-horizontal", "verified-exact-laws", "Polynomial multiplication and Catalan convolution are horizontal by associativity.", "checked through seven leaves plus algebraic law", ("T63.25",), 962),
    tr(28, "four-connection-predicates", "promoted-classification", "Strict horizontality, supplied weak transport, flat face holonomy, and semantic filler existence are independent predicates.", "residual connection atlas", ("T63.18", "T63.21", "T63.25"), 962),
    tr(29, "nonabelian-curvature", "proved-finite", "Eighteen of 36 Work2-style nonabelian transport panels are curved although their abelian shadows agree.", "S3 transport panels", ("T63.24", "T63.28"), 962),
    tr(30, "Yang-Baxter-hexagon-separation", "verified-counterexample", "Scalar Yang-Baxter cancellation does not imply either block hexagon.", "finite cyclotomic phase", ("T63.28",), 962),
    tr(31, "total-covariance", "proved-exact-finite", "Covariance splits into covariance of conditional means plus expected conditional covariance.", "finite positive deterministic observers", ("T63.1",), 963),
    tr(32, "positive-vertical-metric", "proved-exact-finite", "The conditional within-fibre term is positive semidefinite and reconstructive.", "finite positive feature families", ("T63.31",), 963),
    tr(33, "nested-conditional-residual", "proved-exact-finite", "Vertical metric residuals add under nested observer folds.", "X to Y to Z deterministic tower", ("T63.31", "T63.32"), 963),
    tr(34, "heptagon-metric-realization", "proved-finite", "The 42 GKZ vectors with harmonic-Catalan weights realize the nested metric split with total rank four.", "heptagon triangulations", ("T63.31", "T63.33"), 963),
    tr(35, "metric-guard-controls", "proved-counterexamples", "Signed weights can make variance negative and nonnested observers provide no residual tower.", "finite controls", ("T63.32", "T63.33"), 963),
    tr(36, "Schur-conditional-adapter", "proved-exact-finite", "Eliminating observer indicators from the joint weighted Gram matrix equals within-fibre covariance.", "heptagon fine and coarse observers", ("T63.31",), 964),
    tr(37, "coupling-as-conditional-means", "proved-exact-finite", "Theory 47 coupling rows are exactly the observer-class conditional feature means.", "full-rank indicator presentation", ("T63.36",), 964),
    tr(38, "Schur-role-reversal", "proved-separation", "The Schur result is the conditional vertical metric, not covariance of group means.", "conditional/Schur adapter", ("T63.31", "T63.36"), 964),
    tr(39, "nested-Schur-residual", "proved-exact-finite", "Fine-to-coarse Schur difference equals the middle conditional residual and is positive semidefinite.", "nested heptagon observers", ("T63.33", "T63.36"), 964),
    tr(40, "singular-indicator-control", "proved-counterexample", "Duplicated indicator columns require quotient/gauge treatment rather than an unchecked inverse.", "observer presentation", ("T63.36",), 964),
    tr(41, "GKZ-parameter-quotient", "proved-exact-finite", "The heptagon exponential family factors through a four-dimensional linear quotient of parameter space.", "42 GKZ vectors", ("T63.34",), 965),
    tr(42, "GKZ-Jacobian-covariance", "proved-finite-calculus", "The positive moment-map Jacobian is the covariance and has rank four throughout the interior.", "positive finite exponential family", ("T63.41",), 965),
    tr(43, "GKZ-rank-strata", "proved-exact-finite", "Boundary maximizer supports realize covariance ranks zero through four.", "five exposed supports", ("T63.42",), 965),
    tr(44, "smooth-stratified-boundary", "proved-type-boundary", "The interior quotient is smooth while its face compactification is stratified rather than globally promoted to a manifold.", "finite GKZ chart", ("T63.41", "T63.43"), 965),
    tr(45, "observer-boundary-singularity", "proved-finite", "Disappearing observer classes make indicator presentations singular on boundary strata.", "GKZ rank strata", ("T63.40", "T63.43"), 965),
    tr(46, "factor-orbit-descent", "proved-exact-algebraic", "Factors descend conservatively as an orbit with semilinear action and permutation cocycle.", "finite symmetric factor charts", ("T63.1",), 966),
    tr(47, "quadratic-nonsplit-factor", "proved-exact-example", "The factors t minus/plus sqrt(2) descend as a swapped orbit but not individually over Q.", "Q(sqrt(2))/Q", ("T63.46",), 966),
    tr(48, "generic-S3-factor-orbit", "proved-finite", "Three generic labelled factors have six lifts and one symmetric coefficient image.", "S3 action", ("T63.46",), 966),
    tr(49, "symmetric-observer-loss", "proved-observer-residual", "Forgetting the permutation cocycle loses five lifts and all label transport.", "generic three-factor orbit", ("T63.48",), 966),
    tr(50, "relative-differential-Fitting", "proved-exact-algebraic", "The zeroth Fitting ideal of the symmetric quotient relative differentials is generated by the Jacobian determinant.", "two- and three-root charts over Q", ("T63.46",), 967),
    tr(51, "quadratic-ramification", "proved-exact-algebraic", "For two roots the Jacobian generator is a-b and the pulled discriminant is its square.", "characteristic-zero quadratic chart", ("T63.50",), 967),
    tr(52, "cubic-Vandermonde", "proved-exact-algebraic", "For three roots the Jacobian determinant is the Vandermonde up to a unit and the pulled discriminant is V squared.", "characteristic-zero cubic chart", ("T63.50",), 967),
    tr(53, "four-observer-ramification-locus", "proved-native-relation", "Ramification, discriminant support, inertia jump, and pullback metric degeneration have the same support.", "symmetric quotient", ("T63.48", "T63.52"), 967),
    tr(54, "ramification-multiplicity", "proved-exact-algebraic", "The ramification divisor has multiplicity one while discriminant and metric determinant have multiplicity two.", "characteristic-zero symmetric quotient", ("T63.52", "T63.53"), 967),
    tr(55, "wild-ramification-boundary", "proved-scope-boundary", "The characteristic-zero Vandermonde theorem does not settle wild characteristic.", "factor ramification", ("T63.50",), 967),
    tr(56, "typed-q-tricomplex", "proved-exact-linear-algebra", "Amplitude, Cech, and refinement form a twelve-dimensional typed braided tricomplex.", "Q[q]/(q2+q+1)", ("T63.10",), 968),
    tr(57, "q-clock-interchange", "proved-exact", "The declared clocks give CA=qAC, RA=qAR, and RC=qCR.", "ordered three-axis totalization", ("T63.56",), 968),
    tr(58, "cubic-total", "proved-exact-linear-algebra", "The clocked total D has D cubed zero and D squared nonzero.", "twelve-dimensional model", ("T63.57",), 968),
    tr(59, "unclocked-control", "proved-counterexample", "Removing clocks leaves a nonzero cube, so a cubic root alone is insufficient.", "same component maps", ("T63.58",), 968),
    tr(60, "independent-degree-axes", "proved-type-boundary", "Attachment, internal N, Cech, refinement, and pro degree remain independent until a law totalizes them.", "typed multicomplex", ("T63.56", "T63.59"), 968),
    tr(61, "S3-action-nerve", "proved-finite", "The regular S3 action groupoid has nerve sizes 6,36,216,1296 through degree three.", "regular S3 torsor", ("T63.7", "T63.46"), 969),
    tr(62, "nonabelian-Cech-cocycle", "proved-exhaustive-finite", "Ordered transition functions satisfy the nonabelian Cech identity; reversing factors fails on 108 triples.", "regular S3 torsor", ("T63.61",), 969),
    tr(63, "collision-inertia-strata", "proved-finite", "Distinct, double, and triple roots have orbit/stabilizer pairs (6,1),(3,2),(1,6).", "S3 factor action", ("T63.48", "T63.61"), 969),
    tr(64, "Catalan-S3-equivariance", "proved-exact-finite", "Integer Catalan convolution commutes with S3 and restricts to invariant data.", "finite regular coefficient families", ("T63.61",), 969),
    tr(65, "coefficient-sensitive-H1", "proved-finite-cohomology", "Rational regular H1 vanishes while a trivial F2 coefficient system has one-dimensional H1.", "finite S3 group cochains", ("T63.61",), 969),
    tr(66, "perfectoid-S3-boundary", "proved-scope-boundary", "The finite action groupoid does not construct a nonsplit perfectoid S3 cover or completed-solid effectivity.", "descent interface", ("T63.62", "T63.65"), 969),
    tr(67, "additive-Witt-Catalan", "proved-exact-integral", "Catalan convolution lifts to W3(Z) using Witt addition and integer scalar multiplication.", "3-typical length-three Witt vectors", ("T63.64",), 970),
    tr(68, "Witt-ghost-square", "proved-exact-finite", "The Catalan lift commutes with ghost coordinates in the torsion-free universal model.", "90 output vectors", ("T63.67",), 970),
    tr(69, "Witt-naturality", "proved-exact-finite", "The additive Witt lift commutes with truncation and finite permutation actions.", "tested length-three families", ("T63.67",), 970),
    tr(70, "Teichmueller-addition-separation", "proved-counterexample", "Integer action, Teichmueller multiplication, and coordinatewise addition are distinct.", "W3(Z) explicit vector", ("T63.67",), 970),
    tr(71, "ghost-torsion-control", "proved-counterexample", "Ghost coordinates cease to be injective after characteristic-three reduction.", "torsion coefficient control", ("T63.68",), 970),
    tr(72, "associahedral-path-fold", "proved-exact-finite", "Enumerated weighted paths equal transfer-matrix powers through length six.", "K4 pentagon", ("T63.7",), 971),
    tr(73, "path-gluing", "proved-exact-finite", "All tested path decompositions m+n satisfy transfer composition.", "positive and cyclotomic sectors", ("T63.72",), 971),
    tr(74, "positive-transfer-convergence", "proved-finite-analytic", "The normalized positive transfer has two-step Doeblin minorization 5/9 and contraction bound 4/9.", "five-state Markov system", ("T63.72",), 971),
    tr(75, "cyclotomic-path-holonomy", "proved-exact-finite", "Forward pentagon holonomy is q squared and cannot be gauged away.", "q cubed equals one", ("T63.72",), 971),
    tr(76, "phase-gauge-classes", "proved-exhaustive-finite", "The 243 vertex gauges produce 81 edge-phase charts with equal closed-path traces.", "pentagon local system", ("T63.75",), 971),
    tr(77, "metric-phase-separation", "proved-counterexample", "Positive and braided transfers can share support and unit norms while their path partitions differ or cancel.", "pentagon transfers", ("T63.74", "T63.75"), 971),
    tr(78, "harmonic-energy-residual", "proved-exact-finite", "Dirichlet energy splits into the boundary Schur form plus a positive interior residual.", "K5 rotation graph", ("T63.36",), 972),
    tr(79, "nested-harmonic-shells", "proved-exact-finite", "Near/far shell elimination equals direct elimination and residual energies add.", "14-vertex cubic graph", ("T63.39", "T63.78"), 972),
    tr(80, "Green-path-series", "proved-exact-plus-convergence", "The killed Green inverse is a convergent adjacency path series with exact finite remainder.", "K5 graph interior", ("T63.74", "T63.78"), 972),
    tr(81, "path-metric-bridge", "proved-native-relation", "Harmonic Schur elimination is a convergent folded path sum.", "finite positive graph", ("T63.72", "T63.78", "T63.80"), 972),
    tr(82, "source-harmonic-boundary", "proved-type-boundary", "The finite graph Dirichlet norm is not the source categorical harmonic-path norm.", "Kahler comparison interface", ("T63.78", "T63.81"), 972),
    tr(83, "Kahler-source-reaudit", "verified-source-audit", "All 29 source obligations, three conjectures, and two questions remain open after the stronger finite adapters.", "arXiv:2609.00978v1", ("T63.44", "T63.66", "T63.82"), 973),
    tr(84, "Question-6.24-route", "promoted-research-route", "Finite harmonic approximation, uniform limit, additive descent, and source harmonic identification form a four-gate route.", "source Question 6.24", ("T63.67", "T63.80", "T63.83"), 973),
    tr(85, "Conjecture-7.10-analogue", "verified-finite-analogue", "Finite Dirichlet existence, uniqueness, and reconstruction give an analogue but not the source harmonic-path theorem.", "finite graph versus source category", ("T63.78", "T63.83"), 973),
    tr(86, "Kahler-interface-type-mismatch", "proved-audit-boundary", "The finite norm, Witt descent, and source ramp-function equation do not yet inhabit one composable diagram.", "five audited interfaces", ("T63.83", "T63.84"), 973),
    tr(87, "anonymous-reflection-corpus", "validated-method", "Eighty anonymous rows in ten balanced families are separated from 36 withheld attacks.", "Works 957-973 frozen evidence", ("T63.86",), 974),
    tr(88, "blind-residual-search", "validated-method", "Six sieves retain 22 requests and 88 derivations, reject six data overclaims, and promote zero.", "anonymous corpus only", ("T63.87",), 975),
    tr(89, "cleanroom-dispositions", "verified-cleanroom", "Independent reconstruction yields five new theorems, eight verifications, two separations, and seven retained requests.", "22 blind requests", ("T63.88",), 976),
    tr(90, "residual-Gram-projector", "proved-exact-cleanroom", "Schur of Gram[X Z] equals the Gram matrix after orthogonal residualization by Z.", "full-column-rank rational matrices", ("T63.31", "T63.36", "T63.78", "T63.89"), 976),
    tr(91, "operadic-product-collar", "proved-all-arity-cleanroom", "Fixed-slot grafting embeds a Cartesian rotation chart; inner/outer moves commute and seam moves form a transverse collar.", "all tree arities; 42 finite panels", ("T63.5", "T63.89"), 976),
    tr(92, "integral-action-norm-interchange", "proved-exact-cleanroom", "Every integer-linear operator commutes with finite reindexing and the division-free norm sum.", "coefficient abelian groups", ("T63.64", "T63.67", "T63.89"), 976),
    tr(93, "reflection-attacks", "verified-cleanroom", "All 36 withheld mutations are rejected with their missing guard.", "cleanroom attack suite", ("T63.89",), 976),
    tr(94, "formal-spine", "proved-formal-shadow", "Forty-nine warning-free Lean theorems formalize ten finite algebraic groups and authority separations.", "Lean 4.33.0", ("T63.25", "T63.58", "T63.90", "T63.91", "T63.92"), 977, (LEAN_PATH,)),
    tr(95, "Theory-63-synthesis", "promoted-scoped-synthesis-formal", "An all-arity operadic carrier supports typed proof, semantic, metric, factor, descent, path, and harmonic charts with reconstructive residuals and explicit collars.", "Theory 63", ("T63.28", "T63.54", "T63.60", "T63.81", "T63.90", "T63.91", "T63.94"), 978, (THEORY_PATH, ATLAS_PATH, TYPED_PATH, FOLD_PATH, COMPARISON_PATH, CAMPAIGN_PATH, LEAN_PATH)),
    tr(96, "Work2-ETP-comparison", "open-native-higher-map", "Construct native weak composition between Work2 parented events and the remaining ETP horns.", "proof higher category", ("T63.14", "T63.18", "T63.91")),
    tr(97, "ETP-coherence-completion", "open-proof-constructors", "Construct short/long, square, triangle, and degree-three ETP fillers with full provenance.", "ETP section", ("T63.18", "T63.20")),
    tr(98, "EML-branch-local-system", "open-analytic", "Replace principal-branch EML samples by germs or a root/log local system with native transport.", "complex elementary functions", ("T63.21", "T63.24", "T63.91")),
    tr(99, "residual-Gram-globalization", "open-functional-analysis", "Extend residual-Gram reconstruction to singular, sheaf-valued, Hilbert-module, derived, or solid settings.", "global metric/descent charts", ("T63.90",)),
    tr(100, "operadic-collar-coherence", "open-higher-geometry", "Glue overlapping product charts and their seam collars into a coherent higher operadic atlas.", "all-arity carrier", ("T63.91", "T63.95")),
    tr(101, "wild-derived-ramification", "open-factor-geometry", "Compare cotangent/Fitting, inertia, discriminant, and metric residuals beyond the tame symmetric quotient.", "wild and derived factor charts", ("T63.54", "T63.55")),
    tr(102, "Witt-perfectoid-comparison", "open-padic", "Realize the additive Witt operator on a chosen perfectoid tilt and prove the required effectivity.", "perfectoid/solid descent", ("T63.66", "T63.67", "T63.71")),
    tr(103, "source-harmonic-comparison", "open-source-conjecture", "Put Green approximations, additive descent, and the ramp-function harmonic equation in one native source diagram.", "arXiv:2609.00978v1", ("T63.84", "T63.86")),
    tr(104, "continuum-path-integral", "open-analysis", "Construct continuum measure, convergence, and certified approximation beyond finite transfer sums.", "path-integral frontier", ("T63.72", "T63.77", "T63.81")),
    tr(105, "reflective-higher-chart", "open-reflection", "Add projector, product-collar, and action/norm productions while retaining independent reconstruction as promotion authority.", "global relation complex", ("T63.88", "T63.89", "T63.95")),
)


def read_json(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def internal_digest_exact(data):
    for key in ("archive_digest", "corpus_digest", "attack_digest", "ledger_digest"):
        if key in data:
            return data[key] == digest({**data, key: ""})
    return False


def ledger_payload():
    closed = sum(not record.status.startswith("open-") for record in RECORDS)
    return seal_payload({
        "format_version": 1,
        "records": RECORDS,
        "summary": {
            "records": len(RECORDS),
            "closed_or_scoped": closed,
            "open": len(RECORDS) - closed,
        },
    }, key="ledger_digest")


def evidence_rows():
    rows = []
    for path, expected in EVIDENCE_PINS:
        data = read_json(path)
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "hash_exact": sha256_path(path) == expected,
            "digest_exact": internal_digest_exact(data),
            "check_count": data.get("check_count"),
            "passed": data.get("passed"),
            "failures": data.get("failures"),
            "historical_work_replays": data.get("historical_work_replays", 0),
        })
    return tuple(rows)


def evidence_payload():
    rows = evidence_rows()
    ledger = ledger_payload()
    theory = (root() / THEORY_PATH).read_text(encoding="utf-8")
    atlas = (root() / ATLAS_PATH).read_text(encoding="utf-8")
    typed = (root() / TYPED_PATH).read_text(encoding="utf-8")
    fold = (root() / FOLD_PATH).read_text(encoding="utf-8")
    comparison = (root() / COMPARISON_PATH).read_text(encoding="utf-8")
    campaign = (root() / CAMPAIGN_PATH).read_text(encoding="utf-8")
    lean = (root() / LEAN_PATH).read_text(encoding="utf-8")
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean, flags=re.MULTILINE))
    formal = read_json(EVIDENCE_PINS[-1][0])
    carrier = read_json(EVIDENCE_PINS[1][0])
    work2 = read_json(EVIDENCE_PINS[3][0])
    etp = read_json(EVIDENCE_PINS[4][0])
    classification = read_json(EVIDENCE_PINS[6][0])
    qcomplex = read_json(EVIDENCE_PINS[12][0])
    kahler = read_json(EVIDENCE_PINS[17][0])
    search = read_json(EVIDENCE_PINS[20][0])
    cleanroom = read_json(EVIDENCE_PINS[21][0])
    seen = set()
    dependencies = artifacts = True
    for record in ledger["records"]:
        dependencies &= all(dep.startswith("T62.") or dep in seen for dep in record.dependencies)
        artifacts &= all((root() / path).exists() for path in record.artifacts)
        seen.add(record.id)
    inherited_checks = sum(row["check_count"] for row in rows)
    checks = {
        "twenty_three_evidence_hashes_exact": len(rows) == 23 and all(row["hash_exact"] for row in rows),
        "twenty_three_evidence_digests_exact": all(row["digest_exact"] for row in rows),
        "all_inherited_evidence_passes": all(row["check_count"] == row["passed"] and row["failures"] == 0 for row in rows),
        "inherited_286_checks": inherited_checks == 286,
        "historical_work_replays_zero": all(row["historical_work_replays"] == 0 for row in rows),
        "ledger_105_records": ledger["summary"] == {"records": 105, "closed_or_scoped": 95, "open": 10},
        "ledger_ids_unique_ordered": tuple(record.id for record in ledger["records"]) == tuple(f"T63.{index}" for index in range(1, 106)),
        "ledger_dependencies_resolved": dependencies,
        "ledger_artifacts_exist": artifacts,
        "last_ten_frontiers_open": all(record.status.startswith("open-") for record in ledger["records"][-10:]),
        "all_nine_layers_earned": "All nine independent campaign layers are earned" in theory and "All nine independent layers were earned" in campaign,
        "theory_is_scoped_atlas": all(marker in theory for marker in ("Residual Segal atlas theorem", "No clause promotes another clause's authority", "residual-Gram projector law", "residual collar", "All 29")),
        "atlas_has_core_selectors": all(marker in atlas for marker in ("Carrier selector", "Operadic product/collar selector", "Residual-Gram selector", "Factorization selector", "Reflection selector")),
        "typed_complex_integrates_Theory63": "Theory 63 residual Segal atlas" in typed and "TC.63.3" in typed,
        "fold_geometry_integrates_Theory63": "Theory 63: projector folds" in fold and "OFG.63.2" in fold,
        "comparison_atlas_integrates_Theory63": "Theory 63 upgrades that finite bridge" in comparison,
        "carrier_all_arity_receipt": len(carrier["arity_panels"]) == 8 and len(carrier["graft_panels"]) == 20,
        "Work2_split_depth_recorded": work2["graph_section"]["objects"] == 900 and work2["parented_event_section"]["dimensions"] == [4, 6, 4, 1],
        "ETP_two_lifts_three_horns": sum(row["constructor_supplied"] for row in etp["section_rows"]) == 2 and sum(not row["constructor_supplied"] for row in etp["section_rows"]) == 3,
        "connection_classification_recorded": len(classification["finite_operation_panel"]) == 16 and classification["Work2_nonabelian_curvature"]["curved"] == 18,
        "q_tricomplex_retains_axes": len(qcomplex["basis"]) == 12 and qcomplex["power_ranks"]["D3"] == 0 and qcomplex["power_ranks"]["D2"] > 0,
        "Kahler_boundary_retained": kahler["source_obligations_open"] == 29 and kahler["new_source_closures"] == 0,
        "blind_search_has_no_authority": search["promotion_count"] == 0 and search["derivation_count"] == 88,
        "cleanroom_dispositions_exact": cleanroom["status_counts"] == {"proved-new-scoped": 5, "proved-separation": 2, "retained-request": 7, "verified-existing-scoped": 8},
        "all_attacks_caught": len(cleanroom["attack_decisions"]) == 36 and all(row["caught"] for row in cleanroom["attack_decisions"]),
        "formal_receipt_passes": formal["check_count"] == formal["passed"] == 26 and formal["failures"] == 0 and formal["Lean_compilation"]["exit_code"] == 0,
        "forty_nine_formal_theorems_match": len(theorem_names) == 49 and tuple(formal["theorem_names"]) == theorem_names,
        "formal_scope_has_no_escape": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "publication_runs_no_builder_search_Lean_or_network": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "evidence_rows": rows,
        "ledger": {
            "path": LEDGER_PATH,
            "sha256": sha256_bytes(payload_bytes(ledger)),
            "summary": ledger["summary"],
        },
        "formal": {
            "path": LEAN_PATH,
            "theorems": theorem_names,
            "frozen_compile": formal["Lean_compilation"],
            "compiler_executed_by_Work978": False,
        },
        "campaign": {
            "works": [956, 978],
            "success_layers_earned": 9,
            "inherited_checks": inherited_checks,
            "reflection": {"requests": 22, "derivations": 88, "promotions_by_search": 0, "attacks_caught": 36},
        },
        "public_surface": (THEORY_PATH, ATLAS_PATH, LEDGER_PATH, TYPED_PATH, FOLD_PATH, COMPARISON_PATH, CAMPAIGN_PATH, LEAN_PATH),
        "authority": {
            "proved": "all-arity operadic incidence; finite/scoped semantic, metric, factor, descent, path, harmonic, reflection, and formal clauses",
            "sourced": "primary Kähler paper statements only under their source hypotheses",
            "open": "ten ledger frontiers including source conjectures, analytic globalization, wild ramification, and collared higher coherence",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ledger_path: str
    ledger_sha256: str
    evidence_rows: int
    inherited_checks: int
    ledger_records: int
    closed_or_scoped: int
    open_records: int
    formal_theorems: int
    success_layers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = evidence_payload()
    raw = payload_bytes(data)
    ledger_raw = payload_bytes(ledger_payload())
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
        and (root() / LEDGER_PATH).exists()
        and (root() / LEDGER_PATH).read_bytes() == ledger_raw
    )
    summary = data["ledger"]["summary"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), LEDGER_PATH,
        sha256_bytes(ledger_raw), len(data["evidence_rows"]),
        data["campaign"]["inherited_checks"], summary["records"],
        summary["closed_or_scoped"], summary["open"],
        len(data["formal"]["theorems"]), data["campaign"]["success_layers_earned"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Theory-63-publishes-an-all-arity-operadic-residual-Segal-atlas-with-projector-metric-factor-descent-path-and-collar-theorems-while-retaining-ten-native-frontiers",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-ledger", action="store_true")
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_ledger:
        print(payload_bytes(ledger_payload()).decode("ascii"), end="")
        return
    if args.emit_evidence:
        print(payload_bytes(evidence_payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
