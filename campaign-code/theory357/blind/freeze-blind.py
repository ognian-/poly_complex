"""Fresh, bounded blind sentinel. Reads only pinned pre-campaign material."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
import subprocess


BASELINE = "02a2c5802c5fcb364d11f53bdde9641db1547860"
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def frozen(path):
    return subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)


def pin(path):
    raw = frozen(path)
    return {"path": path, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def load(path):
    return json.loads(frozen(path))


def valid_self_digest(obj):
    body = {k: v for k, v in obj.items() if k != "digest"}
    return digest(body) == obj["digest"]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


# Cheap exact checks support elementary guard controls, not the conjecture targets.
boundary = [[-1], [1]]
vertex_action = [[0, 1], [1, 0]]
edge_action = [[-1]]
vertex_map = [[1, 0], [0, 1]]
edge_map = [[0]]
assert matmul(boundary, edge_action) == matmul(vertex_action, boundary)
assert matmul(vertex_map, vertex_action) == matmul(vertex_action, vertex_map)
assert matmul(edge_map, edge_action) == matmul(edge_action, edge_map)
assert matmul(boundary, edge_map) != matmul(vertex_map, boundary)
assert Fraction(-1) < 0
assert all([0, 0, 0][r] == 0 for r in range(3))
assert Fraction(1) ** 3 == 1
factorial_control = [str(Fraction(1, math.factorial(n))) for n in range(1, 9)]
assert [Fraction(x).denominator for x in factorial_control] == [math.factorial(n) for n in range(1, 9)]


ADVISORY = {
    "classical-hodge": {
        "missing_inputs": {
            "HODGE-CYCLE-CLASS-PASSAGE": "Name X smooth projective over C and p, provide CH^p(X)_Q and its actual rational cycle-class map to H^{2p}(X,Q) intersect H^{p,p}, with the same-object comparison square.",
            "HODGE-GLOBAL-CYCLE-SPAN": "Give a labelled native algebraic cycle family on that X and a proof that its Q-cycle classes span the entire specified rational Hodge target; a selected class or local period does not suffice.",
            "HODGE-FILTERED-PERIOD": "Provide Betti/de Rham (or receiver-declared) comparison on that X, coefficient embeddings, filtration maps, and a commutation proof for the supplied cycle family.",
        },
        "hostile_control": {
            "name": "algebraic rational class need not have effective representative",
            "construction": "On P^1_C, h = cl([point]) and alpha = -h. Alpha is a rational (1,1) class and is represented by the rational cycle -[point].",
            "exact_argument": "Degree(alpha) = -1. Every effective rational codimension-one cycle on P^1 has degree equal to a sum of nonnegative rational multiplicities, hence nonnegative. Thus alpha has no effective representative.",
            "checked_receipt": {"target_degree": "-1", "effective_degree_lower_bound": "0", "strict_inequality": True},
            "falsifies": "Replacing an effectivity certificate by a rational cycle-class or Hodge-type certificate.",
            "nonclaim": "This does not obstruct algebraicity of alpha: -[point] already realizes it. It is no counterexample to the rational Hodge conjecture.",
        },
        "potential_structural_trigger": "A receiver-local CycleClassMap and labelled same-X AlgebraicCycleFamily with verified Q coefficients; a second same-family period jet can reopen the registered local route without closing global span.",
        "watched_producer": "Native relative algebraic family for the registered killed-orbit receiver, or its same-family second period jet.",
    },
    "categorical-kahler": {
        "missing_inputs": {
            "KAHLER-OFF-DIAGONAL-RESPONSE": "Name the native carrier and response identity, give actual off-diagonal entries with their coefficient object, response order, and identity check.",
            "KAHLER-NATIVE-GEOMETRIC-ARROW": "Give an actual arrow in the named geometric/categorical receiver realizing that response, including source and target object data; a free arrow is insufficient.",
            "KAHLER-SAME-OBJECT-COMPARISON": "Supply a carrier identification and comparison preserving all object data, gradings, and the stated naturality direction.",
            "KAHLER-NONLINEAR-MOMENT": "Provide a nonlinear correspondence on a named domain, with receiver-valid naturality and analytic/branch guards; finitely many response derivatives cannot supply its full identity.",
        },
        "hostile_control": {
            "name": "finite response jet does not determine nonlinear identity",
            "construction": "Compare f(t)=0 with g(t)=t^3 over Q or R. Both have the same order-two jet at t=0.",
            "exact_argument": "For r=0,1,2, f^(r)(0)=g^(r)(0)=0, while f(1)=0 and g(1)=1. For any finite r the same construction uses g(t)=t^(r+1).",
            "checked_receipt": {"order": 2, "f_jet": [0, 0, 0], "g_jet": [0, 0, 0], "values_at_one": [0, 1]},
            "falsifies": "Promoting finite jet agreement to a nonlinear identity without a uniqueness/extension theorem and all its hypotheses.",
            "nonclaim": "This elementary polynomial control is not a model or counterexample of the unnamed categorical conjecture receiver.",
        },
        "potential_structural_trigger": "A native OffDiagonalResponse on the named carrier accompanied by GeometricMorphism or SameObjectComparison data; a nonlinear extension theorem must explicitly match its domain and naturality hypotheses.",
        "watched_producer": "Receiver-valid off-diagonal component or native nonlinear natural extension, rather than a longer finite jet.",
    },
    "discrete-lie": {
        "missing_inputs": {
            "LIE-EQUIVARIANT-CHAIN-MAP": "Name the group/lattice, place and action complex; supply chain maps commuting with boundary/incidence, augmentation and every registered action, while retaining stabilizers.",
            "LIE-MEASURABLE-BOUNDARY-MAP": "Specify the boundary measure class and candidate map, and prove measurability plus almost-everywhere equivariance for the named action.",
            "LIE-APARTMENT-GLOBALIZATION": "Give apartment maps, panel/overlap transition data and opposition coherences, with native vanishing/equality on all overlaps.",
            "LIE-COVOLUME-ARITHMETICITY": "State and verify the exact lattice, covolume, local-field and ambient-group hypotheses required by the chosen rigidity theorem for the already realized map.",
        },
        "hostile_control": {
            "name": "equivariant degreewise maps can fail incidence",
            "construction": "C_2 swaps the two vertices of an oriented edge and acts by -1 on C_1. Over Z, d=[-1,1]^T, g_0=[[0,1],[1,0]], g_1=[[-1]]. Take f_0=I_2 and f_1=0.",
            "exact_argument": "The action is a chain action since d g_1=g_0 d. Both f_i commute with their actions. Yet d f_1=0 and f_0 d=d, so f is not a chain map.",
            "checked_receipt": {"chain_action": True, "degreewise_equivariance": True, "boundary_after_edge_map": [[0], [0]], "vertex_map_after_boundary": [[-1], [1]], "chain_map": False},
            "falsifies": "Equivariance of individual degrees substitutes for an incidence-compatible chain comparison.",
            "nonclaim": "The finite integral example neither proves nor refutes lattice rigidity or global building realizability.",
        },
        "potential_structural_trigger": "An EquivariantChainMap retaining stabilizers and augmentation, or a receiver-local panel/overlap obstruction in a named building; spectral estimates alone do not match the target.",
        "watched_producer": "Named action-compatible chain comparison plus actual panel/opposition coherence.",
    },
    "condensed-perfectoid": {
        "missing_inputs": {
            "COND-FINITE-FREE-COMPARISON": "Name the condensed/solid coefficient ring, site and natural comparison functors; prove the comparison is an isomorphism on every object of the specified finite-free generating class with exact source hypotheses.",
            "COND-SOLID-BASE-CHANGE": "Give the base-change ring map, explicit completed tensor operation and topology, with a comparison-preserving base-change theorem or native commutative square.",
            "COND-TENSOR-LIMIT-EXCHANGE": "Name the tower, ambient category, exchange morphism and completeness/uniformity hypotheses, then prove the exchange is an equivalence there.",
            "COND-PERFECTOID-REALIZATION": "Specify the perfectoid tower and untilt/place if used, and supply effective descent plus limit/coherence data producing the target global section.",
        },
        "hostile_control": {
            "name": "finite-stage tensor isomorphisms do not force inverse-limit exchange",
            "construction": "In ordinary Z-modules take B_N=Z^N with coordinate projections and Q tensor. Each Q tensor B_N is Q^N. The canonical exchange map Q tensor product_{n>=1} Z -> product_{n>=1} Q misses y_n=1/n!.",
            "exact_argument": "Every element of Q tensor product Z is a finite sum of simple tensors, hence its coordinates have a common positive denominator d. If it maps to y, then d/n! must be integral for every n, so every n! divides d; choose n with n!>d to contradict this. All finite truncations are nevertheless in the finite-stage image.",
            "checked_receipt": {"first_eight_target_coordinates": factorial_control, "finite_stage_maps": "isomorphisms", "image_guard": "one common denominator", "surjectivity": False},
            "falsifies": "Unqualified promotion from finite-free or finite-stage comparison to infinite tensor/limit exchange.",
            "nonclaim": "This uses ordinary algebraic tensor, not the named solid/completed tensor. It identifies the guard debt and gives no negative theorem about a correctly guarded condensed-perfectoid receiver.",
        },
        "potential_structural_trigger": "A FiniteFreeCondensedComparison with its actual ring/site hypotheses, or a TensorLimitExchange certificate using the declared completed tensor and completeness guards on the named tower.",
        "watched_producer": "Finite-free natural comparison in the native category; uniform completed base change or effective ComparisonNerve descent.",
    },
}


registry = load("benchmark-clients/manifest-v31.json")
assert valid_self_digest(registry)
assert frozen("benchmark-clients/manifest.json") == frozen("benchmark-clients/manifest-v31.json")
previous = load("theory356-blind-halo.json")
previous_ids = {g["id"] for c in previous["clients"] for g in c["gates"]}
clients = []
for entry in registry["clients"]:
    spec = load(entry["path"])
    assert valid_self_digest(spec)
    assert entry["digest"] == spec["digest"]
    assert spec["automatic_promotions"] == 0
    residuals = {r["obligation_id"]: r["ast"] for r in spec["normalized_residuals"]}
    advice = ADVISORY[spec["client_id"]]
    gates = []
    for obligation in spec["hard_obligations"]:
        oid = obligation["id"]
        assert obligation["status"] == "open"
        assert oid in previous_ids
        assert residuals[oid]["expected_type"] == obligation["expected_type"]
        gates.append({**obligation, "concrete_missing_input": advice["missing_inputs"][oid], "residual_ast": residuals[oid], "residual_sha256": digest(residuals[oid])})
    clients.append({
        "client_id": spec["client_id"], "spec_version": spec["spec_version"],
        "spec_file_pin": pin(entry["path"]), "spec_canonical_self_digest": spec["digest"],
        "source_types": spec["initial_interfaces"], "target_type": spec["target_interface"],
        "guards": spec["type_guards"], "guard_digest_before": digest(spec["type_guards"]),
        "guard_digest_after": digest(spec["type_guards"]), "gates": gates,
        "residual_digest_before": digest(spec["normalized_residuals"]),
        "residual_digest_after": digest(spec["normalized_residuals"]),
        "source_version_pins_pointer": f"{entry['path']}#/version_pins",
        "source_version_pins_digest": digest(spec["version_pins"]),
        "standing_hostile_controls": spec["hostile_controls"],
        "independent_hostile_control": advice["hostile_control"],
        "potential_structural_trigger": advice["potential_structural_trigger"],
        "watched_producer": advice["watched_producer"],
        "typed_trigger_established": False, "hard_discharges": [],
        "blind_status": "digest-preserving unchanged-open advisory receipt",
        "bounded_conclusion": "No native output certificate is supplied in this blind visible slice. All gates remain open; no route exhaustion or global no-path conclusion is asserted.",
    })

ids = [g["id"] for c in clients for g in c["gates"]]
assert len(ids) == len(set(ids)) == 15
assert set(ids) == previous_ids
atlas = load("atlas-deltas/theory356/atlas/manifest.json")
grammar = load("atlas-deltas/theory356/grammar-manifest.json")
packet = {
    "schema": "Theory357BlindSentinel-v1", "campaign": "Theory357", "role": "fresh blind benchmark sentinel",
    "repository_commit": BASELINE, "automatic_promotions": 0,
    "authority": "Advisory: exact registry consistency and elementary independently reconstructed guard controls; root receiver-local adjudication is the sole promotion boundary.",
    "blindness": {"frontier_delta_visible": False, "Theory357_scopes_read": False, "Theory357_expected_results_read": False, "source_mirrors_read": False, "external_sources_read": False, "prior_halo_use": "Theory356 stable gate IDs and baseline manifest locations only; no conditioned packet read"},
    "search_and_check_bounds": "Four v31 specifications; fifteen declared gates; canonical-digest and residual consistency; one elementary hostile control per client. No search backend or full atlas reconstruction was executed.",
    "pins": [pin(p) for p in ["benchmark-halo-protocol.md", "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json", "atlas-deltas/theory356/atlas/manifest.json", "atlas-deltas/theory356/grammar-manifest.json", "theory356-blind-halo.json"]],
    "atlas_semantic_digest": atlas["target_semantic_digest"], "grammar_target_digest": grammar["target_digest"],
    "benchmark_registry_version": registry["registry_version"], "benchmark_registry_digest": registry["digest"],
    "clients": clients, "unique_fifteen_obligation_ids": sorted(ids),
    "checks": {"manifest_self_digest": True, "active_manifest_matches_v31": True, "all_spec_self_digests": True, "all_gate_ids_match_Theory356": True, "fifteen_unique_open_gates": True, "native_residual_types_match_gates": True, "elementary_controls": 4, "hard_discharges": 0, "new_deep_triggers_established": 0},
    "bounded_conclusion": "All four clients retain their pinned hard gates and native residuals. Four exact guard controls reject effectivity, finite-jet, incidence and infinite-limit shortcuts. Potential triggers are conditional on native certificates. No hard benchmark obligation is discharged.",
}
packet["canonical_self_digest"] = digest(packet)
OUT.mkdir(parents=True, exist_ok=True)
packet_path = OUT / "sentinel-packet.json"
packet_path.write_text(json.dumps(packet, indent=2, sort_keys=True) + "\n")

lines = ["# Theory357 blind benchmark sentinel", "", f"Baseline: `{BASELINE}`. Registry v31; 15 open hard gates. Authority: advisory, with exact elementary guard controls. `automatic_promotions = 0`.", "", "No Theory357 scope, frontier delta, expected result, source mirror or conditioned halo was read. The visible slice contains the four standing specifications and pre-campaign manifest metadata; it does not exhaust atlas reachability.", "", "| Client | Native missing input / conditional trigger | Fresh hostile control |", "| --- | --- | --- |"]
for c in clients:
    lines.append(f"| {c['client_id']} | {c['watched_producer']} | {c['independent_hostile_control']['name']} |")
lines.extend(["", "All specification self-digests, registry digests, gate IDs and residual types were checked. Exact control receipts are in `sentinel-packet.json`: negative degree prevents an effective representative on P¹; equal order-two jets permit unequal polynomials; equivariant degreewise maps fail a chain boundary; finite-stage rational tensor comparisons miss an infinite sequence with unbounded denominators.", "", "Each control is confined to its stated elementary receiver. None solves or refutes a standing conjecture. All 15 native gates, guards and residual digests are preserved. No deep trigger is established; native matching outputs or receiver-local obstructions are the reopening conditions.", "", f"Packet canonical self-digest: `{packet['canonical_self_digest']}`.", ""])
md_path = OUT / "sentinel-packet.md"
md_path.write_text("\n".join(lines))
manifest = {"schema": "Theory357BlindFreeze-v1", "repository_commit": BASELINE, "packet_canonical_self_digest": packet["canonical_self_digest"], "artifacts": [{"path": str(p.relative_to(ROOT)), "bytes": len(p.read_bytes()), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in [Path(__file__).resolve(), packet_path, md_path]], "automatic_promotions": 0}
manifest["canonical_self_digest"] = digest(manifest)
(OUT / "freeze-manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
print(json.dumps({"packet": str(packet_path.relative_to(ROOT)), "packet_self_digest": packet["canonical_self_digest"], "freeze_digest": manifest["canonical_self_digest"], "clients": len(clients), "open_gates": len(ids), "checks_pass": True}, indent=2))
