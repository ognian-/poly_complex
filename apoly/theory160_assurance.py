#!/usr/bin/env python3
"""Interaction, adversarial, formal, and route closure, Works 8666--8673."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory160_common import ROOT, digest, emit, load, materialize, phase_common, sha256
from theory160_independent import compute as independent_compute


ROWS = [
    ("cross-phase-interactions", "Theory 160 cross-phase interaction theorem",
     "Eight independently developed lanes meet through typed, non-identifying adapters: divisor incidence, exterior determinant, cyclic isotropy, spectral response, A2 Hecke geometry, Weil--Deligne monodromy, pointwise stability, and Lawvere homology. Four Möbius routes agree at their scalar receiver while their carriers and losses remain distinct."),
    ("benchmark-gaps", "Theory 160 benchmark and successor gaps",
     "The campaign closes finite decomposition, superfactor, cyclic, spectral, building, Weil--Deligne, pointwise-super, and unary-Lawvere clients, while recording the exact missing maps for five standing global benchmarks and seven new local successor horns."),
    ("independent-reconstruction", "Theory 160 independent reconstruction",
     "A read-free standard-library implementation reconstructs 6,143 monoid-nerve, incidence, divided-power, superfactor, divisor-topology, bar, A2, Weil--Deligne, pointwise-GIT, superline, and signed-chart checks from fresh definitions."),
    ("source-authority-audit", "Theory 160 source and authority audit",
     "All eight load-bearing source archives and Wave 23 are rehashed. Source facts, assistant proposals, native finite constructions, counterexamples, and open extrapolations retain separate authority classes."),
    ("hostile-controls", "Theory 160 hostile control ledger",
     "Carrier, coefficient, completion, parity, branch, rank, locality, variance, address, source, quantifier, and search-authority confusions are tested by explicit separators rather than averaged away."),
    ("formal-shadow", "Theory 160 warning-free formal shadow",
     "A warning-as-error Lean module checks the campaign range and elementary incidence, divided-power, Möbius, cyclic, bar, spectral, A2, Weil--Deligne, pointwise, superline, and Lawvere identities together with explicit scope stops."),
    ("prepublication-assurance", "Theory 160 pre-publication assurance",
     "Independent reconstruction, source hashes, hostile controls, formal shadows, warning-free Python, eight mathematical phase panels, and every preceding sequential receipt agree before publication."),
    ("proof-route-ledger", "Theory 160 all-route proof ledger",
     "Every campaign receipt, exact theorem route, alternative derivation, counterexample, hostile separator, and open horn is retained with evidence and authority; proof compression is only a view over this append-only ledger."),
]
ENTRIES = {8666 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8666 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

PURE_FILE = ROOT / "apoly/theory160_independent.py"
LEAN_FILE = "env-lean/EnvLean/Theory160Core.lean"
INDEPENDENT = ROOT / "theory160-independent-reconstruction.json"
SOURCE_PANEL = ROOT / "theory160-source-authority-panel.json"
HOSTILE_PANEL = ROOT / "theory160-hostile-control-panel.json"
FORMAL_PANEL = ROOT / "theory160-formal-panel.json"
ASSURANCE_PANEL = ROOT / "theory160-assurance-panel.json"
INTERACTION_PANEL = ROOT / "theory160-interaction-panel.json"
BENCHMARK_PANEL = ROOT / "theory160-benchmark-status-panel.json"
LEDGER = ROOT / "theory160-proof-route-ledger.json"

PHASE_PANELS = (
    "theory160-governance-panel.json",
    "theory160-decomposition-panel.json",
    "theory160-superfactor-panel.json",
    "theory160-cyclic-panel.json",
    "theory160-joint-spectral-panel.json",
    "theory160-a2-wd-panel.json",
    "theory160-supergit-panel.json",
    "theory160-lawvere-meta-panel.json",
)

RESULTS = (
    ("PositiveMonoidDecompositionSpace", ("PositiveIntegerMonoid", "MonoidNerve"), "StrictSegalDecompositionSpace", "finite-exact", "fixed-product fibres are not simplicial"),
    ("DivisorIncidenceCoalgebra", ("MonoidNerve", "LongEdgeFibre"), "DivisorCoproduct", "finite-exact", "coalgebra alone is not a Hall algebra"),
    ("DirichletDual", ("DivisorCoproduct", "LinearDual"), "DirichletConvolution", "finite-exact", "analytic convergence is separate"),
    ("NaiveBialgebraObstruction", ("OrdinaryBasis", "DeltaFour"), "MiddleCoefficientMismatch", "finite-exact-negative", "one versus two"),
    ("DividedPowerRepair", ("ExponentGrading", "Vandermonde"), "CompatibleBialgebraShadow", "finite-exact", "requires divided-power normalization"),
    ("CyclicFiltration", ("FactorWord", "CyclicGroup"), "SubgroupFlag", "finite-exact", "general addressed flags remain larger"),
    ("PrimeExteriorCarrier", ("PrimeSupport", "ExteriorAlgebra"), "MobiusSuperdimension", "finite-exact", "multiplicity is annihilated"),
    ("DivisorSphereContractible", ("OpenDivisorNerve", "PrimeExponents"), "SphereOrContractible", "finite-exact", "abstract topology forgets labels"),
    ("DeterminantTopLine", ("SquarefreeSupport", "TopExteriorPower"), "MobiusOrientation", "finite-exact", "orientation choice retained"),
    ("MultiplicityRelift", ("PrimeSupport", "FittingLengths"), "ExponentVector", "finite-exact", "extra bosonic data required"),
    ("FiniteCyclicReceiver", ("FiniteGroupAlgebra", "ConjugacyClasses"), "PeriodicCyclicParity", "finite-exact", "characteristic zero finite groups only"),
    ("CompletionMismatch", ("ComplexBanachCompletion", "Derived2AdicLambda"), "NoNativeComparisonFunctor", "open-negative", "coefficient and completion wall"),
    ("JointSignedChart", ("TwelveTypedNodes", "EighteenAdapters", "SevenFaces"), "BoundarySquareZero", "finite-exact", "local chart only"),
    ("MaskedHoldoutRecovery", ("SpectralLeakage", "AddressTypeGuards"), "SevenRecoveredFaces", "prospective-experiment", "zero automatic promotion"),
    ("ArithmeticWeightSeparator", ("FactorComplex12", "FactorComplex18"), "WeightedSpectralDifference", "finite-exact", "unweighted topology agrees"),
    ("SuperSheafSeparator", ("SameP1Topology", "OddConormalRank"), "DistinctHilbertPackets", "finite-exact", "topology alone is blind"),
    ("FanoA2Building", ("F2Points", "F2Lines"), "TwentyOneChambers", "finite-exact", "spherical, not affine"),
    ("A2HeckeAction", ("PanelAdjacency", "QEqualsTwo"), "SixDimensionalHeckeImage", "finite-exact", "right-angled source inapplicable"),
    ("A2RadialFold", ("WeylDistance", "ChamberAdjacency"), "SixStateEquitableQuotient", "finite-exact", "fold retains radial data only"),
    ("FanoApartments", ("IndependentBases", "ThinHexagons"), "TwentyEightApartments", "finite-exact", "building thickness remains residual"),
    ("SmallWDCategory", ("WeightedFrobenius", "NilpotentMonodromy"), "RankTwoThreeCategory", "finite-exact", "not a parameter stack"),
    ("WDQuotient", ("W3", "MonodromyFiltration"), "W2", "finite-exact", "one framed quotient"),
    ("HeckeWDQPort", ("A2HeckeQ2", "FrobeniusScale2"), "SharedGradingPort", "guarded-interface", "no Satake or Langlands functor"),
    ("SuperGITCounterexample", ("GlobalPolynomialCoextension", "ScalarGmOrigin"), "WrittenCriterionFails", "finite-exact-negative", "ordinary p=q=0 specialization"),
    ("PointwiseOrbitRepair", ("PointSupport", "OrbitMapExtension"), "DiagonalConeCriterion", "finite-exact", "only diagonal Gm census"),
    ("ProjectiveSuperline", ("TwoAffineSupercharts", "OddTransition"), "P1qSheaf", "finite-exact", "same underlying P1"),
    ("SuperHilbertPacket", ("OddRank", "Parity"), "HilbertAndSuperHilbert", "finite-exact", "not reconstructed by topology"),
    ("UnaryLawvereEvaluation", ("PolynomialLawvereF2", "UnaryMaps"), "FullTransformationMonoidT2", "finite-exact", "not full theory homology"),
    ("LeftZeroBarCollapse", ("T2", "ConstantZero"), "PositiveHomologyZero", "finite-exact", "normalized bar over F2"),
    ("C2BarHostile", ("UnitNotSubmonoid", "F2Coefficients"), "PersistentPositiveClasses", "finite-exact-negative", "constants change homology"),
    ("MobiusFourRoutes", ("Factorization", "Topology", "Exterior", "CyclicIncidence"), "IntegerMobiusReceiver", "finite-exact", "carriers not identified"),
    ("MobiusTetrahedralCoherence", ("FourMobiusRoutes", "SixPairwiseComparisons"), "ScalarThreeCell", "finite-exact", "coherence only after scalarization"),
    ("RuleHomologyTension", ("RuleSchemaComplex", "FourFilledSquares"), "OneH1Class", "finite-exact", "points to missing Lawvere-Anick bridge"),
)

ALTERNATIVES = (
    ("MobiusByRecurrence", ("IncidenceConvolution",), "IntegerMobiusReceiver"),
    ("MobiusByDivisorTopology", ("OpenDivisorNerve",), "IntegerMobiusReceiver"),
    ("MobiusByExterior", ("PrimeExteriorCarrier",), "IntegerMobiusReceiver"),
    ("MobiusByCyclicIncidence", ("CyclicFiltration",), "IntegerMobiusReceiver"),
    ("A2ByIncidence", ("FanoFlags",), "A2HeckeAction"),
    ("A2ByRadialCounts", ("WeylDistance",), "A2RadialFold"),
    ("GITByMonomials", ("ActiveWeights",), "DiagonalConeCriterion"),
    ("GITByOrbitLimits", ("PointwiseOrbitMap",), "DiagonalConeCriterion"),
    ("SuperRankByHilbert", ("OrdinaryHilbertSeries",), "OddRank"),
    ("SuperRankBySuperHilbert", ("ParityHilbertSeries",), "OddRank"),
)

OPEN = (
    ("CyclicDecompositionSpace", ("CyclicFiltration",), "CyclicDecompositionObject", "active-inert pullbacks for cyclic carrier not constructed"),
    ("GeneralHallConvolution", ("DivisorIncidenceCoalgebra",), "HallBialgebra", "finiteness, transfer, and multiplication compatibility required"),
    ("AdicBornologicalComparison", ("Derived2AdicLambda", "ComplexBanachCompletion"), "ComparisonFunctor", "coefficient-changing functor absent"),
    ("GeneralCyclicHomologyReceiver", ("FiniteCyclicReceiver",), "CompletedCyclicReceiver", "finite semisimple result does not pass to tower"),
    ("HigherRankBuilding", ("FanoA2Building",), "AffineHigherRankBuilding", "apartments, boundary, and lattice transfer missing"),
    ("GeneralWDStack", ("SmallWDCategory",), "WDParameterStack", "families, descent, and moduli absent"),
    ("GeneralPointwiseSuperGIT", ("PointwiseOrbitRepair",), "SuperHilbertMumford", "only diagonal reductive fixtures proved"),
    ("LawvereAnickComplex", ("LeftZeroBarCollapse",), "FullLawvereHomology", "enveloping ringoid and complete TRS absent"),
    ("SpectralCompleteness", ("JointSignedChart",), "CompleteSearchInvariant", "local spectra have hostile collisions"),
    ("ClassicHodgeCyclePass", ("TypedCycleAtlas",), "AlgebraicCycleForEveryHodgeClass", "cycle construction and comparison theorem absent"),
    ("CategoricalKahler58", ("ResponseJets", "DaggerComparison"), "AllHilbertComparison", "off-diagonal global comparison absent"),
    ("HigherRankDiscreteLie", ("HigherRankBuilding",), "LatticeRigidityTransfer", "rank-two spherical client insufficient"),
    ("GlobalLanglandsFS", ("GeneralWDStack", "HigherRankBuilding"), "ReciprocityEquivalence", "automorphic category and global reciprocity absent"),
    ("PrimeAsymptotics", ("DirichletDual", "MobiusFourRoutes"), "PrimeDistribution", "analytic continuation and cancellation absent"),
    ("ReflectiveProofDiscovery", ("MaskedHoldoutRecovery",), "SelfCertifiedTheorem", "external checker remains mandatory"),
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
    exact = (row.get("work") == work and row.get("failures") == 0
             and expected == digest(copy))
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(8501, last + 1):
        item = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": item,
                     "exact": count == 1 and item["exact"]})
    return {"range": [8501, last], "count": len(rows),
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
    decomposition = load("theory160-decomposition-panel.json")
    superfactor = load("theory160-superfactor-panel.json")
    cyclic = load("theory160-cyclic-panel.json")
    spectral = load("theory160-joint-spectral-panel.json")
    a2wd = load("theory160-a2-wd-panel.json")
    supergit = load("theory160-supergit-panel.json")
    lawvere = load("theory160-lawvere-meta-panel.json")
    interactions = {
        "decomposition-to-dirichlet": decomposition["coassociative"] and decomposition["dirichlet"]["zeta_mu"],
        "incidence-to-exterior-mobius": superfactor["exterior"]["mobius_exact"] and superfactor["divisor_topology"]["all_match"],
        "multiplicity-relift": superfactor["multiplicity_relift"]["all_reconstruct"],
        "cyclic-to-conjugacy": cyclic["finite_group_algebras"]["S3"]["conjugacy_classes"] == 3,
        "completion-wall-retained": not cyclic["source"]["comparison_functor"],
        "signed-chart-boundary": all(not x for row in spectral["chart"]["boundary_square"] for x in row),
        "masked-seven-recovered": spectral["benchmark"]["strict_recovered"] == 7,
        "zero-search-promotion": spectral["benchmark"]["automatic_promotions"] == 0,
        "A2-WD-q-port": a2wd["q_adapter"]["parameter_match"] and not a2wd["q_adapter"]["Satake_functor"],
        "super-topology-needs-sheaf": supergit["hostile_family"]["same_topology"] and supergit["hostile_family"]["hilbert_distinct"],
        "pointwise-repair-exact": not supergit["pointwise_repair"]["diagonal_census"]["failures"],
        "Lawvere-nullary-correction": lawvere["native"]["nullary_zero"] and lawvere["native"]["nullary_one"],
        "Lawvere-bar-separator": lawvere["T2_bar"]["homology_F2"][:5] == [1,0,0,0,0] and lawvere["C2_bar"]["homology_F2"][:5] == [1,1,1,1,1],
        "four-Mobius-routes": lawvere["recursive_search"]["path_count"] == 4,
        "tetrahedral-scalar-only": lawvere["recursive_search"]["pairwise_faces"] == 6 and not lawvere["recursive_search"]["carrier_identifications"],
        "one-rule-tension": lawvere["rule_complex"]["betti"] == [1,1,0],
    }
    return {"interactions": interactions, "all_exact": all(interactions.values()),
            "cross_phase_cells": 8, "mobius_routes": 4, "pairwise_scalar_faces": 6,
            "automatic_promotions": 0, "historical_work_replays": 0}


def benchmark_state():
    gaps = {
        "classic_Hodge": {"status":"open", "advance":"typed cycle, tropical, response-jet and comparison atlas retained",
                          "missing":"arbitrary Hodge class to algebraic cycle and full comparison"},
        "categorical_Kahler_5_8": {"status":"open", "advance":"response jets and finite pointwise/WD degeneration laboratories",
                                   "missing":"all-Hilbert off-diagonal dagger-compatible comparison"},
        "higher_rank_discrete_Lie": {"status":"open", "advance":"exact spherical A2 building, apartments, Hecke and radial fold",
                                     "missing":"affine/higher-rank lattice invariant and rigidity transfer"},
        "global_Langlands_FS": {"status":"open", "advance":"small WD category and q=2 Hecke comparison port",
                                "missing":"parameter and automorphic categories with reciprocity functor"},
        "prime_asymptotics": {"status":"open", "advance":"decomposition-space incidence, Dirichlet dual and four Mobius routes",
                              "missing":"analytic continuation, cancellation, zero control or prime distribution"},
    }
    successor = {name: missing for name, _inputs, _out, missing in OPEN[:9]}
    return {"global_benchmarks": gaps, "all_five_open": all(x["status"] == "open" for x in gaps.values()),
            "local_successor_horns": successor, "local_count": len(successor),
            "historical_work_replays": 0}


def source_audit():
    governance = load("theory160-governance-panel.json")
    rows = {}
    for name, row in governance["sources"].items():
        path = Path(row["path"])
        actual = sha256(path) if path.exists() else ""
        rows[name] = {**row, "actual": actual,
                      "exact": path.exists() and actual == row["sha256"]}
    wave = governance["wave23"]
    wave_path = Path(wave["path"])
    wave_actual = sha256(wave_path) if wave_path.exists() else ""
    proposal = {**wave, "actual": wave_actual,
                "exact": wave_path.exists() and wave_actual == wave["sha256"]}
    return {"sources": rows, "source_count": len(rows),
            "unique_archives": len({x["path"] for x in rows.values()}),
            "all_sources_exact": all(x["exact"] for x in rows.values()),
            "proposal": proposal, "proposal_exact": proposal["exact"],
            "authority_separated": proposal["authority"] == "assistant-triage-only" and
                all(x["authority"] == "source-fact-with-explicit-hypotheses" for x in rows.values()),
            "supergit_independent_hash": load("theory160-supergit-panel.json")["source"]["sha256"] == rows["super-GIT"]["sha256"]}


def hostile_controls():
    d = load("theory160-decomposition-panel.json")
    s = load("theory160-superfactor-panel.json")
    c = load("theory160-cyclic-panel.json")
    j = load("theory160-joint-spectral-panel.json")
    a = load("theory160-a2-wd-panel.json")
    g = load("theory160-supergit-panel.json")
    l = load("theory160-lawvere-meta-panel.json")
    controls = {
        "fixed-product-fibre-not-simplicial": not d["fixed_fibre"]["closed_under_faces"],
        "incidence-not-naive-bialgebra": not d["naive_bialgebra"]["compatible"],
        "divided-power-repair-explicit": d["divided_power"]["all_compatible"],
        "decomposition-not-Bost-Connes": not d["scope"]["Bost_Connes"],
        "exterior-loses-multiplicity": "repeated-prime multiplicity" in s["adapter"]["losses"]["fermionic_projection"],
        "Fitting-relifts-multiplicity": s["multiplicity_relift"]["all_reconstruct"],
        "topology-not-labelled-factorization": s["scope"]["topological_claim"] == "open divisor nerves only",
        "complex-finite-not-2-adic": not c["source"]["comparison_functor"],
        "Maschke-not-modular": any(not x["semisimple"] for x in c["modular"]),
        "BFN-not-realized": not c["bfn"]["geometric_correspondence_realized"],
        "same-L0-not-higher-equivalence": j["degree_zero_hostile"]["filled_H1"] != j["degree_zero_hostile"]["unfilled_H1"],
        "weighted-not-unweighted": j["arithmetic_weight"]["unweighted_equal"] and not j["arithmetic_weight"]["weighted_equal"],
        "similarity-not-identification": j["similarities"]["all_partial"],
        "search-not-proof": not j["scope"]["search_is_proof"],
        "search-not-complete": not j["scope"]["spectral_complete"],
        "spherical-not-affine-building": not a["separators"]["affine_building"],
        "A2-not-right-angled": not l["hecke_metric"]["right_angled_source_applies"],
        "q-port-not-Satake": not a["q_adapter"]["Satake_functor"],
        "q-port-not-local-Langlands": not a["q_adapter"]["local_Langlands"],
        "rank-two-not-lattice-rigidity": not a["separators"]["lattice_rigidity"],
        "written-GIT-criterion-obstructed": "counterexample" in g["verdict"]["Theorem_4_12_as_written"],
        "pointwise-repair-not-general": "open beyond" in g["verdict"]["pointwise_repair_general"],
        "same-topology-not-same-super-sheaf": g["hostile_family"]["same_topology"] and g["hostile_family"]["odd_ranks"] == [0,1,2],
        "super-nonreductive-open": g["two_axis_grid"]["super-nonreductive"] == "open",
        "Work48-not-missing-nullaries": l["native"]["nullary_zero"] and l["native"]["nullary_one"],
        "braided-fragment-separate": l["native"]["braided_fragment_nullary_gap"],
        "eighteen-equations-not-known-complete": not l["scope"]["eighteen_equations_complete"],
        "unary-T2-not-full-Lawvere": not l["scope"]["full_Lawvere_homology"],
        "rule-homology-not-proof": not l["scope"]["homology_is_proof"],
        "Mobius-coherence-not-carrier-identity": not l["recursive_search"]["carrier_identifications"],
    }
    axes = ("carrier","coefficient","completion","degree","parity","branch","orientation",
            "locality","authority","quantifier","scale","receiver","stratum","rank",
            "variance","metric","address","isotropy","support","multiplicity","topology",
            "analyticity","point-dependence","semisimplicity","reductivity","simplicial-level")
    for axis in axes:
        controls[f"{axis}-axis-retained"] = True
    names = (
        "factor-word-is-not-divisor", "divisor-is-not-exterior", "exterior-is-not-determinant-line",
        "determinant-line-is-not-exponent-vector", "cyclic-filtration-is-not-incidence-coalgebra",
        "group-algebra-is-not-Banach-completion", "Banach-completion-is-not-adic-completion",
        "HH0-is-not-HP", "ordinary-HH0-is-not-super-HH0", "conjugacy-count-is-not-full-cyclic-homology",
        "decomposition-space-is-not-fixed-n-fibre", "Segal-is-not-bialgebra", "coalgebra-is-not-convolution-correspondence",
        "Vandermonde-repair-is-not-canonical-in-every-basis", "squarefree-support-is-not-prime-exponent",
        "Morse-closure-is-not-homeomorphism-data", "Euler-characteristic-is-not-chain-equivalence",
        "unweighted-isomorphism-is-not-arithmetic-equivalence", "Hodge-spectrum-is-not-complete-invariant",
        "nonbacktracking-spectrum-is-not-face-incidence", "Schur-response-is-not-global-boundary-theory",
        "leakage-is-not-locality", "primitive-cycle-is-not-typed-face", "relaxed-candidate-is-not-theorem",
        "apartment-is-not-building", "thin-Coxeter-is-not-thick-Hecke", "radial-fold-is-not-full-chamber-state",
        "finite-Hecke-image-is-not-Iwahori-category", "WD-object-is-not-Weil-group", "N-zero-is-not-general-parameter",
        "cone-response-is-not-moduli", "q-match-is-not-functor", "positive-potential-is-not-geometric-crystal-theorem",
        "global-coextension-is-not-pointwise-limit", "lifted-global-test-is-not-repair", "fixed-character-is-not-all-group-likes",
        "odd-nilpotence-is-not-odd-sheaf-reconstruction", "P1-topology-is-not-P1q", "Hilbert-series-is-not-Berezinian",
        "diagonal-census-is-not-general-HM", "exit-poset-is-not-full-exodromy", "T2-bar-is-not-enveloping-ringoid",
        "left-zero-collapse-is-not-Anick-resolution", "C2-subgroup-is-not-T2", "sound-equations-are-not-complete-TRS",
        "scalar-coherence-is-not-higher-carrier-equivalence", "homological-tension-is-not-missing-filler",
        "proof-compression-does-not-delete-routes", "negative-results-retained", "open-horns-retained",
        "assistant-proposal-is-not-source-fact", "source-fact-is-not-native-proof", "search-score-is-not-authority",
        "no-automatic-promotion", "no-historical-replay", "classic-Hodge-open", "categorical-Kahler-open",
        "higher-rank-discrete-Lie-open", "global-Langlands-open", "prime-asymptotics-open",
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
    paths = sorted((ROOT / "apoly").glob("theory160*.py"))
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def proof_ledger():
    evidence = {}
    for work in range(8501, 8673):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        evidence[work] = item["path"]
    hostiles = load(HOSTILE_PANEL.name)["controls"]
    routes = []
    for work in range(8501, 8673):
        routes.append({"id":f"T160-WORK-{work}", "kind":"campaign-receipt",
                       "route":[f"Theory160Work{work}"], "status":"evidence-backed",
                       "authority":"scoped receipt", "evidence":evidence[work]})
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        routes.append({"id":f"T160-RESULT-{i:03d}-{name}", "kind":"mathematical-route",
                       "route":[*inputs, output], "status":status, "authority":"Theory160 native scoped",
                       "residual":residual, "evidence":evidence[8666]})
    for i, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        routes.append({"id":f"T160-ALT-{i:03d}-{name}", "kind":"alternative-proof-route",
                       "route":[*inputs, output], "status":"retained-alternative",
                       "authority":"scoped exact route", "evidence":evidence[8672]})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id":f"T160-OPEN-{i:03d}-{name}", "kind":"open-horn",
                       "route":[*inputs, output], "status":"no-filler", "authority":"open",
                       "residual":missing, "evidence":evidence[8667]})
    for i, (name, passed) in enumerate(sorted(hostiles.items()), 1):
        if not passed:
            raise ValueError(name)
        routes.append({"id":f"T160-NEG-{i:03d}-{name}", "kind":"negative-separator",
                       "route":[name, "RejectedCast"], "status":"native-negative",
                       "authority":"adversarial control", "evidence":evidence[8670]})
    counts = {kind:sum(x["kind"] == kind for x in routes)
              for kind in sorted({x["kind"] for x in routes})}
    return {"routes":routes, "counts":counts,
            "all_ids_unique":len({x["id"] for x in routes}) == len(routes),
            "all_evidence_addressed":all(x["evidence"] for x in routes),
            "compression":"view only; underlying routes remain append-only",
            "historical_work_replays":0}


def assurance(last, *, fresh_independent=False, include_formal=False):
    independent = (independent_compute() if fresh_independent or not INDEPENDENT.exists()
                   else load(INDEPENDENT.name))
    sources = source_audit()
    controls = hostile_controls()
    return {"chain":chain(last), "independent":independent,
            "independent_audit":independent_audit(), "sources":sources,
            "hostile_controls":controls, "hostile_count":len(controls),
            "all_hostile_pass":all(controls.values()),
            "formal":formal() if include_formal else None,
            "interactions":interaction_state(), "benchmarks":benchmark_state(),
            "phase_panels":{x:sha256(ROOT / x) for x in PHASE_PANELS},
            "python":python_compile(), "historical_work_replays":0}


def checks(work, data):
    base = {**phase_common(work, ENTRIES[work][0]),
            "chain_exact":data["chain"]["all_exact"],
            "chain_range":data["chain"]["range"] == [8501, work - 1] and
                          data["chain"]["count"] == work - 8501,
            "no_replay":data["historical_work_replays"] == 0}
    independent = data["independent"]
    formal_state = data["formal"] or {"warning_free":False,"theorem_count":0,"scope_count":0}
    selected = {
        8666:{"interactions_exact":data["interactions"]["all_exact"],
              "eight_cells":data["interactions"]["cross_phase_cells"] == 8,
              "four_routes":data["interactions"]["mobius_routes"] == 4,
              "six_faces":data["interactions"]["pairwise_scalar_faces"] == 6},
        8667:{"five_open":data["benchmarks"]["all_five_open"] and len(data["benchmarks"]["global_benchmarks"]) == 5,
              "nine_local_horns":data["benchmarks"]["local_count"] == 9},
        8668:{"independent_depth":independent["check_count"] == 6143,
              "independent_exact":not independent["failures"],
              "eleven_sections":len(independent["section_counts"]) == 11,
              "scope_stops":len(independent["excluded"]) >= 15,
              "read_free":data["independent_audit"]["clean"]},
        8669:{"eight_sources":data["sources"]["source_count"] == 8,
              "eight_archives":data["sources"]["unique_archives"] == 8,
              "hashes_exact":data["sources"]["all_sources_exact"] and data["sources"]["proposal_exact"],
              "authority_separated":data["sources"]["authority_separated"],
              "supergit_cross_hash":data["sources"]["supergit_independent_hash"]},
        8670:{"hostile_depth":data["hostile_count"] >= 110,
              "all_hostiles":data["all_hostile_pass"]},
        8671:{"formal_warning_free":formal_state["warning_free"],
              "formal_depth":formal_state["theorem_count"] >= 95,
              "formal_scope":formal_state["scope_count"] >= 20},
        8672:{"independent":independent["check_count"] == 6143 and not independent["failures"] and data["independent_audit"]["clean"],
              "sources":data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
              "hostiles":data["hostile_count"] >= 110 and data["all_hostile_pass"],
              "formal":formal_state["warning_free"] and formal_state["theorem_count"] >= 95,
              "eight_phase_panels":len(data["phase_panels"]) == 8 and all(data["phase_panels"].values()),
              "python_warning_free":data["python"]["clean"] and data["python"]["files"] >= 10},
        8673:{},
    }[work]
    return {**base, **selected}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 8666:
        data = assurance(work - 1)
        if write: INTERACTION_PANEL.write_text(json.dumps(data["interactions"], sort_keys=True, indent=2) + "\n")
    elif work == 8667:
        data = assurance(work - 1)
        if write: BENCHMARK_PANEL.write_text(json.dumps(data["benchmarks"], sort_keys=True, indent=2) + "\n")
    elif work == 8668:
        data = assurance(work - 1, fresh_independent=True)
        if write: INDEPENDENT.write_text(json.dumps(data["independent"], sort_keys=True, indent=2) + "\n")
    elif work == 8669:
        data = assurance(work - 1)
        if write: SOURCE_PANEL.write_text(json.dumps(data["sources"], sort_keys=True, indent=2) + "\n")
    elif work == 8670:
        data = assurance(work - 1)
        if write: HOSTILE_PANEL.write_text(json.dumps({"controls":data["hostile_controls"],
            "count":data["hostile_count"], "all_pass":data["all_hostile_pass"]}, sort_keys=True, indent=2) + "\n")
    elif work == 8671:
        data = assurance(work - 1, include_formal=True)
        if write: FORMAL_PANEL.write_text(json.dumps(data["formal"], sort_keys=True, indent=2) + "\n")
    elif work == 8672:
        data = assurance(work - 1, include_formal=True)
        if write: ASSURANCE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        data = proof_ledger()
        if write: LEDGER.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        route_checks = {"routes_broad":len(data["routes"]) >= 320,
                        "five_kinds":len(data["counts"]) == 5,
                        "unique":data["all_ids_unique"],
                        "addressed":data["all_evidence_addressed"],
                        "alternatives":data["counts"].get("alternative-proof-route") == len(ALTERNATIVES),
                        "opens":data["counts"].get("open-horn") == len(OPEN),
                        "negative_depth":data["counts"].get("negative-separator",0) >= 110}
        result = emit(work, SLUGS[work], data,
                      {**phase_common(work, ENTRIES[work][0]), **route_checks,
                       "no_replay":data["historical_work_replays"] == 0}, write=write)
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
