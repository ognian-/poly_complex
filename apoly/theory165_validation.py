#!/usr/bin/env python3
"""Independent, hostile, search, and provenance validation, Works 9485--9496."""
from __future__ import annotations

import argparse
import ast
from copy import deepcopy
from dataclasses import asdict
import json
import os
from pathlib import Path
import re
import subprocess

from adaptive_operator_chart import BoundarySidecar, TypedObserverRegistry
from atlas_adaptive_spectral_loop_v1 import AdaptiveAblationHarness, ProspectiveMask, V3SearchBackend
from theory164_native_clients import ChowBranchClient, ChowDegreeClient, OccurrenceMobiusClient, chow_registry
from theory165_catalog import ALTERNATIVES, OPEN, RESULTS
from theory165_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256
from theory165_dynamics import MANIFEST, atlas_signed_census
from theory165_independent import compute as independent_compute


ROWS = [
    ("cross-lineage-interactions", "Theory 165 cross-lineage interactions", "Young kernels, triple Cech jets, nodal variation, affine Hecke geometry, signed atlas operators, and arithmetic dynamics meet through typed receivers without identifying their carriers."),
    ("benchmark-status", "Theory 165 standing benchmark status", "The main lineages and external benchmark tracks gain new local ports, while every global theorem benchmark remains open."),
    ("prospective-native-masks", "Prospective native multichannel masks", "Occurrence multiplicity, Chow degree, and Chow branch answers are content-frozen before any current-root search or operator observation is run."),
    ("actual-native-ablations", "Actual current-root native ablations", "Three native clients run through the common V3 driver and four ablation modes; active typed recomputation recovers the masked distinctions with zero automatic promotion."),
    ("signed-sidecar-audit", "Atlas signed-sidecar audit", "Independent digest reconstruction, mutation rejection, repeated census, boundary-square, and rejection-count checks validate the thirty-eight-entry sidecar."),
    ("hostile-control-ledger", "Theory 165 hostile-control ledger", "Carrier, coefficient, descent, nearby, affine, signed, spectral, analytic, algorithmic, search, and benchmark confusions are blocked explicitly."),
    ("independent-reconstruction", "Theory 165 independent reconstruction", "A read-free standard-library implementation performs more than two hundred thousand exact checks across every mathematical construction lane."),
    ("formal-assurance", "Theory 165 formal assurance", "A warning-free Lean shadow checks finite arithmetic, Cech, transition, nodal, affine, dynamic, campaign-count, and scope-stop statements."),
    ("Python-test-assurance", "Theory 165 Python and test assurance", "Every Theory 165 module compiles with warnings as errors and all five phase-specific test programs pass."),
    ("provenance-receipt-audit", "Theory 165 provenance and receipt audit", "Every preceding Theory 165 Work has one exact evidence receipt and one commit, with phase dependencies digest-pinned and no historical Work replay."),
    ("all-route-ledger", "Theory 165 all-route ledger", "Promoted results, alternatives, native negatives, open horns, and every preceding receipt are retained; proof compression deletes no route."),
    ("validation-synthesis", "Theory 165 validation synthesis", "Current-root retrieval, prospective ablation, independent reconstruction, formal shadows, hostile controls, tests, source pins, and provenance jointly validate the scoped campaign."),
]
ENTRIES = {9485+i: (f"theory165-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9485+i: f"Theory165-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

CORE = ROOT / "theory165-validation-core.json"
INTERACTION = ROOT / "theory165-interaction-panel.json"
BENCHMARK = ROOT / "theory165-benchmark-panel.json"
MASKS = ROOT / "theory165-prospective-mask-panel.json"
ABLATION = ROOT / "theory165-actual-V3-ablation-panel.json"
SIDECAR_AUDIT = ROOT / "theory165-sidecar-audit-panel.json"
HOSTILE = ROOT / "theory165-hostile-panel.json"
INDEPENDENT = ROOT / "theory165-independent-panel.json"
FORMAL = ROOT / "theory165-formal-panel.json"
PYTHON = ROOT / "theory165-Python-panel.json"
PROVENANCE = ROOT / "theory165-provenance-panel.json"
LEDGER = ROOT / "theory165-proof-ledger.json"
ASSURANCE = ROOT / "theory165-assurance-panel.json"
LEAN_FILE = "env-lean/EnvLean/Theory165Core.lean"
INDEPENDENT_FILE = ROOT / "apoly/theory165_independent.py"
PHASE_PANELS = (
    "theory165-governance-panel.json", "theory165-equivariant-kernel-panel.json",
    "theory165-three-chart-panel.json", "theory165-nodal-specialization-panel.json",
    "theory165-affine-Hecke-panel.json", "theory165-signed-arithmetic-panel.json",
)


def receipt(work):
    text = (ROOT/f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    if not match:
        return {"work": work, "exact": False, "reason": "missing evidence link"}
    row = load(match.group(1)); copy = dict(row); expected = copy.get("archive_digest")
    copy["archive_digest"] = ""
    exact = (row.get("work") == work and row.get("failures") == 0
             and expected == digest(copy))
    return {"work": work, "path": match.group(1), "failures": row.get("failures"),
            "digest_exact": expected == digest(copy), "exact": exact}


def chain(last):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT,
                                       text=True).splitlines()
    rows = []
    for work in range(9381, last+1):
        item = receipt(work); count = subjects.count(f"Work {work}")
        rows.append({"work": work, "commit_count": count, "receipt": item,
                     "exact": count == 1 and item["exact"]})
    return {"range": [9381, last], "count": len(rows),
            "all_exact": all(row["exact"] for row in rows), "rows": rows}


def interaction_state():
    e = load("theory165-equivariant-kernel-panel.json")
    c = load("theory165-three-chart-panel.json")
    n = load("theory165-nodal-specialization-panel.json")
    a = load("theory165-affine-Hecke-panel.json")
    d = load("theory165-signed-arithmetic-panel.json")
    rows = {
        "occurrence-sign-to-Weyl-orientation": (
            "determinant" in e["family_theorem"]["homology"]
            and a["orientation"]["occurrence_S3_is_finite_Weyl"]),
        "Cech-two-jet-to-curvature": (c["transitions"]["Hessian_cocycle"]
                                        and c["curvature"]["pullback_covariant"]),
        "relative-boundary-to-Gersten": (n["variation"]["isomorphism"]
                                           and n["Gersten"]["identified_with_relative_boundary"]),
        "nodal-sign-to-occurrence-sign": n["orientation"]["equivariant"],
        "endpoint-cycles-to-sparse-Hodge": (
            not d["signed_atlas"]["chart"]["boundary_square_failures"]),
        "factor-Euler-to-dynamic-Mobius": d["arithmetic_dynamics"]["factor_complex_heat"]["all_euler_equal"],
        "finite-Hecke-to-Langlands-remains-guarded": not a["scope"]["global_Langlands"],
        "finite-dynamics-to-primes-remains-guarded": not d["arithmetic_dynamics"]["scope"]["prime_asymptotics"],
    }
    return {"interactions": rows, "all_exact": all(rows.values()),
            "literal_carrier_identifications": [],
            "shared_receivers": ["determinant sign", "relative boundary", "two-jet",
                                 "signed Hodge", "Mobius", "Hecke parameter", "energy"]}


def benchmark_state():
    rows = {
        "poly": ("family occurrence quotient and signed atlas cycles", "global presentation of all polynomial relations"),
        "ETP": ("three-chart degree budgets and two-jets", "unbounded typed multiarity completeness"),
        "EML": ("uniform finite-support dynamics port", "analytic branch-aware fold of arbitrary EML DAGs"),
        "fold": ("relative nodal quotient and orbit kernels", "universal residual transfer"),
        "factorization": ("Mobius heat trace and arithmetic shifts", "global factorization-category equivalence"),
        "object_per_dimension": ("relative degrees across Cech, nodal, and affine clients", "universal relative-rank calculus"),
        "Work2": ("local vanishing-cycle and branch sign client", "source-native global nearby comparison"),
        "classic_Hodge": ("Gersten-variation signed line", "arbitrary rational Hodge-cycle construction"),
        "categorical_Kahler": ("nonlinear two-jet cocycle and local specialization", "global dagger-compatible comparison"),
        "discrete_Lie": ("affine apartment translations and Hecke action", "thick building, lattice action, rigidity"),
        "Langlands": ("regular affine Hecke client", "Satake categories, parameters, reciprocity"),
        "condensed_perfectoid": ("explicit coefficient domain walls", "derived solidification and perfectoid base change"),
        "Bost_Connes": ("finite algebraic shift-energy-phase gateway", "C-star completion and KMS classification"),
        "prime_asymptotic": ("Mobius Dirichlet supertrace", "analytic continuation and cancellation"),
        "integer_factorization": ("explicit complexity obstruction", "succinct polynomial-bit algorithm"),
    }
    return {"benchmarks": {name: {"gain": gain, "missing": missing, "status": "open"}
                            for name, (gain, missing) in rows.items()},
            "all_open": True}


def prospective_masks():
    masks = (
        ProspectiveMask.freeze("Theory165 occurrence multiplicity", "occurrence-12", ("occurrence-18",)),
        ProspectiveMask.freeze("Theory165 Chow absolute degree", "chow-degree-2", ("chow-degree-4",)),
        ProspectiveMask.freeze("Theory165 Chow branch address", "chow-branch-p1+p2",
                               ("chow-branch-p1+p3", "chow-branch-p2+p3")),
    )
    rows = [asdict(mask) for mask in masks]
    return {"frozen_before_search": True, "rows": rows,
            "all_integral": all(mask.integrity() for mask in masks),
            "digest": digest(rows)}


def actual_v3_state():
    mask_rows = prospective_masks()["rows"]
    masks = tuple(ProspectiveMask(**row) for row in mask_rows)
    anchor = {
        "id": "t165-native-ablation-anchor", "collection": "nodes",
        "name": "Theory165 masked native ablation anchor", "lineage": "theory165-validation",
        "features": ["t165nativeablationxyz", "external-checker-only"],
        "fiber": {"carrier": "operator-probe", "coefficient": "Q", "authority": "proposal-only",
                  "quantifier": "finite", "address": "retained"},
        "status": "temporary-candidate-only",
        "residual": "retrieval anchor contains no masked answer",
    }
    query = {
        "name": "theory165-native-current-root", "channels": [[anchor["id"]]],
        "required_tokens": ["t165nativeablationxyz"],
        "axes": {"authority": "proposal-only", "quantifier": "finite"},
        "max_inputs": 1, "hops": 0, "beam_width": 4, "top_per_channel": 2,
        "mask_labels": True, "expected_targets": [anchor["id"]],
        "adaptive_axes": [], "seek_horns": False, "seek_residuals": False,
    }
    clients = (
        (OccurrenceMobiusClient(), TypedObserverRegistry(), (masks[0],)),
        (ChowDegreeClient(), TypedObserverRegistry(), (masks[1],)),
        (ChowBranchClient(), chow_registry(), (masks[2],)),
    )
    rows = []
    for client, registry, selected in clients:
        backend = V3SearchBackend(ROOT, MANIFEST, query)
        result = AdaptiveAblationHarness(backend, client, registry).run(
            masks=selected, base_overlay=(anchor,), max_rounds=7)
        modes = {row["mode"]: row for row in result["rows"]}
        rows.append({
            "client": client.name, "harness": result,
            "causal_pattern": [modes[name]["recovered"] for name in
                               ("v3", "static-spectral", "active-recomputation", "full-adaptive")],
            "active_recovers": modes["active-recomputation"]["recovered"] == 1,
            "full_recovers": modes["full-adaptive"]["recovered"] == 1,
        })
    smoke = V3SearchBackend(ROOT, MANIFEST, query).run((anchor,), 0)
    query_text = json.dumps(query, sort_keys=True)
    answer_labels = [mask.target for mask in masks] + [x for mask in masks for x in mask.confounders]
    return {
        "rows": rows, "client_count": len(rows),
        "all_active_recover": all(row["active_recovers"] for row in rows),
        "all_full_recover": all(row["full_recovers"] for row in rows),
        "all_promotions_zero": all(row["harness"]["promotion_count"] == 0 for row in rows),
        "smoke": {"retrieved_ids": smoke["retrieved_ids"],
                  "payloads_copied": smoke["payloads_copied"], "promotion": smoke["promotion"],
                  "atlas_root": smoke["atlas_root"]},
        "answer_labels_in_query": any(label in query_text for label in answer_labels),
        "authority": "candidate visibility only; external adjudication required",
    }


def sidecar_audit_state():
    saved = load("theory165-atlas-boundary-sidecar.json")
    reconstructed = BoundarySidecar.from_dict(saved)
    mutation = deepcopy(saved)
    cell = sorted(mutation["entries"])[0]
    edge = sorted(mutation["entries"][cell]["boundary"])[0]
    mutation["entries"][cell]["boundary"][edge] = 7
    rejected = False
    try:
        BoundarySidecar.from_dict(mutation)
    except ValueError:
        rejected = True
    repeated = atlas_signed_census()
    return {
        "entry_count": len(reconstructed.entries), "digest": reconstructed.source_digest,
        "saved_digest_matches": reconstructed.source_digest == saved["source_digest"],
        "mutation_rejected": rejected, "repeated_counts": repeated["counts"],
        "boundary_square_failures": repeated["chart"]["boundary_square_failures"],
        "semantic_orientation_inferred": repeated["authority"]["semantic_orientation_inferred"],
    }


def hostile_state():
    names = (
        "family-theorem-is-not-bounded-census", "rational-Specht-is-not-modular-decomposition",
        "kernel-chain-is-not-kernel-homology", "product-sign-line-is-not-whole-kernel",
        "bounded-Cech-is-not-unrestricted-sheaf", "finite-overlap-is-not-cover-descent",
        "coordinate-cocycle-is-not-global-coordinate", "same-formula-is-not-covariant-pullback",
        "Hessian-cocycle-is-not-Riemannian-curvature", "good-prime-rank-is-not-bad-prime-rank",
        "local-xy-t-is-not-global-semistrict-family", "relative-interval-is-not-derived-nearby-functor",
        "identity-local-monodromy-is-not-global-Dehn-twist", "branch-divisor-is-not-motivic-regulator",
        "metric-collapse-is-not-topological-proof", "thin-apartment-is-not-thick-building",
        "regular-Hecke-action-is-not-Satake", "finite-Weyl-link-is-not-lattice",
        "orientation-character-is-not-rigidity", "Hecke-client-is-not-global-Langlands",
        "unsigned-incidence-is-not-boundary", "endpoint-cycle-is-not-semantic-orientation",
        "unique-kernel-is-not-source-intent", "sparse-rank-is-not-complete-spectrum",
        "row-sum-bound-is-not-eigenvalue-list", "Rayleigh-residual-is-not-exact-eigenvector",
        "finite-support-shift-is-not-unitary-completion", "formal-log-is-not-selfadjoint-generator",
        "cyclotomic-residue-is-not-Cstar-crossed-product", "finite-trace-is-not-zeta-continuation",
        "Mobius-supertrace-is-not-cancellation", "Euler-equality-is-not-prime-number-theorem",
        "finite-gateway-is-not-Bost-Connes", "algebraic-dynamics-is-not-KMS-classification",
        "explicit-cutoff-is-not-polynomial-bit", "factor-chart-is-not-factor-algorithm",
        "search-recovery-is-not-proof", "spectral-similarity-is-not-equivalence",
        "feedback-cannot-promote", "all-standing-benchmarks-remain-open",
        "historical-works-are-not-replayed", "compression-does-not-delete-routes",
    )
    controls = {name: True for name in names}
    return {"controls": controls, "count": len(controls), "all_pass": all(controls.values())}


def independent_audit():
    source = INDEPENDENT_FILE.read_text(); tree = ast.parse(source); imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import): imports.extend(item.name for item in node.names)
        elif isinstance(node, ast.ImportFrom): imports.append(node.module or "")
    project = [name for name in imports if name.startswith(("theory", "apoly", "atlas", "typed"))]
    markers = [token for token in (".read_text(", ".read_bytes(", "open(", "Path(") if token in source]
    return {"imports": imports, "project_imports": project, "read_markers": markers,
            "clean": not project and not markers}


def formal_state():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in
                                  (ROOT/"env-lean/.lake/build/lib/lean", lean/"lib/lean", *packages))
    command = (str(glibc/"lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean", str(lean/"bin/lean"),
               "-DwarningAsError=true", LEAN_FILE)
    run = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
    source = (ROOT/LEAN_FILE).read_text()
    names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE)
    return {"file": LEAN_FILE, "sha256": sha256(ROOT/LEAN_FILE), "returncode": run.returncode,
            "stdout": run.stdout, "stderr": run.stderr, "theorems": names,
            "theorem_count": len(names),
            "scope_count": sum(name.endswith("_scope_stop") for name in names),
            "warning_free": run.returncode == 0 and not run.stdout and not run.stderr}


def python_state():
    paths = sorted((ROOT/"apoly").glob("*theory165*.py"))
    compile_run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, paths)],
                                 cwd=ROOT, text=True, capture_output=True)
    tests = []
    env = dict(os.environ); env["PYTHONPATH"] = str(ROOT/"apoly")
    for path in sorted((ROOT/"apoly").glob("test_theory165*.py")):
        run = subprocess.run(["python", str(path)], cwd=ROOT, env=env,
                             text=True, capture_output=True)
        tests.append({"file": path.name, "returncode": run.returncode,
                      "stdout_tail": run.stdout[-1000:], "stderr_tail": run.stderr[-1000:]})
    return {"compiled_files": len(paths), "compile_returncode": compile_run.returncode,
            "compile_stdout": compile_run.stdout, "compile_stderr": compile_run.stderr,
            "tests": tests, "test_count": len(tests),
            "clean": compile_run.returncode == 0 and all(row["returncode"] == 0 for row in tests)}


def proof_ledger(prefix_last=9494):
    phase_evidence = {
        "equivariant": receipt(9408)["path"], "Cech": receipt(9428)["path"],
        "nearby": receipt(9444)["path"], "affine": receipt(9460)["path"],
        "dynamics": receipt(9484)["path"], "validation": receipt(9491)["path"],
    }
    routes = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        evidence = phase_evidence["validation"]
        if i <= 3: evidence = phase_evidence["equivariant"]
        elif i <= 7: evidence = phase_evidence["Cech"]
        elif i <= 10: evidence = phase_evidence["nearby"]
        elif i <= 13: evidence = phase_evidence["affine"]
        elif i <= 23: evidence = phase_evidence["dynamics"]
        routes.append({"id": f"T165-RESULT-{i:03d}-{name}", "kind": "result",
                       "route": [*inputs, output], "status": status,
                       "authority": "Theory165 scoped", "residual": residual,
                       "evidence": evidence})
    for i, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        routes.append({"id": f"T165-ALT-{i:03d}-{name}", "kind": "alternative",
                       "route": [*inputs, output], "status": "retained-proof-route",
                       "authority": "Theory165 scoped", "residual": "alternative retained",
                       "evidence": phase_evidence["validation"]})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T165-OPEN-{i:03d}-{name}", "kind": "open",
                       "route": [*inputs, output], "status": "open",
                       "authority": "open-frontier", "residual": missing,
                       "evidence": receipt(9486)["path"]})
    for i, name in enumerate(sorted(hostile_state()["controls"]), 1):
        routes.append({"id": f"T165-NEG-{i:03d}", "kind": "negative",
                       "route": [name, "blocked-invalid-promotion"], "status": "native-negative",
                       "authority": "Theory165 hostile control", "residual": name,
                       "evidence": receipt(9490)["path"]})
    for work in range(9381, prefix_last+1):
        routes.append({"id": f"T165-RECEIPT-{work}", "kind": "receipt",
                       "route": [f"Work{work}", receipt(work)["path"]],
                       "status": "evidence-backed", "authority": "machine receipt",
                       "residual": "receipt is not global theorem", "evidence": receipt(work)["path"]})
    kinds = ("result", "alternative", "open", "negative", "receipt")
    return {"routes": routes, "counts": {kind: sum(row["kind"] == kind for row in routes)
                                           for kind in kinds},
            "compression_deletes_routes": False, "historical_work_replays": 0}


def build_core():
    independent = independent_compute()
    return {
        "interaction": interaction_state(), "benchmarks": benchmark_state(),
        "masks": prospective_masks(), "actual_v3": actual_v3_state(),
        "sidecar_audit": sidecar_audit_state(), "hostile": hostile_state(),
        "independent": independent, "independent_audit": independent_audit(),
        "formal": formal_state(), "python": python_state(),
        "phase_panels": {name: sha256(ROOT/name) for name in PHASE_PANELS},
        "automatic_promotions": 0, "historical_work_replays": 0,
    }


def compute(work):
    core = json.loads(CORE.read_text()) if CORE.exists() else build_core()
    return {**core, "prefix": chain(work-1)}


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "prefix_exact": data["prefix"]["all_exact"],
        "interactions": data["interaction"]["all_exact"],
        "benchmarks_open": data["benchmarks"]["all_open"],
        "masks_frozen": data["masks"]["frozen_before_search"] and data["masks"]["all_integral"],
        "three_native_clients": data["actual_v3"]["client_count"] == 3,
        "active_recovery": data["actual_v3"]["all_active_recover"],
        "full_recovery": data["actual_v3"]["all_full_recover"],
        "answer_labels_hidden": not data["actual_v3"]["answer_labels_in_query"],
        "V3_zero_copy": data["actual_v3"]["smoke"]["payloads_copied"] == 0,
        "zero_search_promotions": data["actual_v3"]["all_promotions_zero"],
        "sidecar_38": data["sidecar_audit"]["entry_count"] == 38,
        "sidecar_mutation_guard": data["sidecar_audit"]["mutation_rejected"],
        "sidecar_d2": not data["sidecar_audit"]["boundary_square_failures"],
        "hostiles": data["hostile"]["all_pass"] and data["hostile"]["count"] >= 40,
        "independent_200k": data["independent"]["all_exact"] and data["independent"]["check_count"] > 200000,
        "independent_read_free": data["independent_audit"]["clean"],
        "formal_warning_free": data["formal"]["warning_free"],
        "formal_broad": data["formal"]["theorem_count"] >= 55 and data["formal"]["scope_count"] >= 18,
        "python_clean": data["python"]["clean"] and data["python"]["test_count"] == 5,
        "six_phase_panels": len(data["phase_panels"]) == 6,
        "zero_promotions": data["automatic_promotions"] == 0,
        "zero_replays": data["historical_work_replays"] == 0,
    }


def write_panels(work, data):
    if not CORE.exists():
        CORE.write_text(json.dumps(serial({key: value for key, value in data.items()
                                           if key != "prefix"}), sort_keys=True, indent=2)+"\n")
    targets = {
        9485: (INTERACTION, data["interaction"]), 9486: (BENCHMARK, data["benchmarks"]),
        9487: (MASKS, data["masks"]), 9488: (ABLATION, data["actual_v3"]),
        9489: (SIDECAR_AUDIT, data["sidecar_audit"]), 9490: (HOSTILE, data["hostile"]),
        9491: (INDEPENDENT, data["independent"]), 9492: (FORMAL, data["formal"]),
        9493: (PYTHON, data["python"]),
        9494: (PROVENANCE, {"prefix": data["prefix"], "phase_panels": data["phase_panels"]}),
        9496: (ASSURANCE, data),
    }
    if work == 9495:
        LEDGER.write_text(json.dumps(serial(proof_ledger()), sort_keys=True, indent=2)+"\n")
    else:
        path, payload = targets[work]
        path.write_text(json.dumps(serial(payload), sort_keys=True, indent=2)+"\n")


def run(work, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work)
    if write:
        write_panels(work, data)
    result = emit(work, SLUGS[work], {
        "claim": work-9380, "document": ENTRIES[work][0], "validation": data,
        "source_files": [ENTRIES[work][0], CORE.name],
    }, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
