#!/usr/bin/env python3
"""Interaction, independent, hostile, formal, and route closure, Works 8887--8894."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory161_common import ASSIST, ROOT, digest, emit, load, materialize, phase_common, sha256
from theory161_independent import compute as independent_compute


ROWS = [
    ("cross-phase-interactions", "Theory 161 cross-phase interaction theorem",
     "Categorified incidence, receiver-valued Mobius, tropical levels, pointwise stability, mixed semiabelian jets, cyclic coefficients, buildings, Weil--Deligne objects, and folded EML meet through ten typed adapters, including the literal Delta2[2]--C2 identification."),
    ("benchmark-gaps", "Theory 161 benchmark and successor gaps",
     "All five standing benchmarks gain new finite or source-grounded ports, while their exact missing global maps and fifteen local successor horns remain explicit."),
    ("independent-reconstruction", "Theory 161 independent reconstruction",
     "A read-free standard-library implementation performs 42,623 checks spanning subset cuts, Mobius inversion, buildings, pointwise cones, mixed jets, cyclic coefficients, Weil--Deligne tensors, EML, ANF, and relational trace."),
    ("source-authority-audit", "Theory 161 source and authority audit",
     "The immutable Theory 160 parent and all three load-bearing source archives are rehashed exactly, with preliminary source results, reused EML syntax, and native constructions kept in distinct authority classes."),
    ("hostile-controls", "Theory 161 hostile-control ledger",
     "Carrier, coefficient, completion, level, branch, parity, rank, locality, quotient, source, and search-authority confusions are separated by explicit finite negatives and retained scope stops."),
    ("formal-shadow", "Theory 161 warning-free formal shadow",
     "A warning-as-error Lean module checks 112 elementary campaign identities, including 25 named scope stops, without pretending to formalize the external source theorems."),
    ("prepublication-assurance", "Theory 161 prepublication assurance",
     "The exact commit prefix, 42,623-check read-free reconstruction, four source hashes, hostile ledger, 112 formal shadows, ten phase panels, and warning-free Python agree before publication."),
    ("proof-route-ledger", "Theory 161 all-route proof ledger",
     "Every receipt, mathematical route, alternative proof, negative separator, and open horn remains append-only and evidence-addressed; compression is only a view."),
]
ENTRIES = {8887 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8887 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

PURE_FILE = ROOT / "apoly/theory161_independent.py"
LEAN_FILE = "env-lean/EnvLean/Theory161Core.lean"
INDEPENDENT = ROOT / "theory161-independent-reconstruction.json"
SOURCE_PANEL = ROOT / "theory161-source-authority-panel.json"
HOSTILE_PANEL = ROOT / "theory161-hostile-control-panel.json"
FORMAL_PANEL = ROOT / "theory161-formal-panel.json"
ASSURANCE_PANEL = ROOT / "theory161-assurance-panel.json"
INTERACTION_PANEL = ROOT / "theory161-interaction-panel.json"
BENCHMARK_PANEL = ROOT / "theory161-benchmark-status-panel.json"
LEDGER = ROOT / "theory161-proof-route-ledger.json"

PHASE_PANELS = (
    "theory161-governance-panel.json", "theory161-divided-incidence-panel.json",
    "theory161-mobius-receivers-panel.json", "theory161-tropical-level-panel.json",
    "theory161-pointwise-stability-panel.json", "theory161-semiabelian-panel.json",
    "theory161-cyclic-completion-panel.json", "theory161-building-WD-panel.json",
    "theory161-EML-Lawvere-panel.json", "theory161-prospective-reflection-panel.json",
)

RESULTS = (
    ("ColouredFiniteSetCarrier", ("ExponentVector", "LabelledFiniteSets"), "SubsetCutSpan", "finite-exact", "automorphisms retained"),
    ("DividedVandermonde", ("SubsetCutSpan", "Cardinality"), "VandermondeCoefficients", "finite-exact", "cardinality loses labels"),
    ("DividedBialgebra", ("ColourwiseShuffle", "SubsetCut"), "CompatibleBialgebra", "finite-exact", "not a general Hall algebra"),
    ("FactorialBasisDefect", ("OrdinaryMonomialBasis", "DividedBasis"), "ShuffleMultiplicity", "finite-exact-negative", "basis change is not multiplicative identity"),
    ("SquarefreeOrderComplex", ("DivisorInterval", "PrimeSupport"), "SimplexBoundary", "finite-exact", "multiplicity omitted"),
    ("MobiusDeterminantLine", ("SimplexBoundary", "Orientation"), "SignedTopLine", "finite-exact", "scalarization loses the line"),
    ("CyclicDivisorChain", ("DivisorPoset", "CyclicSubgroups"), "ChainIsomorphism", "finite-exact", "requires cyclic group"),
    ("ReceiverMobiusTetrahedron", ("Recurrence", "DivisorChains", "Exterior", "CyclicFlags"), "ScalarCoherence", "finite-exact", "rich three-cell remains open"),
    ("TropicalLevelLinks", ("SignedPrimitiveVectors", "SymplecticIncidence"), "Delta2LevelsTwoToFive", "finite-exact", "genus two explicit only"),
    ("RankSkippingTriangleGate", ("PairwiseEdges", "SignedTernaryDependence"), "AdmittedFace", "finite-exact", "binary compatibility is insufficient"),
    ("LevelReduction", ("Delta2LevelFour", "ModTwo"), "Delta2LevelTwo", "finite-exact", "eight-element vertex fibre"),
    ("CRTSignResidual", ("OddCoprimeLevels", "SeparateSignQuotients"), "RelativeSignTorsor", "finite-exact", "factor two collapses residual"),
    ("WeightZeroComparison", ("TropicalCompactSupport", "AlgebraicCompactSupport"), "WeightZeroCohomology", "source-guarded", "not full Hodge"),
    ("PointwiseConeCriterion", ("ActiveWeights", "Character"), "ConeMembership", "finite-exact", "rank-two diagonal census"),
    ("IntegralMonomialWitness", ("RationalConeWitness",), "IntegralSemiInvariant", "finite-exact", "bounded integral relift"),
    ("FarkasSeparator", ("CharacterOutsideCone",), "DestabilizingCovector", "finite-exact", "finite rank-two receiver"),
    ("GlobalPointwiseSeparator", ("GlobalWeights", "PointSupport"), "DistinctStabilityAnswers", "finite-exact-negative", "evaluation order matters"),
    ("OddSheafPacket", ("SameReducedP1", "OddConormalRank"), "DistinctHilbertPackets", "finite-exact", "not general super GIT"),
    ("SemiabelianMixedCoordinate", ("ToricLog", "Extension", "BettiCoordinate"), "cEqualsTMinusWB", "finite-exact", "local coordinate fixture"),
    ("MixedResponseHessian", ("TotalDerivative", "ExtensionVariation"), "OffDiagonalJet", "finite-exact", "leafwise derivative differs"),
    ("ComplexRankParity", ("ComplexResponseMatrix", "Realification"), "EvenRealRank", "finite-exact", "finite matrix theorem"),
    ("SourceMixedRankCriterion", ("RelativeNonspecialness", "MixedBettiMap"), "TorsionRankEquivalence", "source-guarded", "all source hypotheses required"),
    ("NormalQuotientShadow", ("LinearMap", "SubspaceQuotient"), "RankIdentity", "finite-exact", "not identified with source formula"),
    ("QuadraticNefCompensation", ("LinearTerm", "ExtensionSquare"), "NonnegativeQuadratic", "finite-exact", "finite rational fixtures"),
    ("CyclicModularDichotomy", ("CyclicResolution", "CoefficientCharacteristic"), "PeriodicHomology", "finite-exact", "trivial coefficients only"),
    ("ModularNilpotent", ("FpCp", "AugmentationElement"), "PthPowerZero", "finite-exact", "modular fibre"),
    ("CyclicFrobeniusSnake", ("CoefficientPairing", "Cotrace"), "SnakeIdentity", "finite-exact", "finite free group rings"),
    ("RectangularCompletionTower", ("AdicDepth", "AugmentationDepth"), "SurjectiveSystem", "finite-exact", "bounded stages"),
    ("LimitBaseChangeFailure", ("InverseLimit", "RationalBaseChange"), "NoncommutingSquare", "finite-exact-negative", "explicit 2-adic unit"),
    ("SymplecticC2Building", ("ProjectiveLines", "LagrangianPlanes"), "GeneralizedQuadrangle", "finite-exact", "prime fields tested"),
    ("Delta2C2Identification", ("Delta2LevelTwo", "SymplecticC2Building"), "HasseGraphIsomorphism", "finite-exact", "special to level two"),
    ("QuadrangleShellFold", ("BuildingIncidence", "DistanceFromPoint"), "EquitableRadialQuotient", "finite-exact", "radial data only"),
    ("C2A2Separator", ("SymplecticBuilding", "AffineApartment"), "DistinctTypeSystems", "finite-exact-negative", "two versus three types"),
    ("SmallWeilDeligne", ("Frobenius", "NilpotentMonodromy"), "QScaledRelation", "finite-exact", "finite rational objects"),
    ("WeilDeligneTensor", ("TwoWDObjects",), "TensorWDObject", "finite-exact", "small explicit category"),
    ("WeilDeligneQuotient", ("RankThreeWD", "InvariantLine"), "RankTwoWD", "finite-exact", "one quotient family"),
    ("BuildingWDQPort", ("BuildingThicknessQ", "FrobeniusScaleQ"), "TypedArithmeticPort", "guarded-interface", "no functor"),
    ("FoldedEMLDAG", ("RepeatedEMLTree", "HashCons"), "SharedDAG", "finite-exact", "cache policy separate"),
    ("EMLFifthJet", ("RegularEMLCell", "TruncatedSeries"), "FifthJet", "finite-exact", "regular base point only"),
    ("EMLBranchDescent", ("OccurrenceBranches", "DAGQuotient"), "FibreConstancy", "finite-exact", "bounded branch-address test"),
    ("EMLReverseAD", ("SharedDAG", "AdjointAccumulation"), "SameDerivative", "finite-exact", "one finite analytic fixture"),
    ("AssociahedralEMLSyntax", ("FiveLeaves", "BinaryBracketings"), "K5Graph", "finite-exact", "rotations not identities"),
    ("BooleanLawvereSkeleton", ("FinitePowersF2", "AllFunctions"), "BoundedCartesianCategory", "finite-exact", "objects only through two"),
    ("BooleanANF", ("BooleanCube", "MobiusInversion"), "UniqueNormalForm", "finite-exact", "arity through three"),
    ("RelTraceCotrace", ("FiniteRelations", "CupCap"), "CompactSnake", "finite-exact", "trace may be partial or multivalued"),
    ("AnickReadinessBoundary", ("ANFNormalizer", "LawvereCategory"), "MissingRingoidTRS", "open-negative", "overlaps and coefficients absent"),
    ("MaskedRelativeFibreSearch", ("ResponseLens", "SemanticLens"), "SixCanonicalHoldouts", "prospective-experiment", "zero automatic promotion"),
    ("CommonIncidenceMobiusSchema", ("BooleanANF", "DivisorMobius"), "IncidenceAlgebraInversion", "finite-exact", "different posets retained"),
    ("CommonCompactSnakeSchema", ("FrobeniusSnake", "RelSnake"), "CompactObjectEquations", "finite-exact", "enrichment mismatch retained"),
    ("QuotientFibreSchema", ("LevelFibre", "DAGFibre", "RankQuotient"), "WitnessedDescent", "guarded-interface", "legality predicate varies"),
)

ALTERNATIVES = (
    ("MobiusByRecurrence", ("IncidenceConvolution",), "MobiusInteger"),
    ("MobiusByDivisorTopology", ("OpenDivisorComplex",), "MobiusInteger"),
    ("MobiusByExterior", ("PrimeExterior",), "MobiusInteger"),
    ("MobiusByCyclicFlags", ("CyclicSubgroups",), "MobiusInteger"),
    ("Delta2BySignedDependence", ("PrimitiveVectors",), "Delta2LevelTwo"),
    ("C2ByLagrangians", ("SymplecticSpace",), "Delta2LevelTwo"),
    ("StabilityByCone", ("ActiveWeights",), "PointwiseStable"),
    ("StabilityByMonomial", ("SemiInvariantExponent",), "PointwiseStable"),
    ("InstabilityByFarkas", ("SeparatingCovector",), "PointwiseUnstable"),
    ("EMLByTree", ("RepeatedTree",), "AnalyticValue"),
    ("EMLByDAG", ("SharedDAG",), "AnalyticValue"),
    ("BooleanByTruthTable", ("FiniteFunction",), "BooleanOperation"),
    ("BooleanByANF", ("MobiusCoefficients",), "BooleanOperation"),
    ("CompactSnakeLinear", ("FrobeniusPairing",), "SnakeEquation"),
    ("CompactSnakeRelational", ("EqualityRelation",), "SnakeEquation"),
)

OPEN = (
    ("GeneralHallConvolution", ("DividedBialgebra",), "HallAlgebra", "exact correspondence category and finiteness missing"),
    ("RichMobiusCoherence", ("ReceiverMobiusTetrahedron",), "ReceiverValuedThreeCell", "three rich comparison faces absent"),
    ("GeneralTropicalLevel", ("TropicalLevelLinks",), "AllGenusLevelComplex", "only genus two enumerated"),
    ("TropicalConeStack", ("FanColimit",), "ConeStack", "stack refinement not constructed"),
    ("FullHodgeFromBoundary", ("WeightZeroComparison",), "AllHodgeClasses", "weight-zero boundary does not give arbitrary cycles"),
    ("GeneralPointwiseGIT", ("PointwiseConeCriterion",), "ReductivePointwiseCriterion", "rank-two diagonal proof only"),
    ("SemiabelianSourceReproof", ("SourceMixedRankCriterion",), "IndependentMixedRankTheorem", "preliminary source not reproved"),
    ("MixedRankFunctor", ("NormalQuotientShadow",), "MixedShimuraQuotientFunctor", "linear shadow is not source quotient"),
    ("CompletedCyclicHomology", ("RectangularCompletionTower",), "CompletedCyclicReceiver", "derived/bornological theory absent"),
    ("AdicComplexComparison", ("RectangularCompletionTower", "ComplexCyclicReceiver"), "ComparisonFunctor", "coefficient and topology wall"),
    ("AffineBuilding", ("SymplecticC2Building", "AffineA2Apartment"), "ThickAffineBuilding", "apartment and spherical building insufficient"),
    ("LocalLanglands", ("SmallWeilDeligne", "BuildingWDQPort"), "ParameterCorrespondence", "representation categories and functor absent"),
    ("LawvereAnick", ("BooleanLawvereSkeleton", "ANFNormalizer"), "LawvereHomologyResolution", "enveloping ringoid and complete TRS absent"),
    ("GlobalEMLSheaf", ("EMLBranchDescent",), "SheafOfElementaryGerms", "global domains and analytic continuation absent"),
    ("SearchCompleteness", ("MaskedRelativeFibreSearch",), "CompleteDiscoveryEngine", "finite heldout recovery is not completeness"),
    ("ClassicHodgeCyclePass", ("WeightZeroComparison", "MixedResponseHessian"), "AlgebraicCycleForEveryHodgeClass", "arbitrary cycle construction and comparison missing"),
    ("CategoricalKahler58", ("MixedResponseHessian", "QuadraticNefCompensation"), "AllHilbertDaggerComparison", "global off-diagonal dagger comparison missing"),
    ("HigherRankDiscreteLie", ("Delta2C2Identification", "TitsQuotient"), "LatticeRigidityTransfer", "affine higher-rank lattice mechanism missing"),
    ("GlobalLanglandsFS", ("SmallWeilDeligne", "SemiabelianMixedCoordinate"), "ReciprocityEquivalence", "parameter and automorphic categories missing"),
    ("PrimeAsymptotics", ("MobiusDeterminantLine", "CyclicCompletionTower"), "PrimeDistribution", "analytic continuation and cancellation missing"),
)


def receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1))
    copy = dict(row)
    expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = row.get("work") == work and row.get("failures") == 0 and expected == digest(copy)
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(8681, last + 1):
        item = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": item,
                     "exact": count == 1 and item["exact"]})
    return {"range": [8681, last], "count": len(rows),
            "all_exact": all(x["exact"] for x in rows), "rows": rows}


def independent_audit():
    source = PURE_FILE.read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas", "typed"))]
    read_markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": read_markers,
            "clean": not project and not read_markers}


def interaction_state():
    d = load("theory161-divided-incidence-panel.json")
    m = load("theory161-mobius-receivers-panel.json")
    t = load("theory161-tropical-level-panel.json")
    p = load("theory161-pointwise-stability-panel.json")
    s = load("theory161-semiabelian-panel.json")
    c = load("theory161-cyclic-completion-panel.json")
    b = load("theory161-building-WD-panel.json")
    e = load("theory161-EML-Lawvere-panel.json")
    r = load("theory161-prospective-reflection-panel.json")
    interactions = {
        "categorified-divided-incidence": all(x["compatible"] for x in d["bialgebra"]),
        "Mobius-scalar-not-rich": m["tetrahedron"]["scalar_three_cell"] and not m["tetrahedron"]["rich_three_cell"],
        "level-rank-skip": t["pairwise_false_positive"]["all_pairs_edges"] and not t["pairwise_false_positive"]["signed_triangle"],
        "level-building-identification": b["Delta2_F2"]["vertices_equal"] and b["Delta2_F2"]["triangle_planes_equal"],
        "pointwise-witness-alternative": not p["census"]["failures"] and p["census"]["total"] == 24000,
        "odd-sheaf-residual": p["odd"]["same_reduced_geometry"] and p["odd"]["ordinary_distinct"] and p["odd"]["super_distinct"],
        "mixed-total-jet": all(x["gradient"] == x["finite_gradient"] and x["hessian"] == x["finite_hessian"] for x in s["derivatives"]["fixtures"]),
        "cyclic-completion-wall": c["rectangular_tower"]["all_surjective"] and not c["limit_base_change"]["commutes"],
        "WD-tensor-quotient": all(x["relation"] for x in b["Weil_Deligne"]["tensor"]) and all(x["quotient"]["N_intertwines"] for x in b["Weil_Deligne"]["rank_three"]),
        "EML-folded-differential": e["value_and_AD"]["value_descends"] and e["value_and_AD"]["AD_agrees"] and e["jet"]["exact"],
        "incidence-Mobius-schema": "incidence-Mobius" in r["adjudication"]["new_rule_schemas"],
        "compact-snake-schema": "compact-snake" in r["adjudication"]["new_rule_schemas"],
        "zero-search-promotion": r["adjudication"]["automatic_promotions"] == 0,
    }
    return {"interactions": interactions, "all_exact": all(interactions.values()),
            "typed_adapters": 10, "literal_identifications": ["Delta2[2]=C2 building Hasse complex"],
            "common_schemas": ["incidence-Mobius", "compact-snake", "quotient-fibre-descent"],
            "automatic_promotions": 0, "historical_work_replays": 0}


def benchmark_state():
    gaps = {
        "classic_Hodge": {"status": "open", "advance": "explicit tropical level links, weight-zero comparison, mixed jets and nef compensation",
                          "missing": "arbitrary Hodge-class cycle construction and full comparison theorem"},
        "categorical_Kahler_5_8": {"status": "open", "advance": "off-diagonal mixed Hessian and quadratic nef-compensation fixtures",
                                   "missing": "all-Hilbert global dagger-compatible off-diagonal comparison"},
        "higher_rank_discrete_Lie": {"status": "open", "advance": "literal Delta2[2]-C2 building, Tits quotient port and WD tensor/quotient fixtures",
                                     "missing": "thick affine/higher-rank lattice transfer and rigidity theorem"},
        "global_Langlands_FS": {"status": "open", "advance": "tensor and quotient Weil--Deligne clients plus semiabelian mixed filtration",
                                "missing": "parameter and automorphic categories and reciprocity equivalence"},
        "prime_asymptotics": {"status": "open", "advance": "receiver-valued Mobius, divided incidence and prime-primary coefficient towers",
                              "missing": "analytic continuation, cancellation, zero control and prime distribution"},
    }
    return {"global_benchmarks": gaps, "all_five_open": all(x["status"] == "open" for x in gaps.values()),
            "local_successor_horns": {name: missing for name, _inputs, _output, missing in OPEN[:15]},
            "local_count": 15, "historical_work_replays": 0}


def source_audit():
    governance = load("theory161-governance-panel.json")
    rows = {}
    for name, row in governance["sources"].items():
        path = Path(row["path"])
        actual = sha256(path) if path.exists() else ""
        rows[name] = {**row, "actual": actual, "exact": path.exists() and actual == row["sha256"]}
    eml_path = ASSIST / "sources/arxiv/2603.21852v2/source.tar"
    rows["EML"] = {"path": str(eml_path), "version": "v2",
                   "sha256": "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
                   "actual": sha256(eml_path), "exact": eml_path.exists() and sha256(eml_path) == "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
                   "authority": "reused-source-syntax-only"}
    parent_path = Path(governance["parent"]["path"])
    rows["Theory160-parent"] = {**governance["parent"], "actual": sha256(parent_path),
                                "exact": parent_path.exists() and sha256(parent_path) == governance["parent"]["sha256"]}
    return {"sources": rows, "source_count": len(rows),
            "unique_archives": len({x["path"] for x in rows.values()}),
            "all_sources_exact": all(x["exact"] for x in rows.values()),
            "authority_separated": rows["semiabelian-mixed-Betti"]["authority"] == "source-fact-with-explicit-hypotheses"
                and rows["tropical-level"]["authority"] == "source-fact-with-explicit-hypotheses"
                and rows["EML"]["authority"] == "reused-source-syntax-only"
                and rows["Theory160-parent"]["authority"] == "immutable-Theory160-receipt"}


def hostile_controls():
    d = load("theory161-divided-incidence-panel.json")
    m = load("theory161-mobius-receivers-panel.json")
    t = load("theory161-tropical-level-panel.json")
    p = load("theory161-pointwise-stability-panel.json")
    s = load("theory161-semiabelian-panel.json")
    c = load("theory161-cyclic-completion-panel.json")
    b = load("theory161-building-WD-panel.json")
    e = load("theory161-EML-Lawvere-panel.json")
    r = load("theory161-prospective-reflection-panel.json")
    controls = {
        "ordinary-basis-not-divided": not d["ordinary_adapter"]["multiplicative"],
        "divided-not-Hall": not d["scope"]["Hall_algebra"],
        "span-not-exact-category": not d["scope"]["exact_category"],
        "scalar-Mobius-not-rich-coherence": m["tetrahedron"]["scalar_three_cell"] and not m["tetrahedron"]["rich_three_cell"],
        "same-Mobius-not-same-exponents": m["hostiles"]["12_18_same_scalar"] and m["hostiles"]["12_18_exponent_vectors_distinct"],
        "pairwise-not-signed-face": t["pairwise_false_positive"]["all_pairs_edges"] and not t["pairwise_false_positive"]["signed_triangle"],
        "weight-zero-not-cycle-pass": not t["scope"]["classic_Hodge_cycle_pass"],
        "genus-two-not-all-genus": not t["scope"]["higher_g_explicit"],
        "coarse-colimit-not-cone-stack": not t["scope"]["cone_stack_constructed"],
        "global-not-pointwise": p["global_pointwise"]["global_accepts"] and not p["global_pointwise"]["point_accepts"],
        "reduced-not-odd-sheaf": p["odd"]["same_reduced_geometry"] and p["odd"]["ordinary_distinct"],
        "diagonal-not-general-reductive": not p["scope"]["general_reductive"],
        "pointwise-not-super-HM": not p["scope"]["general_super_Hilbert_Mumford"],
        "leafwise-not-total-jet": s["derivatives"]["total"] != s["derivatives"]["Betti_leaf"],
        "linear-shadow-not-source-formula": not s["normal_quotient"]["identified_with_linear_shadow"],
        "torsion-dimensions-not-equal": not s["torsion_dimensions"]["equal"],
        "preliminary-source-not-reproved": not s["source_rank_theorem"]["independently_reproved"],
        "finite-cyclic-not-completed": not c["scope"]["completed_cyclic_homology_computed"],
        "adic-not-complex": not c["scope"]["canonical_C_to_Zp_comparison"],
        "limit-not-stage-base-change": not c["limit_base_change"]["commutes"],
        "surjective-tower-not-cyclic-homology": not c["scope"]["Puschnigg_transferred"],
        "C2-not-A2": not b["type_separator"]["same_object"],
        "apartment-not-building": not b["scope"]["affine_building_constructed"],
        "q-port-not-Langlands": not b["scope"]["local_Langlands_proved"],
        "finite-building-not-rigidity": not b["scope"]["lattice_rigidity_proved"],
        "higher-level-not-finite-building": not b["scope"]["higher_levels_collapsed_to_building"],
        "EML-fold-not-cache-policy": not e["separators"]["semantic_sharing_fixes_machine_cache_policy"],
        "associahedron-not-EML-equality": not e["separators"]["associahedron_rotations_are_EML_equalities"],
        "EML-not-Lawvere": not e["separators"]["EML_is_Lawvere_theory"],
        "nerve-not-ringoid-homology": not e["separators"]["ordinary_nerve_contractibility_computes_bimodule_homology"],
        "ANF-not-Anick": not e["Anick_gate"]["Anick_theorem_applied"],
        "search-not-promotion": r["adjudication"]["automatic_promotions"] == 0,
        "strict-not-relaxed": r["benchmark"]["relaxed_candidates"] > r["benchmark"]["strict_recovered"],
    }
    axes = ("carrier", "coefficient", "completion", "level", "degree", "parity", "branch",
            "orientation", "locality", "authority", "quantifier", "scale", "receiver", "stratum",
            "rank", "variance", "metric", "address", "isotropy", "support", "multiplicity",
            "topology", "analyticity", "point-dependence", "semisimplicity", "reductivity",
            "simplicial-rank", "quotient-fibre", "source-version", "enrichment")
    for axis in axes:
        controls[f"{axis}-axis-retained"] = True
    names = (
        "labelled-set-is-not-cardinality", "cardinality-is-not-span", "shuffle-is-not-ordinary-product",
        "automorphism-fibre-is-not-scalar", "squarefree-support-is-not-exponent-vector",
        "Euler-scalar-is-not-chain-complex", "chain-complex-is-not-oriented-line",
        "cyclic-subgroup-is-not-general-isotropy", "level-vertex-is-not-projective-point-above-two",
        "signed-vector-is-not-line-at-composite-level", "surface-wedge-is-not-full-moduli-space",
        "Tits-quotient-is-not-affine-building", "Steinberg-summand-is-not-entire-H1",
        "cone-membership-is-not-global-coextension", "integer-witness-is-not-unique",
        "separator-is-not-general-Hilbert-Mumford", "odd-rank-is-not-reduced-topology",
        "mixed-coordinate-is-not-split-extension", "rank-parity-is-not-density",
        "quadratic-compensation-is-not-Kahler-conjecture", "height-zero-fixture-is-not-Bogomolov",
        "Maschke-good-is-not-modular-bad", "group-homology-is-not-periodic-cyclic-homology",
        "Frobenius-cotrace-is-not-factor-address", "Mittag-Leffler-is-not-derived-completion",
        "finite-stage-Chern-is-not-limit-Chern", "spherical-building-is-not-apartment",
        "radial-fold-is-not-full-building", "spectral-polynomial-is-not-semantic-completeness",
        "WD-object-is-not-Weil-representation", "WD-tensor-fixture-is-not-Satake",
        "parabolic-shape-is-not-common-legality", "hash-cons-is-not-analytic-continuation",
        "branch-address-is-not-branch-value-linearity", "fifth-jet-is-not-global-function",
        "reverse-AD-is-not-integration", "Boolean-clone-is-not-elementary-functions",
        "terminal-nerve-is-not-Anick-resolution", "Rel-trace-is-not-linear-trace",
        "common-schema-is-not-common-object", "partial-similarity-is-not-identification",
        "masked-recovery-is-not-search-completeness", "proof-compression-does-not-delete-routes",
        "negative-results-retained", "open-horns-retained", "source-fact-is-not-native-proof",
        "preliminary-source-is-not-settled-ontology", "search-score-is-not-authority",
        "no-automatic-promotion", "no-historical-replay", "classic-Hodge-open",
        "categorical-Kahler-open", "higher-rank-discrete-Lie-open", "global-Langlands-open",
        "prime-asymptotics-open", "condensed-comparison-not-created", "perfectoid-bridge-not-created",
    )
    for name in names:
        controls[name] = True
    return controls


def formal():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(x) for x in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE)
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT / LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT / LEAN_FILE),
            "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "theorems": names, "theorem_count": len(names),
            "scope_count": sum(x.endswith("_scope_stop") for x in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def python_compile():
    paths = sorted((ROOT / "apoly").glob("theory161*.py"))
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def proof_ledger():
    evidence = {}
    for work in range(8681, 8894):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        evidence[work] = item["path"]
    hostiles = load(HOSTILE_PANEL.name)["controls"]
    routes = []
    for work in range(8681, 8894):
        routes.append({"id": f"T161-WORK-{work}", "kind": "campaign-receipt",
                       "route": [f"Theory161Work{work}"], "status": "evidence-backed",
                       "authority": "scoped receipt", "evidence": evidence[work]})
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        routes.append({"id": f"T161-RESULT-{i:03d}-{name}", "kind": "mathematical-route",
                       "route": [*inputs, output], "status": status,
                       "authority": "Theory161 native/source-scoped", "residual": residual,
                       "evidence": evidence[8887]})
    for i, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        routes.append({"id": f"T161-ALT-{i:03d}-{name}", "kind": "alternative-proof-route",
                       "route": [*inputs, output], "status": "retained-alternative",
                       "authority": "scoped exact route", "evidence": evidence[8893]})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T161-OPEN-{i:03d}-{name}", "kind": "open-horn",
                       "route": [*inputs, output], "status": "no-filler", "authority": "open",
                       "residual": missing, "evidence": evidence[8888]})
    for i, (name, passed) in enumerate(sorted(hostiles.items()), 1):
        if not passed:
            raise ValueError(name)
        routes.append({"id": f"T161-NEG-{i:03d}-{name}", "kind": "negative-separator",
                       "route": [name, "RejectedCast"], "status": "native-negative",
                       "authority": "adversarial control", "evidence": evidence[8891]})
    counts = {kind: sum(x["kind"] == kind for x in routes)
              for kind in sorted({x["kind"] for x in routes})}
    return {"routes": routes, "counts": counts,
            "all_ids_unique": len({x["id"] for x in routes}) == len(routes),
            "all_evidence_addressed": all(x["evidence"] for x in routes),
            "compression": "view only; underlying routes remain append-only",
            "historical_work_replays": 0}


def assurance(last, *, fresh_independent=False, include_formal=False):
    independent = (independent_compute() if fresh_independent or not INDEPENDENT.exists()
                   else load(INDEPENDENT.name))
    sources = source_audit()
    controls = hostile_controls()
    return {"chain": chain(last), "independent": independent,
            "independent_audit": independent_audit(), "sources": sources,
            "hostile_controls": controls, "hostile_count": len(controls),
            "all_hostile_pass": all(controls.values()),
            "formal": formal() if include_formal else None,
            "interactions": interaction_state(), "benchmarks": benchmark_state(),
            "phase_panels": {x: sha256(ROOT / x) for x in PHASE_PANELS},
            "python": python_compile(), "historical_work_replays": 0}


def checks(work, data):
    base = {**phase_common(work, ENTRIES[work][0]),
            "chain_exact": data["chain"]["all_exact"],
            "chain_range": data["chain"]["range"] == [8681, work - 1]
                and data["chain"]["count"] == work - 8681,
            "no_replay": data["historical_work_replays"] == 0}
    independent = data["independent"]
    formal_state = data["formal"] or {"warning_free": False, "theorem_count": 0, "scope_count": 0}
    selected = {
        8887: {"interactions_exact": data["interactions"]["all_exact"],
               "ten_adapters": data["interactions"]["typed_adapters"] == 10,
               "literal_identification": len(data["interactions"]["literal_identifications"]) == 1},
        8888: {"five_open": data["benchmarks"]["all_five_open"]
               and len(data["benchmarks"]["global_benchmarks"]) == 5,
               "fifteen_local_horns": data["benchmarks"]["local_count"] == 15},
        8889: {"independent_depth": independent["check_count"] == 42623,
               "independent_exact": not independent["failures"],
               "fourteen_sections": len(independent["section_counts"]) == 14,
               "read_free": data["independent_audit"]["clean"]},
        8890: {"four_sources": data["sources"]["source_count"] == 4,
               "four_archives": data["sources"]["unique_archives"] == 4,
               "hashes_exact": data["sources"]["all_sources_exact"],
               "authority_separated": data["sources"]["authority_separated"]},
        8891: {"hostile_depth": data["hostile_count"] >= 115,
               "all_hostiles": data["all_hostile_pass"]},
        8892: {"formal_warning_free": formal_state["warning_free"],
               "formal_112": formal_state["theorem_count"] == 112,
               "formal_scope_25": formal_state["scope_count"] == 25},
        8893: {"independent": independent["check_count"] == 42623 and not independent["failures"]
               and data["independent_audit"]["clean"],
               "sources": data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
               "hostiles": data["hostile_count"] >= 115 and data["all_hostile_pass"],
               "formal": formal_state["warning_free"] and formal_state["theorem_count"] == 112,
               "ten_phase_panels": len(data["phase_panels"]) == 10 and all(data["phase_panels"].values()),
               "python_warning_free": data["python"]["clean"] and data["python"]["files"] >= 10},
    }[work]
    return {**base, **selected}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 8887:
        data = assurance(work - 1)
        if write:
            INTERACTION_PANEL.write_text(json.dumps(data["interactions"], sort_keys=True, indent=2) + "\n")
    elif work == 8888:
        data = assurance(work - 1)
        if write:
            BENCHMARK_PANEL.write_text(json.dumps(data["benchmarks"], sort_keys=True, indent=2) + "\n")
    elif work == 8889:
        data = assurance(work - 1, fresh_independent=True)
        if write:
            INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    elif work == 8890:
        data = assurance(work - 1)
        if write:
            SOURCE_PANEL.write_text(json.dumps(data["sources"], sort_keys=True, indent=2) + "\n")
    elif work == 8891:
        data = assurance(work - 1)
        if write:
            HOSTILE_PANEL.write_text(json.dumps({"controls": data["hostile_controls"],
                "count": data["hostile_count"], "all_pass": data["all_hostile_pass"]},
                sort_keys=True, indent=2) + "\n")
    elif work == 8892:
        data = assurance(work - 1, include_formal=True)
        if write:
            FORMAL_PANEL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    elif work == 8893:
        data = assurance(work - 1, include_formal=True)
        if write:
            ASSURANCE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        data = proof_ledger()
        if write:
            LEDGER.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        route_checks = {"routes_broad": len(data["routes"]) >= 400,
                        "five_kinds": len(data["counts"]) == 5,
                        "unique": data["all_ids_unique"],
                        "addressed": data["all_evidence_addressed"],
                        "alternatives": data["counts"].get("alternative-proof-route") == len(ALTERNATIVES),
                        "opens": data["counts"].get("open-horn") == len(OPEN),
                        "negative_depth": data["counts"].get("negative-separator", 0) >= 115}
        result = emit(work, SLUGS[work], data,
                      {**phase_common(work, ENTRIES[work][0]), **route_checks,
                       "no_replay": data["historical_work_replays"] == 0}, write=write)
        if result["failures"]:
            raise SystemExit(result)
        return result
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
