#!/usr/bin/env python3
"""Append-only grammar, atlas, and SQLite integration, Works 6496--6497."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    6496: ("theory148-atlas-grammar-delta.md", "Theory 148 atlas and grammar delta", r"""
Theory 148 is appended as a content-addressed delta over Theory 147.  The
grammar records 194 completed receipts, seventy-five typed results and
separators, twelve reflective schemas, and twelve open constructions.  The
atlas retains all 3,240 Fermat orbit--matching proof routes, rather than only
the compressed compiler choices, together with exact, near, negative,
independent, formal, scale-coherent, and residual evidence.
"""),
    6497: ("theory148-SQLite-projection-parity.md", "Theory 148 SQLite projection parity", r"""
The recursively reconstructed JSONL atlas and its disposable in-memory
SQLite projection have equal collection counts and semantic digest.  Indexed
queries recover every Theory 148 Work, result, Fermat matching route, search
witness, hostile control, prospective outcome, independent check, formal
shadow, and open residual.  JSONL remains the append-only source of truth;
SQLite remains the default query adapter.
"""),
}
SLUGS = {w: "Theory148-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PARENT_GRAMMAR = "atlas-deltas/theory147/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory147/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory148"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PANEL = ROOT / "theory148-atlas-integration-panel.json"

PHASES = (
    ("governance", 6302, 6311), ("stable-charts", 6312, 6336),
    ("cycle-certificates", 6337, 6366), ("Fermat-generator", 6367, 6401),
    ("multiscale-engine", 6402, 6441), ("K2-cap", 6442, 6466),
    ("orthogonal-clients", 6467, 6481), ("reflection", 6482, 6491),
    ("assurance", 6492, 6495),
)

# name, lineage, status, Work, carrier, typed features
RESULTS = (
    ("SignedCechDeRhamTotalizer", "charts", "native-exact", 6315, "P1 bounded total complex", ("Cech", "deRham", "signed-differential")),
    ("P1ResidueClass", "charts", "native-exact", 6319, "unique t^-1 dt cokernel class", ("residue", "H2", "Laurent-mode")),
    ("ResidueGysinComparison", "charts", "native-exact", 6322, "localization--divisor--Gysin triangle", ("localization", "residue", "Gysin")),
    ("CommonRefinementHomotopy", "charts", "native-exact", 6325, "two address maps chain-homotopic", ("refinement", "chain-map", "homotopy")),
    ("FermatJacobianUnitWitness", "charts", "native-exact", 6327, "Euler--Jacobian unit identity", ("Fermat-X7", "Jacobian", "smoothness")),
    ("FermatTransitionCocycle", "charts", "native-exact", 6329, "localized equation and residue transition ledger", ("chart-transition", "unit", "triple-cocycle")),
    ("MetricIntervalNerve", "metrics", "native-exact", 6332, "four-interval nerve f=(4,5,2,0)", ("metric-cover", "nerve", "homology")),
    ("MetricNerveStableTube", "metrics", "analytic-certified", 6333, "nerve stable for epsilon below one tenth", ("metric-margin", "stability", "interval")),
    ("MetricNerveCriticalControl", "metrics", "native-separator", 6334, "nerve changes at epsilon three twentieths", ("metric-margin", "hostile-control", "scale")),
    ("BiLipschitzMarginTransport", "metrics", "native-exact", 6335, "affine scale-three margin law", ("bi-Lipschitz", "metric", "refinement")),

    ("SparsePolynomialCertificateKernel", "cycle", "native-implementation", 6339, "exact rational sparse Buchberger checker", ("polynomial", "Groebner", "exact")),
    ("RegularKoszulFixture", "cycle", "native-exact", 6341, "regular sequence (x,y)", ("regular-sequence", "Koszul", "LCI")),
    ("NonregularKoszulSeparator", "cycle", "native-obstruction", 6342, "(x^2,xy) has annihilator", ("nonregular", "annihilator", "hostile-control")),
    ("MatchingPlaneIdeal", "cycle", "native-exact", 6343, "three paired linear forms in P5", ("homogeneous-ideal", "plane", "Fermat-X7")),
    ("FermatPlaneContainment", "cycle", "native-exact", 6344, "Fermat polynomial factors through plane equations", ("factorization", "containment", "degree7")),
    ("ProjectiveCoverWitness", "cycle", "native-exact", 6347, "degree-sixth-power cover sharp at total degree sixteen", ("Nullstellensatz", "projective-cover", "monomial")),
    ("RootPlaneLCIDescent", "cycle", "native-exact", 6350, "two local generators and triple conormal cocycle", ("LCI", "localization", "descent")),
    ("MatchingPlaneSaturation", "cycle", "native-exact", 6352, "homogeneous linear plane saturated", ("saturation", "ideal", "projective")),
    ("AdmissibleGraphCycle", "cycle", "native-exact", 6359, "proper zero/infinity faces with hostile rejection", ("graph-cycle", "face-admissibility", "properness")),
    ("GraphBlochBoundary", "cycle", "native-exact", 6360, "graph boundary [a]-[b]", ("Bloch-boundary", "graph", "cycle-complex")),
    ("GuardedCycleGAGA", "cycle", "native-scoped", 6363, "projective coherent ideal analytification", ("GAGA", "coherent-ideal", "guard")),
    ("LocalToGlobalCycleBundle", "cycle", "native-scoped", 6366, "construct--descend--receiver proof bundle", ("local-cycle", "descent", "receiver")),

    ("FermatCharacterCensus", "Fermat-Hodge", "native-exact", 6368, "6666 primitive eigenspace characters", ("Fermat-X7", "character", "Hodge-type")),
    ("FermatRationalHodgeSector", "Fermat-Hodge", "native-exact", 6369, "1860 rational primitive (2,2) characters", ("rational-Hodge", "Galois", "primitive")),
    ("FermatGaloisOrbitBasis", "Fermat-Hodge", "native-exact", 6370, "310 free orbits of rank six", ("Galois-orbit", "rank6", "basis")),
    ("PerfectMatchingCoverage", "Fermat-Hodge", "native-exact", 6373, "fifteen overlapping 216-dimensional packets", ("matching", "coverage", "alternate-route")),
    ("RootLabelledPlaneSchema", "Fermat-Hodge", "native-construction", 6376, "5145 root-plane schemas with LCI descent", ("root-plane", "LCI", "schema")),
    ("RamanujanOrbitKernel", "Fermat-Hodge", "native-exact", 6378, "343-label integer kernel 6/-1", ("Ramanujan", "Galois-trace", "fold")),
    ("OrbitFourierSupport", "Fermat-Hodge", "native-exact", 6379, "7776 exact support tests", ("Fourier", "character-receiver", "support")),
    ("OrbitHammingGramRankSix", "Fermat-Hodge", "native-exact", 6381, "six translated cycles, Gram eigenvalue 49", ("Hamming", "Gram", "rank6")),
    ("FermatPrimitiveRank1860", "Fermat-Hodge", "native-exact", 6382, "direct sum of 310 rank-six constituents", ("primitive-rank", "rational-cycle", "direct-sum")),
    ("AmbientLefschetzSplit", "Fermat-Hodge", "native-exact", 6383, "ambient rank one plus primitive rank 1860", ("Lefschetz", "ambient", "primitive")),
    ("LazyFermatCycleCompiler", "Fermat-Hodge", "native-implementation", 6389, "typed sparse rational target to plane macrocycle", ("proof-generator", "lazy", "denominator")),
    ("FourReceiverCertificate", "Fermat-Hodge", "native-scoped", 6396, "character, Gram, LCI, and Cech receivers", ("independent-receiver", "cycle-proof", "intersection")),
    ("FermatProofCorpus", "Fermat-Hodge", "native-implementation", 6400, "positive and hostile compiler fixtures", ("proof-corpus", "hostile-control", "compression")),

    ("FiveAxisScaleLattice", "multiscale", "native-construction", 6402, "cover, expansion, degree, filtration, approximation", ("scale", "product-order", "virtual-complex")),
    ("TypedFibreEClass", "multiscale", "native-implementation", 6405, "union-find restricted to a typed fibre", ("eclass", "typed-fibre", "congruence")),
    ("CrossFibreEqualitySeparator", "multiscale", "native-obstruction", 6406, "different scales require comparison arrows", ("cross-scale", "guard", "residual")),
    ("RefinementResidualCalculus", "multiscale", "native-construction", 6408, "exact, lossy, approximate, and open arrows", ("refinement", "residual", "scale")),
    ("RefinementNaturality", "multiscale", "native-exact", 6410, "commuting squares and coherence cubes", ("naturality", "higher-cell", "refinement")),
    ("DemandDrivenMaterialization", "multiscale", "native-implementation", 6411, "finite region refined on demand", ("lazy", "materialization", "macrocell")),
    ("CacheValidityRegion", "multiscale", "native-construction", 6412, "guarded semantic and numerical cache", ("cache", "domain", "approximation")),
    ("MultiscaleSievePortfolio", "multiscale", "native-implementation", 6428, "homological, spectral, degree, support ordering", ("homological-sieve", "spectral-sieve", "adaptive")),
    ("TwoAxisRelaxedSearch", "multiscale", "heuristic-nonproof", 6430, "partial similarities across two controlled axes", ("relaxed-search", "two-axis", "candidate")),
    ("MultiscaleMultiInputSearch", "multiscale", "heuristic-nonproof", 6431, "up to three typed inputs", ("multi-input", "grammar", "search")),
    ("MatchedSearchBenchmark", "multiscale", "matched-scoped", 6439, "flat, egraph, and hybrid agree on twelve queries", ("benchmark", "egraph", "higher-cell")),
    ("PersistentMultiscaleStore", "multiscale", "native-implementation", 6441, "2274 content-addressed records", ("persistent-store", "JSONL", "SQLite")),

    ("K2CornerTensor", "K2-Chow", "native-exact", 6444, "42 nonzero response channels cancel in total boundary", ("Gersten", "corner", "response")),
    ("HorizontalK2Noncycle", "K2-Chow", "native-obstruction", 6447, "horizontal component has nonzero corner", ("relative-K2", "boundary", "noncycle")),
    ("ResponseFixedSameSurfaceNoGo", "K2-Chow", "native-scoped-obstruction", 6448, "same-support cap incompatible with retained response", ("linear-system", "fixed-response", "bounded-scope")),
    ("SeparableOuterProductSeparator", "K2-Chow", "native-scoped-obstruction", 6455, "auxiliary supports project to the basic obstruction", ("factorization", "outer-product", "no-go")),
    ("AdmissibleEdgeGraphLibrary", "K2-Chow", "native-exact", 6459, "seven admissible graph chains and fourteen faces", ("graph-cycle", "admissibility", "library")),
    ("BoundaryGraphRelift", "K2-Chow", "native-scoped", 6458, "tame divisor realized as graph boundary", ("boundary-relift", "graph", "higher-Chow")),
    ("BoundedPrismNoGo", "K2-Chow", "native-bounded-obstruction", 6462, "729 gauge-fixed prism coefficients exhausted", ("bounded-search", "prism", "separator")),
    ("BiRelativeGerstenBlochTotalizer", "K2-Chow", "typed-construction", 6466, "mixed total boundary closes but absolute source absent", ("bi-relative", "totalizer", "open-cap")),

    ("MoritaCornerIndexTwo", "spectral", "native-exact", 6468, "right corner reduces index four to two", ("Morita", "index", "two-axis")),
    ("PositiveMoritaNormalizationNoGo", "spectral", "native-scoped-obstruction", 6469, "positive two-axis sums have index at least two", ("positive", "integral-index", "separator")),
    ("VirtualMoritaBezoutClass", "spectral", "native-exact", 6470, "2[Dx]-[Dz] has virtual index one", ("KK", "Bezout", "virtual")),
    ("CoupledPolarClosedForm", "Kahler", "native-exact", 6473, "nonnormal 2x2 polar factor", ("polar", "closed-form", "nonnormal")),
    ("CoupledPolarHessianTube", "Kahler", "analytic-certified", 6474, "one-tenth tube with positive Hessian", ("Hessian", "interval", "coercivity")),
    ("FullKahlerIntervalSeparator", "Kahler", "open-separator", 6475, "surrogate sign does not transfer to full response", ("superconnection", "interval-residual", "guard")),
    ("FoxEdgeSubdivision", "discrete-Lie", "native-exact", 6477, "constant increments fold to parent cocycle", ("Fox", "subdivision", "fold")),
    ("NormalizedSubdivisionEnergy", "discrete-Lie", "native-exact", 6478, "conductance scaling preserves energy two", ("energy", "metric", "refinement")),
    ("FoxFiniteElementRate", "discrete-Lie", "native-exact", 6479, "quadratic path error 1/(3n^2)", ("finite-element", "convergence", "energy")),

    ("StableChartTotalizerSchema", "reflection", "promoted-schema", 6490, "chart/refinement/residue composite", ("chart", "refinement", "Gysin")),
    ("GaloisTraceFold", "reflection", "promoted-schema", 6484, "six character observers folded to rational orbit", ("Galois", "trace", "fold")),
    ("DescentReceiverIntersection", "reflection", "promoted-schema", 6485, "local construction, descent, receiver intersection", ("descent", "receiver", "proof-generator")),
    ("ProofRelevantScaleFibre", "reflection", "promoted-architecture", 6488, "proof compiler represented in relation grammar", ("reflectivity", "scale", "proof-route")),
    ("ReflectiveBoundaryGraphRelift", "reflection", "promoted-schema", 6486, "failed cap supplies next carrier", ("boundary", "relift", "residual")),
    ("RationalMetricRefinement", "reflection", "promoted-schema", 6487, "metric fold stores distortion", ("metric", "refinement", "distortion")),
    ("LazyCycleCompilerSchema", "reflection", "promoted-schema", 6490, "typed target through demand materialization", ("lazy", "cycle", "compiler")),
    ("OperationalReflectivity", "reflection", "native-scoped", 6488, "search architecture represented, native checker external", ("self-model", "search", "authority")),

    ("Independent93", "assurance", "read-free", 6492, "93 independent finite reconstructions", ("assurance", "independent", "finite")),
    ("Formal80", "assurance", "warning-free-Lean", 6493, "80 scoped theorem shadows", ("assurance", "formal", "scope")),
    ("ProspectiveHostileClosure", "assurance", "prospective-negative", 6494, "100 outcomes and 128 hostile rejections", ("assurance", "prospective", "negative-control")),
)

SCHEMAS = (
    ("ScaleRefinement", ("typed-fibre", "scale-order"), "RefinementArrow"),
    ("CrossFibreResidual", ("coarse-object", "fine-object", "comparison"), "TypedResidual"),
    ("RefinementNaturality", ("refinement", "rewrite"), "NaturalityCell"),
    ("CoherenceCube", ("independent-refinements", "naturality-squares"), "HigherCoherence"),
    ("GaloisTraceFold", ("cyclotomic-family", "Galois-orbit"), "RationalOrbitObject"),
    ("RamanujanOrbitCycle", ("matching-plane-family", "Ramanujan-kernel"), "RankSixCycleBlock"),
    ("LocalDescent", ("local-LCI", "transition-units", "triple-cocycle"), "GlobalCycleProvenance"),
    ("ReceiverIntersection", ("character", "intersection", "LCI", "Cech"), "ProofCertificate"),
    ("LazyCycleCompile", ("typed-target", "orbit-router", "demand"), "CycleMacrocomplex"),
    ("BoundaryGraphRelift", ("tame-function", "support-divisor", "graph"), "BiRelativeChain"),
    ("RationalMetricRefinement", ("metric-margin", "interval-bound", "fold"), "DistortionResidual"),
    ("NormalizedEnergySubdivision", ("cocycle", "subdivision", "conductance"), "EnergyIsometry"),
)

OPEN = (
    ("ProveClassicHodgeBridge", ("LocalToGlobalCycleBundle", "arbitrary-rational-Hodge-class"), "ClassicHodgeBridge", "reverse cycle construction remains absent"),
    ("SaturateFermatIntegralLattice", ("FermatPrimitiveRank1860", "integral-intersection-lattice"), "IntegralFermatCycles", "lattice index and primitivity remain unknown"),
    ("TransportFermatDeformations", ("LazyFermatCycleCompiler", "Gauss-Manin-transport"), "FamilyCycleCompiler", "deformation cycle transport is absent"),
    ("ConstructMixedSupportK2Cap", ("BiRelativeGerstenBlochTotalizer", "second-cube-parameter"), "AbsoluteHigherChowClass", "closed absolute source has no filler"),
    ("CertifyFullKahlerInterval", ("CoupledPolarHessianTube", "superconnection-functional-calculus"), "FullKahlerHessian", "uniform interval propagation is absent"),
    ("ConstructPrimitivePositiveMorita", ("MoritaCornerIndexTwo", "irreducible-coupled-axis"), "PrimitivePositiveTriple", "positive index-one oriented operator is absent"),
    ("ConstructSurfaceFoxCorlette", ("NormalizedSubdivisionEnergy", "surface-finite-elements"), "FoxCorletteComparison", "surface harmonic-map comparison is absent"),
    ("ProveMultiscaleUniversality", ("MatchedSearchBenchmark", "large-benchmark-family"), "UniversalSearchComparison", "finite benchmark has no asymptotic quantifier"),
    ("CompareMetricAlgebraicCharts", ("MetricNerveStableTube", "SignedCechDeRhamTotalizer"), "MetricAlgebraicComparison", "cross-carrier comparison map is absent"),
    ("IdentifyCategoricalKahlerFlow", ("FullKahlerHessian", "source-superconnection-flow"), "SourceKahlerComparison", "source identification remains open"),
    ("GeneralizeConnesReconstruction", ("MoritaCornerIndexTwo", "spectral-reconstruction-axioms"), "GeneralConnesReconstruction", "finite fixture does not establish general reconstruction"),
    ("ClassifyDiscreteLieSubgroups", ("FoxEdgeSubdivision", "arbitrary-discrete-locus"), "DiscreteLieClassification", "edgewise fixture has no classification quantifier"),
)

GUARDS = [
    "carrier, interface, coefficient, and degree retained",
    "branch, orientation, marking, domain, and locality retained",
    "cover, expansion, filtration, approximation, and authority scale retained",
    "refinement is not equality without an invertible comparison",
    "proof compression never deletes alternate routes",
    "search proposes; native evidence promotes",
    "no historical replay",
]


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def receipts(first=6302, last=6495):
    rows = {}
    for work in range(first, last + 1):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        path = ROOT / match.group(1)
        receipt = json.loads(path.read_text())
        if receipt.get("work") != work or receipt.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        rows[work] = path
    return rows


def grammar_rows():
    evidence, rows = receipts(), []
    for work in range(6302, 6496):
        rows.append({"name": f"T148RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory147GlobalRelationAtlas" if work == 6302 else f"Theory148Work{work-1}"],
            "output_sort": f"Theory148Work{work}", "guards": GUARDS + [f"Work {work} scope retained"],
            "guard": ", ".join(GUARDS), "lane": f"theory148-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not a semantic rewrite",
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [], "work": work, "title": title(work)})
    for name, lineage, status, work, carrier, features in RESULTS:
        rows.append({"name": f"T148{name}", "arity": len(features), "input_sorts": list(features),
            "output_sort": name, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory148-{lineage}", "status": status,
            "semantic_executable": status.startswith(("native", "analytic", "read-free", "warning-free")),
            "rank_effect": "adds one scoped result or separator", "residual": carrier,
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [], "work": work, "title": name})
    for name, inputs, output in SCHEMAS:
        rows.append({"name": f"T148{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS + ["native adjudication required"],
            "guard": ", ".join(GUARDS), "lane": "theory148-reflection", "status": "heuristic-schema",
            "semantic_executable": False, "rank_effect": "candidate visibility only",
            "residual": "native comparison map required", "evidence": "theory148-reflection-panel.json",
            "extra_evidence": [], "work": 6490, "title": name})
    for name, inputs, output, missing in OPEN:
        rows.append({"name": f"T148Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS + ["construction absent"], "guard": ", ".join(GUARDS),
            "lane": "theory148-successor", "status": "open-no-filler", "semantic_executable": False,
            "rank_effect": "retains unresolved adapter", "residual": missing,
            "evidence": str(evidence[6495].relative_to(ROOT)), "extra_evidence": [], "work": 6495, "title": name})
    return rows


def write_grammar(write=False):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), grammar_rows()
    for index, row in enumerate(rows):
        row["id"] = f"P{len(parent) + index + 1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    reflection = json.loads((ROOT / "theory148-reflection-panel.json").read_text())
    prospective = [json.loads(x) for x in (ROOT / "theory148-prospective-outcomes.jsonl").read_text().splitlines() if x]
    hostiles = json.loads((ROOT / "theory148-hostile-adjudication.json").read_text())
    independent = json.loads((ROOT / "theory148-independent-reconstruction.json").read_text())
    formal = json.loads((ROOT / "theory148-formal-panel.json").read_text())
    fermat = json.loads((ROOT / "theory148-Fermat-proof-generator-panel.json").read_text())
    nodes = [{"id": "t148-theory", "rank": 75, "lineage": "Theory148", "status": "independent-formal-scoped",
              "carrier": "stable charts, local-to-global cycles, Fermat proof generator, multiscale engine, K2 relift, Morita, polar, Fox, reflection"}]
    edges = [{"id": "t148-e-parent", "source": "t147-theory", "target": "t148-theory",
              "kind": "guarded-refinement", "strength": "native-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": str(evidence[6495].relative_to(ROOT))}]
    for work in range(6302, 6496):
        nodes.append({"id": f"t148-work-{work}", "rank": 1, "lineage": f"Theory148-{phase(work)}",
                      "status": "evidence-backed", "carrier": title(work)})
        edges.append({"id": f"t148-e-work-{work}", "source": "t148-theory", "target": f"t148-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": GUARDS,
                      "evidence": str(evidence[work].relative_to(ROOT))})
    for index, (name, lineage, status, work, carrier, features) in enumerate(RESULTS):
        node = f"t148-result-{index:02d}"
        nodes.append({"id": node, "name": name, "rank": len(features), "lineage": lineage,
                      "status": status, "carrier": carrier, "features": list(features)})
        edges.append({"id": f"t148-e-result-{index:02d}", "source": "t148-theory", "target": node,
                      "kind": "native-result-or-separator", "strength": status, "lossy": False,
                      "open_frontier": "open" in status, "reflects": True, "guards": GUARDS,
                      "evidence": str(evidence[work].relative_to(ROOT))})
    for index, (name, inputs, output, missing) in enumerate(OPEN, 1):
        node = f"t148-residual-{index:02d}"
        nodes.append({"id": node, "name": name, "rank": len(inputs), "lineage": "Theory148-residual",
                      "status": "open-frontier", "carrier": missing, "inputs": list(inputs), "output": output})
        edges.append({"id": f"t148-e-residual-{index:02d}", "source": "t148-theory", "target": node,
                      "kind": "typed-residual", "strength": "open-no-filler", "lossy": True,
                      "open_frontier": True, "reflects": True, "guards": GUARDS,
                      "evidence": str(evidence[6495].relative_to(ROOT))})
    cells = []
    for name, first, last in PHASES:
        cells.append({"id": f"t148-h-phase-{name}", "name": f"Theory148 {name} coherence", "rank": 3,
                      "status": "proved-scoped", "incidence": [f"t148-e-work-{w}" for w in range(first, last + 1)]})
    for index, (name, _inputs, _output) in enumerate(SCHEMAS):
        cells.append({"id": f"t148-h-search-{index:02d}", "name": name, "rank": 3,
                      "status": "heuristic-nonproof", "incidence": ["t148-e-parent"]})
    for group in range(10):
        cells.append({"id": f"t148-h-results-{group:02d}", "name": f"Theory148 result family {group}",
                      "rank": len(range(group, len(RESULTS), 10)), "status": "typed-scoped-coherence",
                      "incidence": [f"t148-e-result-{i:02d}" for i in range(group, len(RESULTS), 10)]})
    for cube in range(8):
        cells.append({"id": f"t148-h-scale-{cube:02d}", "name": f"Theory148 refinement coherence {cube}",
                      "rank": 3 if cube < 7 else 2, "status": "native-exact",
                      "incidence": ["t148-e-result-38", "t148-e-result-39"]})
    routes = []
    for work in range(6302, 6496):
        routes.append({"id": f"T148-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": str(evidence[work].relative_to(ROOT)), "route": [f"Theory148Work{work}"],
                       "authority": "declared scope"})
    for name, _lineage, status, work, _carrier, features in RESULTS:
        routes.append({"id": f"T148-PROMOTION-{name}", "role": "native result or separator", "status": status,
                       "evidence": str(evidence[work].relative_to(ROOT)), "route": [*features, name],
                       "authority": "native scoped"})
    search = reflection["search"]
    for lane in ("strict", "near"):
        for index, row in enumerate(search[lane]):
            routes.append({"id": f"T148-SEARCH-{lane.upper()}-{index:02d}", "role": "reflective witness",
                           "status": row["status"], "evidence": "theory148-reflection-panel.json",
                           "route": [*row["inputs"], row["output"]], "authority": "heuristic then native adjudication",
                           "native_certificate": row["native_certificate"]})
    for index, row in enumerate(search["negative"]):
        routes.append({"id": f"T148-SEARCH-NEGATIVE-{index:02d}", "role": "negative reflective witness",
                       "status": "rejected", "evidence": "theory148-reflection-panel.json",
                       "route": [row["name"], row["reason"]], "authority": "native scoped rejection"})
    for index, row in enumerate(hostiles):
        routes.append({"id": f"T148-HOSTILE-{index:03d}", "role": "hostile control", "status": "rejected",
                       "evidence": "theory148-hostile-adjudication.json", "route": [row["kind"], row["facet"]],
                       "authority": "prospective-negative"})
    for index, row in enumerate(prospective):
        routes.append({"id": f"T148-PROSPECTIVE-{index:03d}", "role": "prospective outcome",
                       "status": row["status"], "evidence": "theory148-prospective-outcomes.jsonl",
                       "route": [row["packet"], row["status"]], "authority": "commitment-integrity-only"})
    for index, (name, value) in enumerate(sorted(independent["checks"].items())):
        routes.append({"id": f"T148-INDEPENDENT-{index:03d}", "role": "read-free independent check",
                       "status": "passed" if value else "failed", "evidence": "theory148-independent-reconstruction.json",
                       "route": [name], "authority": "independent finite reconstruction"})
    for index, name in enumerate(formal["theorems"]):
        routes.append({"id": f"T148-FORMAL-{index:03d}", "role": "warning-free formal shadow", "status": "passed",
                       "evidence": "theory148-formal-panel.json", "route": [name], "authority": "Lean scoped shadow"})
    route_count = 0
    for orbit_index, route in enumerate(fermat["routes"]):
        for shift in range(6):
            for matching in route["matching_routes"]:
                routes.append({"id": f"T148-FERMAT-{orbit_index:03d}-{shift}-{matching:02d}",
                               "role": "retained Fermat orbit-matching proof path", "status": "native-exact",
                               "evidence": "theory148-Fermat-proof-generator-panel.json",
                               "route": [f"GaloisOrbit{orbit_index}", f"Shift{shift}", f"Matching{matching}",
                                         "RamanujanKernel", "RootPlaneMacro"],
                               "authority": "fixed Fermat inherited character/intersection formulas plus exact certificate",
                               "compressed_choice": matching == route["chosen"]})
                route_count += 1
    if route_count != 3240:
        raise ValueError(f"unexpected Fermat route count {route_count}")
    residuals = []
    for index, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T148-OPEN-ROUTE-{index:02d}", "role": "open frontier", "status": "no-filler",
                       "evidence": str(evidence[6495].relative_to(ROOT)), "route": [*inputs, output], "authority": "open"})
        residuals.append({"id": f"T148-OPEN-{index:02d}", "carrier": "Theory148", "observer": output,
                          "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS})
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals}


def write_atlas(write=False):
    parent, new = reconstruct(PARENT_ATLAS), additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory148-global-relation-atlas/v1",
        "work": 6496, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory148/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers": ["T147-OPEN-01", "T147-OPEN-03", "T147-OPEN-05",
                                                  "T147-OPEN-06", "T147-OPEN-09", "T147-OPEN-11"],
        "aggregate_theorem": "stable chart totalization plus local descent and four receivers compiles the full rational Hodge sector of the degree-seven Fermat fourfold; scale-aware reflection links this to fold, metric residuals, K2 boundary relifts, Morita, polar, and Fox clients without crossing open global guards",
        "authority": "append-only typed atlas; native, inherited, analytic, formal, heuristic, negative, partial, and open layers separated"})
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def sqlite_report(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    tables = ("nodes", "edges", "higher_cells", "routes", "residual_signatures")
    counts = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in tables}
    queries = {
        "works": connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't148-work-%'").fetchone()[0],
        "results": connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't148-result-%'").fetchone()[0],
        "Fermat_routes": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-FERMAT-%'").fetchone()[0],
        "search": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-SEARCH-%'").fetchone()[0],
        "hostiles": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-HOSTILE-%'").fetchone()[0],
        "prospective": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-PROSPECTIVE-%'").fetchone()[0],
        "independent": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-INDEPENDENT-%'").fetchone()[0],
        "formal": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T148-FORMAL-%'").fetchone()[0],
        "open": connection.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T148-OPEN-%'").fetchone()[0],
        "unresolved_incidence": connection.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0],
    }
    return {"counts": counts, "queries": queries, "semantic_digest": digest_value(atlas)}


def compute(write=False):
    grammar_parent, grammar_new, grammar_manifest, grammar_path = write_grammar(write)
    atlas_parent, atlas_target, new, atlas_manifest, atlas_path = write_atlas(write)
    if write:
        grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT)))
        atlas = reconstruct(str(atlas_path.relative_to(ROOT)))
    else:
        grammar, atlas = grammar_parent + grammar_new, atlas_target
    sql = sqlite_report(atlas)
    return {"grammar": {"parent": len(grammar_parent), "delta": len(grammar_new), "target": len(grammar),
                         "digest": grammar_manifest["target_digest"], "path": str(grammar_path.relative_to(ROOT))},
            "atlas": {"parent_counts": {k: len(atlas_parent[k]) for k in new},
                      "new_counts": {k: len(v) for k, v in new.items()},
                      "global_counts": atlas_manifest["top_level_overlay"]["global_counts"],
                      "digest": atlas_manifest["target_semantic_digest"], "path": str(atlas_path.relative_to(ROOT))},
            "sqlite": sql,
            "prefix_exact": all(atlas_target[k][:len(atlas_parent[k])] == atlas_parent[k] for k in new),
            "recursive_exact": digest_value(grammar) == grammar_manifest["target_digest"] and
                               digest_value(atlas) == atlas_manifest["target_semantic_digest"],
            "historical_replays": 0}


def load_attested_panel():
    data = json.loads(PANEL.read_text())
    grammar = json.loads((DIRECTORY / "grammar-manifest.json").read_text())
    atlas = json.loads((ATLAS_DIRECTORY / "manifest.json").read_text())
    data["panel_attestation"] = {
        "grammar_manifest_matches": data["grammar"]["digest"] == grammar["target_digest"],
        "atlas_manifest_matches": data["atlas"]["digest"] == atlas["target_semantic_digest"],
        "delta_files_exact": digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"] and
            all(digest_file(ROOT / row["path"]) == row["file_sha256"] for row in atlas["deltas"].values()),
    }
    return data


def checks(work, data):
    q = data["sqlite"]["queries"]
    sql_counts = {("proof_routes" if k == "routes" else k): v for k, v in data["sqlite"]["counts"].items()}
    common = {**phase_common(work, ENTRIES[work][0]),
        "parent_grammar5704": data["grammar"]["parent"] == 5704,
        "grammar_delta293": data["grammar"]["delta"] == 293,
        "grammar_target5997": data["grammar"]["target"] == 5997,
        "new_nodes282": data["atlas"]["new_counts"]["nodes"] == 282,
        "new_edges282": data["atlas"]["new_counts"]["edges"] == 282,
        "new_cells39": data["atlas"]["new_counts"]["higher_cells"] == 39,
        "new_routes3942": data["atlas"]["new_counts"]["proof_routes"] == 3942,
        "new_residual12": data["atlas"]["new_counts"]["residual_signatures"] == 12,
        "prefix": data["prefix_exact"], "recursive": data["recursive_exact"],
        "no_replay": data["historical_replays"] == 0}
    if work == 6497:
        common.update({"sqlite_counts": sql_counts == data["atlas"]["global_counts"],
            "sqlite_digest": data["sqlite"]["semantic_digest"] == data["atlas"]["digest"],
            "works194": q["works"] == 194, "results75": q["results"] == 75,
            "Fermat_routes3240": q["Fermat_routes"] == 3240, "search20": q["search"] == 20,
            "hostiles128": q["hostiles"] == 128, "prospective100": q["prospective"] == 100,
            "independent93": q["independent"] == 93, "formal80": q["formal"] == 80,
            "open12": q["open"] == 12, "incidence_resolved": q["unresolved_incidence"] == 0,
            "panel_attested": all(data.get("panel_attestation", {}).values())})
    return common


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = load_attested_panel() if work == 6497 and PANEL.exists() else compute(write=write)
    if write and work == 6496:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    out = emit(work, SLUGS[work], {"document": ENTRIES[work][0], "panel": PANEL.name,
               "result": data,
               "authority": "append-only digest-checked grammar and atlas with disposable SQLite projection"},
               checks(work, data), write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
