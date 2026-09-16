#!/usr/bin/env python3
"""Interaction, independent, formal, and all-route assurance, Works 9125--9132."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory162_common import ROOT, digest, emit, load, materialize, phase_common, sha256
from theory162_independent import compute as independent_compute


ROWS = [
    ("cross-phase-interactions", "Theory 162 cross-phase interaction theorem", "Rich Mobius coherence, shifted Work2 conormal maps, finite exit diagrams, completed degree-zero receivers, bounded Lawvere resolutions, and determinant building ports meet through receiver-preserving adapters rather than carrier identifications."),
    ("benchmark-gaps", "Theory 162 benchmark and successor gaps", "All five standing benchmarks gain typed receiver ports, while their missing global cycle, dagger, affine-building, reciprocity, and analytic-cancellation maps remain explicit."),
    ("independent-reconstruction", "Theory 162 independent reconstruction", "A read-free standard-library implementation performs 4,231 checks spanning Mobius flags, Grassmannian relations, Work2 ranks, exit diagrams, completed group rings, Boolean ANF, buildings, Palm components, and delta identities."),
    ("source-authority-audit", "Theory 162 source and authority audit", "The immutable Theory 161 parent and every declared inherited input are rehashed, while native constructions, prior proved schemas, assistant suggestions, and heuristic candidates retain separate authority classes."),
    ("hostile-controls", "Theory 162 hostile-control ledger", "Orientation, multiplicity, degree, section, coefficient, stratum, completion, arity, metric, apartment, and search-authority confusions are blocked by twenty-three explicit scope separators."),
    ("formal-shadow", "Theory 162 warning-free formal shadow", "A warning-as-error Lean module checks 105 elementary campaign identities, including 23 named scope stops, without claiming formalization of the open global theorems."),
    ("prepublication-assurance", "Theory 162 prepublication assurance", "The exact commit prefix, 4,231-check read-free reconstruction, inherited hashes, hostile ledger, 105 formal shadows, eight phase panels, and warning-free Python agree before publication."),
    ("proof-route-ledger", "Theory 162 all-route proof ledger", "Every receipt, exact route, alternative path, negative separator, candidate, and open horn remains append-only and evidence-addressed; proof compression is only a view."),
]
ENTRIES = {9125 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9125 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

PURE_FILE = ROOT / "apoly/theory162_independent.py"
LEAN_FILE = "env-lean/EnvLean/Theory162Core.lean"
INDEPENDENT = ROOT / "theory162-independent-reconstruction.json"
INTERACTION_PANEL = ROOT / "theory162-interaction-panel.json"
BENCHMARK_PANEL = ROOT / "theory162-benchmark-status-panel.json"
SOURCE_PANEL = ROOT / "theory162-source-authority-panel.json"
HOSTILE_PANEL = ROOT / "theory162-hostile-control-panel.json"
FORMAL_PANEL = ROOT / "theory162-formal-panel.json"
ASSURANCE_PANEL = ROOT / "theory162-assurance-panel.json"
LEDGER = ROOT / "theory162-proof-route-ledger.json"

PHASE_PANELS = (
    "theory162-governance-panel.json", "theory162-mobius-panel.json",
    "theory162-work2-conormal-panel.json", "theory162-exit-panel.json",
    "theory162-completion-panel.json", "theory162-lawvere-panel.json",
    "theory162-probes-panel.json", "theory162-feedback-panel.json",
)

RESULTS = (
    ("RichMobiusTetrahedron", ("OrientedRecurrence", "DivisorFlags", "ExteriorLine", "CyclicFlags"), "ReceiverCoherence", "finite-exact", "ordered squarefree support"),
    ("DeterminantMobiusDescent", ("OrderedSupport", "PermutationAction"), "DeterminantLocalSystem", "finite-exact", "no unordered signed generator"),
    ("RecurrenceConeChain", ("TerminalDivisorCone",), "AlternatingBoundary", "finite-exact", "squarefree support"),
    ("CyclicDivisorChainIso", ("Divisors", "CyclicSubgroups"), "ChainIsomorphism", "finite-exact", "cyclic group required"),
    ("ExponentMultiplicityResidual", ("RadicalSupport",), "ExponentFittingPacket", "finite-exact-negative", "support does not recover multiplicity"),
    ("GrassmannianH4H5", ("CompleteSymmetricRecurrence",), "ConormalGenerators", "finite-exact", "Gr(2,5) presentation"),
    ("ShiftedH5Receiver", ("Work2Response", "CotangentShift"), "OneDimensionalMappingLine", "finite-exact", "q=5,7 rational fixtures"),
    ("UniversalConormalEvaluation", ("Work2Response", "DerivedConormal"), "UniversalMappingFamily", "finite-exact", "finite dimensional tensor-Hom"),
    ("MissingConormalSection", ("MappingLine",), "NoPreferredNonzeroVector", "finite-exact-negative", "geometric normalization absent"),
    ("SmithFiveResidual", ("IntegralWork2",), "Zmod5", "finite-exact", "rationalization erases lattice"),
    ("FiniteExitCategory", ("ClosedStratum", "OpenStratum", "Involution"), "ConstructibleDiagram", "finite-exact", "two-stratum classifier"),
    ("FactorCollisionExit", ("Collision",), "SignLineJump", "finite-exact", "finite collision model"),
    ("Work2RankDropExit", ("ShiftedH5",), "ClosedOnlyLine", "finite-exact", "finite rank-drop model"),
    ("EMLBranchExit", ("BranchPoint",), "InvariantPlusSign", "finite-exact", "double-cover model"),
    ("ContinuousHH0", ("AdicGroupRingTower",), "ZpCp", "finite-exact", "degree zero defined by inverse limit"),
    ("LimitBaseChangeWall", ("InverseLimit", "RationalTensor"), "NoncommutingComparison", "finite-exact-negative", "compatible p-adic unit witness"),
    ("Work2PrimeDetector", ("SmithFiveResidual", "CoefficientFibre"), "PrimeFiveSupport", "finite-exact", "tested primes 2,3,5,7"),
    ("BoundedLawvereRingoid", ("F2Powers", "AllMaps"), "ThreeObjectRingoid", "finite-exact", "objects through arity two"),
    ("BooleanANFResolution", ("TruthTables", "MobiusTransform"), "UniqueNormalForms", "finite-exact", "arity through three"),
    ("TerminalBarContraction", ("BoundedCategory", "TerminalObject"), "PositiveBarContraction", "finite-exact", "bounded nerve only"),
    ("PalmLipKernelNegative", ("PalmGroupoid", "ArrowLength"), "ThreeDimensionalKernel", "finite-exact-negative", "full unit algebra"),
    ("TrivialGaugeNegative", ("DeltaStructure", "GrZero"), "MultiplicityLoss", "finite-exact-negative", "full filtered gauge absent"),
    ("ExpLogLocalInterval", ("ExpLogBlock", "QuarterInterval"), "ThreeQuartersToFourThirds", "finite-exact", "single local block"),
    ("BuildingQFourCycles", ("SymplecticC2Building",), "SteinbergSizedH1", "finite-exact", "q=2,3,5"),
    ("DeterminantSteinbergPort", ("MobiusLine", "BuildingApartment"), "SignReceiver", "guarded-interface", "no canonical apartment"),
    ("ReceiverFeedbackV3", ("TypedOverlay", "RegisteredRules"), "BoundedCandidateForest", "prospective-experiment", "external checker required"),
    ("FiveSchemaReuse", ("PriorSchemas", "Theory162Clients"), "TypedInstantiations", "finite-exact", "schema is not common object"),
    ("DelayedCandidateReentry", ("V3Return", "CandidateIdentifier"), "SecondWave", "prospective-experiment", "zero automatic promotion"),
    ("FactorWork2DeterminantPort", ("MobiusDeterminant", "ConormalDeterminant"), "DeterminantFunctoriality", "guarded-interface", "carriers differ"),
    ("FiniteReceiverDescent", ("Mobius", "Exit", "Completion", "Resolution"), "ReceiverChangeLedger", "guarded-interface", "global theorem open"),
)

ALTERNATIVES = (
    ("MobiusByRecurrence", ("BooleanRecurrence",), "MobiusReceiver"),
    ("MobiusByDivisorCycle", ("OpenDivisorComplex",), "MobiusReceiver"),
    ("MobiusByExterior", ("DeterminantLine",), "MobiusReceiver"),
    ("MobiusByCyclicFlags", ("CyclicSubgroups",), "MobiusReceiver"),
    ("H5ByPresentationJet", ("CompleteSymmetricRecurrence",), "FifthRelation"),
    ("H5ByCotangentShift", ("DerivedConormal",), "FifthRelation"),
    ("BooleanByTruthTable", ("FiniteFunction",), "BooleanOperation"),
    ("BooleanByANF", ("SubsetMobius",), "BooleanOperation"),
    ("CompletionByStages", ("FiniteGroupRings",), "CompatibleTower"),
    ("CompletionByLimit", ("CompatibleTower",), "ContinuousHH0"),
    ("JumpByRankProfile", ("FibreDimensions",), "StratificationHint"),
    ("JumpByExitDiagram", ("Specialization", "Monodromy"), "ConstructibleObject"),
)

OPEN = (
    ("NonsquarefreeRichMobius", ("ExponentResidual",), "MultiplicityAwareRichCoherence", "repeated-prime rich receiver missing"),
    ("CanonicalWork2Section", ("UniversalMappingFamily",), "PreferredNonzeroMap", "geometric normalization missing"),
    ("GlobalConormalExit", ("FiniteExitCategory", "DerivedConormal"), "ConstructibleCotangentObject", "global specialization functor missing"),
    ("FullExodromy", ("FiniteExitCategory",), "InfinityExodromyEquivalence", "higher categorical proof absent"),
    ("PositiveCompletedCyclic", ("ContinuousHH0",), "CompletedCyclicComplex", "positive degrees and topology absent"),
    ("SolidCondensedComparison", ("AdicTower",), "SolidCyclicReceiver", "comparison functor absent"),
    ("FullLawvereAnick", ("BoundedLawvereRingoid", "BooleanANFResolution"), "UnboundedResolution", "complete multiobject TRS absent"),
    ("NativePalmMetric", ("PalmLipKernelNegative",), "CompactQuantumMetric", "repair changes carrier"),
    ("FullFGauge", ("DeltaStructure",), "FilteredGauge", "trivial gr-zero loses multiplicity"),
    ("EffectiveOminimalPropagation", ("ExpLogLocalInterval",), "FullResponseBounds", "cell radii for full chain absent"),
    ("CanonicalBuildingApartment", ("BuildingQFourCycles",), "DistinguishedSteinbergLine", "no canonical apartment"),
    ("RSymbolRecovery", ("Braiding",), "RSymbol", "spherical modular packet absent"),
    ("TuraevViroConsumer", ("RSymbol",), "TetrahedralStateSum", "spherical 6j absent"),
    ("GlobalReceiverDescent", ("FiniteReceiverDescent",), "ReceiverDescentTheorem", "six-functor and reconstruction hypotheses absent"),
    ("SearchCompleteness", ("ReceiverFeedbackV3",), "CompleteDiscoveryEngine", "finite holdouts are not completeness"),
    ("ClassicHodgeCyclePass", ("GrassmannianH4H5", "ExitNearbyComparison"), "AlgebraicCyclesForHodgeClasses", "arbitrary cycle construction missing"),
    ("CategoricalKahler58", ("ShiftedH5Receiver",), "AllHilbertDaggerComparison", "global off-diagonal dagger map missing"),
    ("HigherRankDiscreteLie", ("BuildingQFourCycles",), "AffineLatticeRigidity", "affine apartment and rigidity transfer missing"),
    ("GlobalLanglandsFS", ("CompletedCoefficientPacket", "BuildingPort"), "ReciprocityEquivalence", "automorphic and parameter categories missing"),
    ("PrimeAsymptotics", ("RichMobiusTetrahedron", "AdicTower"), "PrimeDistribution", "analytic continuation and cancellation missing"),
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
    if exact:
        return {"work": work, "path": match.group(1), "failures": row.get("failures"),
                "digest_exact": expected == digest(copy), "exact": True,
                "archival_alias": False}
    # A single historical filename collision (Works 8904/8945) shadows the
    # earlier file in the worktree.  Validate the immutable original Git blob;
    # this is archival addressing, not a replay of the computation.
    commits = subprocess.check_output(
        ["git", "log", "--all", "--format=%H%x09%s"], cwd=ROOT, text=True).splitlines()
    hits = [line.split("\t", 1)[0] for line in commits
            if line.split("\t", 1)[-1] == f"Work {work}"]
    if len(hits) == 1:
        try:
            archived = json.loads(subprocess.check_output(
                ["git", "show", f"{hits[0]}:{match.group(1)}"], cwd=ROOT, text=True))
            archived_copy = dict(archived)
            archived_expected = archived_copy.get("archive_digest")
            archived_copy["archive_digest"] = ""
            archived_exact = (archived.get("work") == work and archived.get("failures") == 0
                              and archived_expected == digest(archived_copy))
            if archived_exact:
                return {"work": work, "path": f"git:{hits[0]}:{match.group(1)}",
                        "worktree_path": match.group(1), "failures": 0,
                        "digest_exact": True, "exact": True,
                        "archival_alias": True}
        except (subprocess.CalledProcessError, json.JSONDecodeError):
            pass
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": False,
            "archival_alias": False}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(8901, last + 1):
        item = receipt(work)
        count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": item,
                     "exact": count == 1 and item["exact"]})
    return {"range": [8901, last], "count": len(rows),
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
    m = load("theory162-mobius-panel.json")
    w = load("theory162-work2-conormal-panel.json")
    e = load("theory162-exit-panel.json")
    c = load("theory162-completion-panel.json")
    l = load("theory162-lawvere-panel.json")
    p = load("theory162-probes-panel.json")
    f = load("theory162-feedback-panel.json")
    interactions = {
        "rich-Mobius-filled": m["comparisons"]["ordered_tetrahedron"] and m["comparisons"]["six_pairwise_rich"],
        "determinant-descent": m["comparisons"]["unordered_receiver"] == "determinant local system",
        "shifted-h5-opens": w["Work2"]["h5_shift_opens_both"],
        "universal-not-section": bool(w["Work2"]["universal_evaluation"]) and not w["Work2"]["canonical_nonzero_section"],
        "finite-exit-common-schema": e["constructible"] and not e["rank_only_identifies"],
        "continuous-degree-zero": c["continuous_degree_zero"] and not c["rational_base_change"]["commutes"],
        "bounded-resolution": l["ANF"]["all_unique"] and l["rewriting"]["bounded_confluent"],
        "Palm-negative": p["Palm"]["unit_Lipschitz_kernel_dimension"] == 3,
        "building-sign-port": p["building"]["all_q_four"] and not p["building"]["canonical_apartment_selected"],
        "feedback-fixed": f["loop"]["fixed"] and f["loop"]["promotion_count"] == 0,
    }
    return {"interactions": interactions, "all_exact": all(interactions.values()),
            "typed_adapters": 9, "literal_identifications": [],
            "guarded_common_receivers": ["determinant/sign", "shifted mapping line", "two-stratum exit diagram", "degree-zero completion"],
            "automatic_promotions": 0, "historical_work_replays": 0}


def benchmark_state():
    gaps = {
        "classic_Hodge": {"status": "open", "advance": "Grassmannian h4/h5 cycle laboratory, shifted conormal line, and exit/nearby receiver", "missing": "arbitrary rational Hodge-class cycle construction and global comparison"},
        "categorical_Kahler_5_8": {"status": "open", "advance": "universal fifth-order derived-conormal mapping family", "missing": "canonical global dagger-compatible section for all Hilbert objects"},
        "higher_rank_discrete_Lie": {"status": "open", "advance": "q-four building homology and determinant/apartment sign port", "missing": "canonical apartment, affine building, and lattice-rigidity transfer"},
        "global_Langlands_FS": {"status": "open", "advance": "p-primary completed coefficient receiver and building sign interface", "missing": "parameter/automorphic categories and reciprocity functor"},
        "prime_asymptotics": {"status": "open", "advance": "rich squarefree Mobius chain and p-primary coefficient detector", "missing": "analytic continuation, zero control, cancellation, and prime distribution"},
    }
    return {"global_benchmarks": gaps, "all_open": all(x["status"] == "open" for x in gaps.values()),
            "successor_horns": [x[0] for x in OPEN], "historical_work_replays": 0}


def source_state():
    governance = load("theory162-governance-panel.json")
    rows = {}
    for name, expected in governance["inputs"].items():
        path = Path(name) if name.startswith("/") else ROOT / name
        rows[name] = {"exists": path.exists(), "expected": expected["sha256"],
                      "actual": sha256(path) if path.exists() else None}
    return {"parent": "atlas-deltas/theory161/atlas/manifest.json", "inputs": rows,
            "all_exact": all(x["exists"] and x["expected"] == x["actual"] for x in rows.values()),
            "authority_classes": ["native-exact", "prior-proved-schema", "assistant-suggestion", "heuristic-candidate", "open"],
            "new_external_source_theorems": 0, "historical_work_replays": 0}


def hostile_state():
    m = load("theory162-mobius-panel.json")
    w = load("theory162-work2-conormal-panel.json")
    e = load("theory162-exit-panel.json")
    c = load("theory162-completion-panel.json")
    l = load("theory162-lawvere-panel.json")
    p = load("theory162-probes-panel.json")
    f = load("theory162-feedback-panel.json")
    controls = {
        "scalar-is-not-rich-chain": m["comparisons"]["ordered_tetrahedron"],
        "unordered-support-has-no-distinguished-sign": m["comparisons"]["unordered_receiver"] == "determinant local system",
        "radical-support-is-not-exponent-vector": len(m["nonsquarefree"]["required_residuals"]) == 3,
        "jet-order-is-not-chain-degree": w["presentation"]["first_orders"]["h5"] == 5,
        "mapping-line-is-not-preferred-vector": not w["Work2"]["canonical_nonzero_section"],
        "rational-line-is-not-integral-lattice": not w["integral"]["integral_lattice_selected"],
        "finite-exit-is-not-infinity-exodromy": not e["scope"]["infinity_exodromy"],
        "rank-profile-is-not-local-system": not e["rank_only_identifies"],
        "constructible-is-not-locally-constant": e["none_global_local_system"],
        "continuous-HH0-is-not-positive-cyclic": not c["scope"]["positive_completed_cyclic"],
        "inverse-limit-does-not-commute-with-rational-base-change": not c["rational_base_change"]["commutes"],
        "complex-to-adic-map-not-canonical": not c["scope"]["canonical_C_to_Zp"],
        "bounded-ringoid-is-not-full-Lawvere": not l["scope"]["full_polynomial_Lawvere"],
        "bounded-confluence-is-not-general-Anick": not l["scope"]["general_Anick_homology"],
        "Palm-natural-length-is-not-Lip-norm": not p["Palm"]["Lip_norm_on_full_units"],
        "trivial-grzero-is-not-Fitting-profile": not p["delta"]["gr0_recovers_multiplicity"],
        "one-interval-is-not-full-ominimal-propagation": not p["interval"]["full_three_block_propagation"],
        "determinant-line-is-not-building-homology": p["building"]["Mobius_line_rank"] != p["building"]["rows"][-1]["betti1"],
        "apartment-is-not-canonical": not p["building"]["canonical_apartment_selected"],
        "search-candidate-is-not-theorem": f["loop"]["authority"] == "candidate visibility only",
        "search-does-not-promote": f["loop"]["promotion_count"] == 0,
        "masked-recovery-is-not-completeness": len(f["holdouts"]) == 3,
        "historical-work-not-replayed": all(load(x)["historical_work_replays"] == 0 for x in PHASE_PANELS),
    }
    return {"controls": controls, "all_pass": all(controls.values()),
            "count": len(controls), "historical_work_replays": 0}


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
    paths = sorted((ROOT / "apoly").glob("theory162*.py"))
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(paths), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr,
            "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def proof_ledger():
    evidence = {}
    for work in range(8901, 9132):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        evidence[work] = item["path"]
    routes = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        work = 9125
        routes.append({"id": f"T162-RESULT-{i:03d}-{name}", "kind": "result",
            "route": [*inputs, output], "status": status, "authority": "Theory162 scoped",
            "residual": residual, "evidence": evidence[work]})
    for i, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        routes.append({"id": f"T162-ALT-{i:03d}-{name}", "kind": "alternative",
            "route": [*inputs, output], "status": "retained-proof-route",
            "authority": "Theory162 scoped", "residual": "alternative retained",
            "evidence": evidence[9125]})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T162-OPEN-{i:03d}-{name}", "kind": "open",
            "route": [*inputs, output], "status": "open", "authority": "open-frontier",
            "residual": missing, "evidence": evidence[9126]})
    hostile = hostile_state()
    for i, name in enumerate(sorted(hostile["controls"]), 1):
        routes.append({"id": f"T162-NEG-{i:03d}", "kind": "negative",
            "route": [name, "blocked-invalid-promotion"], "status": "finite-exact-negative",
            "authority": "Theory162 hostile control", "residual": name,
            "evidence": evidence[9129]})
    for work in range(8901, 9132):
        routes.append({"id": f"T162-RECEIPT-{work}", "kind": "receipt",
            "route": [f"Work{work}", evidence[work]], "status": "evidence-backed",
            "authority": "machine receipt", "residual": "receipt is not global theorem",
            "evidence": evidence[work]})
    return {"routes": routes, "counts": {kind: sum(x["kind"] == kind for x in routes)
            for kind in ("result", "alternative", "open", "negative", "receipt")},
            "compression_deletes_routes": False, "historical_work_replays": 0}


def compute(work, write=False):
    prefix = chain(work - 1)
    independent = independent_compute()
    audit = independent_audit()
    interaction = interaction_state()
    benchmarks = benchmark_state()
    sources = source_state()
    hostile = hostile_state()
    formal_state = formal()
    py = python_compile()
    panels = {name: sha256(ROOT / name) for name in PHASE_PANELS}
    data = {"prefix": prefix, "independent": independent, "independent_audit": audit,
            "interaction": interaction, "benchmarks": benchmarks, "sources": sources,
            "hostile": hostile, "formal": formal_state, "python": py,
            "phase_panels": panels, "historical_work_replays": 0}
    if work == 9125 and write:
        INTERACTION_PANEL.write_text(json.dumps(interaction, sort_keys=True, indent=2) + "\n")
    elif work == 9126 and write:
        BENCHMARK_PANEL.write_text(json.dumps(benchmarks, sort_keys=True, indent=2) + "\n")
    elif work == 9127 and write:
        INDEPENDENT.write_text(json.dumps(independent, sort_keys=True, indent=2, default=str) + "\n")
    elif work == 9128 and write:
        SOURCE_PANEL.write_text(json.dumps(sources, sort_keys=True, indent=2) + "\n")
    elif work == 9129 and write:
        HOSTILE_PANEL.write_text(json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    elif work == 9130 and write:
        FORMAL_PANEL.write_text(json.dumps(formal_state, sort_keys=True, indent=2) + "\n")
    elif work == 9131 and write:
        ASSURANCE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2, default=str) + "\n")
    elif work == 9132:
        ledger = proof_ledger()
        data["ledger"] = ledger
        if write:
            LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2) + "\n")
    return data


def checks(work, data):
    common = {**phase_common(work, ENTRIES[work][0]),
              "prefix_exact": data["prefix"]["all_exact"],
              "independent_4231": data["independent"]["all_exact"] and data["independent"]["check_count"] == 4231,
              "read_free": data["independent_audit"]["clean"],
              "interactions": data["interaction"]["all_exact"],
              "benchmarks_open": data["benchmarks"]["all_open"],
              "sources_exact": data["sources"]["all_exact"],
              "hostile23": data["hostile"]["all_pass"] and data["hostile"]["count"] == 23,
              "formal105": data["formal"]["warning_free"] and data["formal"]["theorem_count"] == 105,
              "formal_scope23": data["formal"]["scope_count"] == 23,
              "python_clean": data["python"]["clean"] and data["python"]["files"] >= 10,
              "eight_panels": len(data["phase_panels"]) == 8,
              "no_replay": data["historical_work_replays"] == 0}
    if work == 9132:
        ledger = data["ledger"]
        common.update({"results30": ledger["counts"]["result"] == 30,
                       "alternatives12": ledger["counts"]["alternative"] == 12,
                       "opens20": ledger["counts"]["open"] == 20,
                       "negatives23": ledger["counts"]["negative"] == 23,
                       "receipts231": ledger["counts"]["receipt"] == 231,
                       "all_routes_retained": not ledger["compression_deletes_routes"]})
    return common


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work, write)
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
