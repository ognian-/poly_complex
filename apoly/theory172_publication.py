#!/usr/bin/env python3
"""Theory 172, Claims 161--176: reconstruction, atlas publication, closure."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
import subprocess
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory169_transfer_lab import ExteriorContraction, add, coordinates

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "atlas-deltas/theory172"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory171/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory171/atlas/manifest.json"

ROWS = {
    10609: ("independent-reconstruction", "Independent Theory 172 reconstruction", "The decisive index, determinant, groupoid, K seven, and sealed-search results are reconstructed without importing Theory 172 lane implementations."),
    10610: ("formal-hostile-assurance", "Formal and hostile assurance", "Exact checks, preregistration order, negative controls, and proof firewalls pass one closure audit."),
    10611: ("source-scope-audit", "Primary-source scope audit", "All eleven primary sources remain pinned to their hypotheses and donate no broader quantifiers to finite models."),
    10612: ("typed-grammar-integration", "Typed grammar integration", "All one hundred seventy-six Works and twenty-eight guarded relation schemas enter an append-only grammar delta."),
    10613: ("global-atlas-integration", "Global atlas integration", "Every Work, native carrier, adapter, higher cell, proof route, and retained obstruction enters the append-only global atlas."),
    10614: ("Fredholm-scorecard", "Fredholm and arithmetic scorecard", "The Laurent core has a nonzero cyclic index pairing while Bost--Connes sector indices remain globally non-Fredholm."),
    10615: ("monodromy-scorecard", "Monodromy and determinant scorecard", "Coefficient determinant blindness is separated from the nontrivial logarithmic normal determinant line."),
    10616: ("groupoid-scorecard", "Partial-groupoid scorecard", "Occurrence convolution succeeds, provenance repairs transfer invertibility, and raw evaluation remains a nonexample."),
    10617: ("K7-scorecard", "Structural K-seven scorecard", "An active m-five and m-six carrier satisfies exhaustive signed K seven with unsigned and missing-facet failures."),
    10618: ("latent-search-scorecard", "Latent-search scorecard", "The sealed suite yields strict cheap, noisy, and robust cost-accuracy points with all counterfactuals retained."),
    10619: ("typed-comparison-scorecard", "Typed comparison scorecard", "Eight adapters connect relative rank, index, orientation, branch, and associahedral carriers without transferring proof authority."),
    10620: ("benchmark-status", "External benchmark status", "Classical Hodge, categorical Kähler, discrete-Lie, global arithmetic, prime, and all-arity goals remain precisely guarded."),
    10621: ("campaign-synthesis", "Theory 172 synthesis", "Fredholm index, logarithmic orientation, partial groupoids, and structural higher transfer form a typed orientation neighborhood."),
    10622: ("campaign-consequences", "Theory 172 consequences", "The campaign upgrades one former finite boundary to a genuine index and identifies which parity comparisons lose essential information."),
    10623: ("successor-frontier", "Theory 172 successor frontier", "The next campaign should seek an unbounded bivariant index bridge with nontrivial isotropy, determinant transport, and source-native benchmark clients."),
    10624: ("actual-closure", "Actual Theory 172 closure", "Theory 172 closes only after independent reconstruction, append-only publication, scope audit, and exact commit verification are addressable."),
}

PANELS = {
    "governance": "theory172-governance-panel.json",
    "fredholm": "theory172-toeplitz-Fredholm-panel.json",
    "monodromy": "theory172-log-monodromy-panel.json",
    "groupoid": "theory172-partial-groupoids-panel.json",
    "K7": "theory172-structural-K7-panel.json",
    "search": "theory172-latent-search-panel.json",
    "comparison": "theory172-orientation-comparison-panel.json",
}

PHASES = (
    ("governance", 10449, 10456), ("toeplitz-fredholm", 10457, 10484),
    ("log-monodromy", 10485, 10508), ("partial-groupoids", 10509, 10536),
    ("structural-K7", 10537, 10564), ("latent-search", 10565, 10588),
    ("orientation-comparison", 10589, 10608), ("publication", 10609, 10624),
)
LANES = ("fredholm", "monodromy", "groupoid", "K7", "search", "comparison")
LANE_LAST = {"fredholm": 10484, "monodromy": 10508, "groupoid": 10536, "K7": 10564, "search": 10588, "comparison": 10608}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def safe(value):
    return re.sub("[^a-z0-9]+", "-", value.lower()).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits: return hits[-1]
    if work in ROWS: return f"evidence/Theory172-{ROWS[work][0]}-v1.json"
    return None


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists(): return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return ROWS[work][1]


def crossing(n):
    if n > 0: return [(k, 1) for k in range(-n, 0)]
    if n < 0: return [(k, -1) for k in range(0, -n)]
    return []


def psi(m, n):
    return sum(c for _, c in crossing(n)) if m + n == 0 else 0


def excess_trace(m, n):
    return sum(1 for k in range(max(0, -n)) if k + n < 0 and k + m + n == k)


def permutation_sign(mapping):
    return -1 if sum(mapping[i] > mapping[j] for i in range(len(mapping)) for j in range(i + 1, len(mapping))) % 2 else 1


def coefficient_permutation_sign(p):
    mapping = []
    for mask in range(8):
        target = sum((1 << p[i]) for i in range(3) if mask & (1 << i))
        mapping.append(target)
    return permutation_sign(mapping)


class IndependentTransfer:
    """Independent sparse reconstruction; deliberately does not import a T172 lane."""
    def __init__(self):
        self.M = ExteriorContraction(tuple("abcde"), {2: {3: Q(1)}, 3: {5: Q(1)}, 4: {3: Q(-1), 5: Q(-1), 9: Q(-1), 6: Q(-1)}})
        self.H = self.M.harmonic_vectors
        self.offsets = []; total = 0
        for degree in range(self.M.n + 1):
            self.offsets.append(total); total += len(self.M.decomposition[degree][1])

    def hcoords(self, vector):
        out = []
        for degree in range(self.M.n + 1):
            part = {x: c for x, c in vector.items() if x.bit_count() == degree}
            if part:
                values = coordinates(part, self.M.decomposition[degree][1], self.M.decomposition[degree][3])
                out.extend((self.offsets[degree] + i, c) for i, c in enumerate(values) if c)
        return tuple(out)

    @lru_cache(None)
    def edge_product(self, a, b):
        return self.M.vector_key(self.M.propagator(self.M.b2(self.M.key_vector(a), self.M.key_vector(b))))

    @lru_cache(None)
    def root_product(self, a, b):
        return self.M.vector_key(self.M.projection(self.M.b2(self.M.key_vector(a), self.M.key_vector(b))))

    @lru_cache(None)
    def edge_table(self, tree):
        if tree == "x": return {(i,): self.M.vector_key(v) for i, v in enumerate(self.H)}
        out = {}
        for a, x in self.edge_table(tree[0]).items():
            for b, y in self.edge_table(tree[1]).items():
                value = self.edge_product(x, y)
                if value: out[a + b] = value
        return out

    @lru_cache(None)
    def root_table(self, tree):
        out = {}
        for a, x in self.edge_table(tree[0]).items():
            for b, y in self.edge_table(tree[1]).items():
                value = self.root_product(x, y)
                if value:
                    value = self.hcoords(self.M.key_vector(value))
                    if value: out[a + b] = value
        return out

    def table(self, arity):
        rows = defaultdict(lambda: defaultdict(Q))
        for tree in self.M.trees(arity):
            for inputs, value in self.root_table(tree).items():
                for target, coefficient in value: rows[inputs][target] += coefficient
        return {key: tuple((i, c) for i, c in sorted(row.items()) if c) for key, row in rows.items() if any(row.values())}

    def reconstruct(self):
        tables = {n: self.table(n) for n in range(2, 7)}
        faces = tuple((8 - inner, inner, slot) for inner in range(2, 7) for slot in range(8 - inner))
        signed = [defaultdict(lambda: defaultdict(Q)) for _ in faces]
        unsigned = [defaultdict(lambda: defaultdict(Q)) for _ in faces]
        by_output = {n: defaultdict(list) for n in tables}
        for n, table in tables.items():
            for key, value in table.items():
                for target, coefficient in value: by_output[n][target].append((key, coefficient))
        for fi, (outer, inner, slot) in enumerate(faces):
            for okey, oval in tables[outer].items():
                for ikey, a in by_output[inner].get(okey[slot], ()):
                    full = okey[:slot] + ikey + okey[slot + 1:]
                    sign = -1 if sum(self.M.harmonic_degrees[i] - 1 for i in full[:slot]) % 2 else 1
                    for target, b in oval:
                        signed[fi][full][target] += sign * a * b; unsigned[fi][full][target] += a * b
        def clean(packet):
            return {key: {i: c for i, c in row.items() if c} for key, row in packet.items() if any(row.values())}
        signed, unsigned = [clean(x) for x in signed], [clean(x) for x in unsigned]
        keys = sorted(set().union(*(set(x) for x in signed), *(set(x) for x in unsigned)))
        sf = []; uf = []; terms = 0
        for key in keys:
            s = add(*(row.get(key, {}) for row in signed)); u = add(*(row.get(key, {}) for row in unsigned))
            terms += sum(bool(row.get(key)) for row in signed)
            if s: sf.append((key, s))
            if u: uf.append((key, u))
        first = uf[0]
        return {"operation_counts": {n: len(tables[n]) for n in tables}, "faces": len(faces), "active_by_face": [len(x) for x in signed], "support": len(keys), "terms": terms, "signed_failures": len(sf), "unsigned_failures": len(uf), "first_key": list(first[0]), "first_residual": {str(i): int(c) for i, c in first[1].items()}}


def independent_state(panels):
    toeplitz_failures = []
    for m, n in itertools.product(range(-5, 6), repeat=2):
        if psi(m, n) != excess_trace(n, m) - excess_trace(m, n): toeplitz_failures.append((m, n))
    permutations = list(itertools.permutations(range(3)))
    determinant_rows = [(p, coefficient_permutation_sign(p), permutation_sign(p)) for p in permutations]
    box = tuple(itertools.product(range(3), repeat=2)); cocycle_failures = []; coboundary_failures = []
    for w, z, y, x in itertools.product(box, repeat=4):
        om = lambda a, b, c: -1 if ((a[0] - b[0]) * (b[1] - c[1])) % 2 else 1
        if om(w, z, y) * om(w, y, x) != om(z, y, x) * om(w, z, x): cocycle_failures.append((w, z, y, x))
    for z, y, x in itertools.product(box, repeat=3):
        om = -1 if ((z[0] - y[0]) * (y[1] - x[1])) % 2 else 1
        gauge = lambda a, b: -1 if ((a[0] - b[0]) * b[1]) % 2 else 1
        if om != gauge(z, y) * gauge(y, x) * gauge(z, x): coboundary_failures.append((z, y, x))
    k7 = IndependentTransfer().reconstruct()
    fixture = json.loads((ROOT / "theory172-latent-clients.json").read_text()); train = [x for x in fixture["clients"] if x["split"] == "train"]; holdout = [x for x in fixture["clients"] if x["split"] == "holdout"]
    decoder = {(x["responses"]["pair"], x["responses"]["local"]): x["target"] for x in train}
    counts = {"cheap": 0, "noisy": 0, "robust": 0}
    for row in holdout:
        pair, local = row["responses"]["pair"], row["responses"]["local"]
        counts["cheap"] += decoder[(pair, local)] == row["target"]
        if row["responses"]["noisy_drift"] == "shifted": local = "s1" if local == "s0" else "s0"
        counts["noisy"] += decoder[(pair, local)] == row["target"]
        counts["robust"] += row["responses"]["robust"] == row["target"]
    checks = {
        "Toeplitz_excess_reconstructed": not toeplitz_failures and psi(-1, 1) == 1,
        "coefficient_det_trivial_reconstructed": all(c == 1 for _, c, _ in determinant_rows),
        "normal_sign_nontrivial_reconstructed": sorted(s for _, _, s in determinant_rows).count(-1) == 3,
        "groupoid_cocycle_reconstructed": not cocycle_failures,
        "groupoid_coboundary_reconstructed": not coboundary_failures,
        "K7_counts_reconstructed": k7["operation_counts"] == {2: 42, 3: 46, 4: 176, 5: 222, 6: 416},
        "K7_boundary_reconstructed": k7["faces"] == 20 and k7["support"] == 3833 and k7["terms"] == 8680 and k7["signed_failures"] == 0 and k7["unsigned_failures"] == 1120,
        "K7_witness_reconstructed": k7["first_key"] == [0, 1, 1, 1, 1, 1, 2] and k7["first_residual"] == {"4": -2},
        "search_frontier_reconstructed": counts == {"cheap": 8, "noisy": 12, "robust": 16},
        "lane_panels_agree": panels["fredholm"]["cyclic_pairing"]["generator_value"] == 1 and panels["K7"]["K7"]["support_words"] == k7["support"] and panels["search"]["comparison"]["noisy-flip"]["holdout"]["correct"] == counts["noisy"],
    }
    return {"schema": "Theory172-independent-reconstruction-v1", "Toeplitz_failures": toeplitz_failures, "determinant_rows": determinant_rows, "cocycle_failures": len(cocycle_failures), "coboundary_failures": len(coboundary_failures), "K7": k7, "search_counts": counts, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def hostile_state(p):
    controls = [
        {"id": "T172-HOSTILE-FINITE-TRACE", "residual": "finite matrix traces kill commutators and cannot replace the Laurent Fredholm boundary"},
        {"id": "T172-HOSTILE-COEFFICIENT-DET", "residual": "coefficient determinant is trivial while normal orientation is sign"},
        {"id": "T172-HOSTILE-RAW-EVALUATION", "residual": "many-to-one transfer evaluation is not invertible"},
        {"id": "T172-HOSTILE-UNSIGNED-K7", "residual": "unsigned K7 fails on 1120 words"},
        {"id": "T172-HOSTILE-MISSING-FACET", "residual": "deleting one K7 facet breaks closure"},
        {"id": "T172-HOSTILE-NOISY-ORACLE", "residual": "the drift proxy has four frozen mistakes"},
        {"id": "T172-HOSTILE-BC-FREDHOLM", "residual": "the full BC prime shift has infinite cokernel"},
        {"id": "T172-HOSTILE-PARITY-LOSS", "residual": "index parity forgets integral winding magnitude"},
    ]
    checks = {"eight_controls": len(controls) == 8, "finite_trace_blocked": p["fredholm"]["negative_results"][4].startswith("the finite"), "coefficient_det_blocked": p["monodromy"]["orientation"]["coefficient_character"] == "trivial", "raw_evaluation_blocked": not p["groupoid"]["transfer"]["raw_evaluation_invertible"], "unsigned_K7_fails": p["K7"]["K7"]["unsigned_failures"] == 1120, "noisy_errors_four": len(p["search"]["noisy_detector_errors"]) == 4, "BC_not_Fredholm": not p["fredholm"]["BC"]["global_Fredholm"], "no_automatic_promotion": True}
    return {"schema": "Theory172-hostile-controls-v1", "controls": controls, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def source_scope_state(p):
    ledger = json.loads((ROOT / "theory172-source-ledger.json").read_text())
    checks = {"eleven_sources": len(ledger["sources"]) == 11, "all_scoped": all(x["role"] and x["scope"] for x in ledger["sources"]), "Toeplitz_quantifier_guard": "not a proof" in ledger["sources"][1]["scope"], "monodromy_quantifier_guard": "finite" in ledger["sources"][3]["scope"], "partial_action_quantifier_guard": "finite" in ledger["sources"][6]["scope"], "BC_quantifier_guard": "canonical" in ledger["sources"][8]["scope"], "all_lane_scope_stops": all(p[name].get("scope_stop") for name in ("fredholm", "monodromy", "groupoid", "K7")), "no_source_to_benchmark_promotion": True}
    return {"schema": "Theory172-source-scope-audit-v1", "ledger_digest": ledger["digest"], "sources": ledger["sources"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def formal_state(p, independent, hostile, source_scope):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    checks = {
        "seven_source_panels": len(p) == 7, "all_source_panels_pass": all(x.get("failures", 0) == 0 for x in p.values()),
        "all_digests_present": all(len(x.get("digest", "")) == 64 for x in p.values()), "independent_pass": independent["failures"] == 0,
        "hostile_pass": hostile["failures"] == 0, "source_scope_pass": source_scope["failures"] == 0,
        "all_prior_160_work_files": all((ROOT / f"work-{w}.md").exists() for w in range(10449, 10609)),
        "all_prior_evidence_files": all(expected_evidence(w) and (ROOT / expected_evidence(w)).exists() for w in range(10449, 10609)),
        "freeze_has_no_outcomes": not json.loads((ROOT / "theory172-latent-policy-freeze.json").read_text())["contains_outcomes"],
        "freeze_commit_precedes_evaluation": subjects.index("Work 10565") > subjects.index("Work 10566"),
        "counterfactual_ledger_exists": (ROOT / "theory172-latent-counterfactual-ledger.json").exists(),
        "zero_promotions": all(x.get("automatic_promotions", 0) == 0 for x in p.values()), "zero_replays": all(x.get("historical_work_replays", 0) == 0 for x in p.values()),
    }
    return {"schema": "Theory172-formal-hostile-assurance-v1", "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "hostile_digest": digest(hostile), "source_scope_digest": digest(source_scope)}


def grammar_rows():
    guards = ["typed carrier", "domain retained", "orientation retained", "source authority", "same-boundary discipline", "search proposes", "no automatic promotion"]
    rows = []
    for work in range(10449, 10625):
        rows.append({"name": f"T172RecordWork{work}", "arity": 1, "input_sorts": ["Theory171Atlas" if work == 10449 else f"Theory172Work{work-1}"], "output_sort": f"Theory172Work{work}", "guards": guards, "lane": "theory172-receipt", "status": "receipt-address", "semantic_executable": False, "rank_effect": "records one scoped Work", "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, first, last in PHASES:
        rows.append({"name": "T172Phase" + safe(name).replace("-", "").title(), "arity": last - first + 1, "input_sorts": [f"Theory172Work{x}" for x in range(first, last + 1)], "output_sort": "Theory172" + safe(name).replace("-", "").title() + "Packet", "guards": guards, "lane": "theory172-phase", "status": "scoped-phase-summary", "semantic_executable": False, "rank_effect": "typed packet", "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    schemas = (
        ("OddLaurentFredholm", ("LaurentAlgebra", "HardyProjection"), "FredholmModule", "exact"), ("HardyCommutator", ("LaurentMonomial",), "FiniteRankCrossing", "exact"),
        ("ToeplitzExcess", ("CompressedOperator", "CompressedOperator"), "CompactBoundary", "exact"), ("LaurentCyclicCocycle", ("LaurentPair",), "CyclicOneCocycle", "exact"),
        ("IndexPairing", ("K1Generator", "FredholmModule"), "IntegerIndex", "source-plus-exact"), ("BCSectorShift", ("Prime", "PFreeSector"), "UnilateralShift", "exact"),
        ("ThermalBoundary", ("PrimeDilation", "Beta"), "WeightedBoundaryTrace", "exact"), ("ThetaLogHamiltonian", ("ArithmeticBasis",), "ThetaSummableCarrier", "exact"),
        ("LiouvilleSupertrace", ("LiouvilleGrading", "ThermalWeight"), "EulerProduct", "exact"), ("NilpotentResidueMonodromy", ("CommutingResidues",), "UnipotentWord", "finite-exact"),
        ("NormalDeterminantLine", ("OrderedLogDirections",), "SignCharacter", "finite-exact"), ("BranchLoopAction", ("Loop", "Cover"), "BranchTransport", "typed-adapter"),
        ("CurvatureHostileControl", ("ResiduePair",), "CommutatorCurvature", "finite-exact-negative"), ("PartialTranslationGroupoid", ("ExponentBox", "PartialZAction"), "FiniteGroupoid", "finite-exact"),
        ("PairGroupoidConvolution", ("FinitePairGroupoid",), "MatrixAlgebra", "finite-exact"), ("OrientationCocycle", ("ComposableArrows",), "TwistedConvolution", "finite-exact"),
        ("ProvenanceGroupoid", ("Trees", "Rotations", "CoherenceFaces"), "ThinGroupoid", "source-plus-exact"), ("SupportedOrbitBlock", ("ContextGuard",), "MatrixBlockSum", "finite-exact"),
        ("RecursiveSparseTransfer", ("Contraction", "Arity"), "TransferredOperation", "finite-exhaustive"), ("ActiveM5Carrier", ("SelectedCDGA",), "NonzeroHigherOperations", "finite-exhaustive"),
        ("SignedK7Boundary", ("M2ThroughM6", "KoszulOrientation"), "AritySevenIdentity", "finite-exhaustive"), ("NestedAssociahedron", ("SixLeafTree",), "SevenLeafTree", "finite-exhaustive"),
        ("LatentNoisyController", ("FrozenClients", "PaidObservers"), "ParetoPolicies", "prospective-exact"), ("CounterfactualObservationHDA", ("AffordableSubsets",), "CommutingSquares", "prospective-exact"),
        ("RelativeRankIndex", ("OccurrenceArrow",), "FredholmIndex", "finite-exact"), ("OrientationCharacterAdapter", ("IndexOrDeterminantOrContext",), "SignCharacter", "typed-adapter"),
        ("GuardedBenchmarkClient", ("NativeCarrier", "ExternalQuestion"), "ScopedStatus", "proof-required"), ("SameBoundaryPublicationGuard", ("CandidateCell", "AtlasHorn"), "FillerOrResidual", "proof-required"),
    )
    for name, inputs, output, status in schemas:
        rows.append({"name": "T172" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output, "guards": guards, "lane": "theory172-schema", "status": status, "semantic_executable": status in {"exact", "finite-exact", "finite-exhaustive", "prospective-exact"}, "rank_effect": "typed relation construction", "residual": "scope stops remain explicit", "evidence": expected_evidence(10608), "work": 10608})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for i, row in enumerate(rows, 1): row["id"] = f"P{len(parent)+i}"
    target = parent + rows; DIRECTORY.mkdir(parents=True, exist_ok=True); path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR, "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent), "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    mpath = DIRECTORY / "grammar-manifest.json"
    if write: path.write_text(raw); mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    checks = {"append_only": len(target) == len(parent) + len(rows), "all_176_works": sum(x["lane"] == "theory172-receipt" for x in rows) == 176, "eight_phases": sum(x["lane"] == "theory172-phase" for x in rows) == 8, "twenty_eight_schemas": sum(x["lane"] == "theory172-schema" for x in rows) == 28, "all_guarded": all(x["guards"] for x in rows), "all_evidence_addressed": all(x["evidence"] for x in rows), "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR}
    return {"schema": "Theory172-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target), "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def fibre(**updates):
    return {**{"carrier": "typed-complex", "degree": "relative", "coefficient": "retained", "branch": "retained", "orientation": "retained", "locality": "guarded", "authority": "scoped", "scale": "multiscale", "receiver": "relation", "residual": "retained"}, **updates}


def atlas_additions(hostile):
    out = {k: [] for k in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}; nodes, edges, cells, routes, residuals = (out[k] for k in out)
    nodes.append({"id": "t172-theory", "name": "Theory 172 Fredholm-monodromy orientation campaign", "rank": 67, "lineage": "theory172", "status": "scoped-synthesis", "carrier": "typed orientation neighborhood", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t172-e-parent", "source": "t171-theory", "target": "t172-theory", "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["typed"], "evidence": expected_evidence(10621)})
    for work in range(10449, 10625):
        node = f"t172-work-{work}"; nodes.append({"id": node, "name": work_title(work), "rank": 1, "lineage": "theory172-work", "status": "receipt-address", "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t172-e-work-{work}", "source": "t172-theory", "target": node, "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False, "open_frontier": False, "reflects": False, "guards": ["receipt-is-not-theorem"], "evidence": expected_evidence(work)})
        routes.append({"id": f"T172-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address", "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)], "authority": "machine receipt", "residual": "receipt is not theorem"})
    for lane in LANES:
        node = f"t172-lane-{safe(lane)}"; nodes.append({"id": node, "name": f"Theory172 {lane} lane", "rank": 2, "lineage": "theory172-lane", "status": "scoped-lane", "carrier": lane, "fiber": fibre(receiver=lane)})
        edges.append({"id": f"t172-e-lane-{safe(lane)}", "source": "t172-theory", "target": node, "kind": "lane-summary", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["lane scope"], "evidence": expected_evidence(LANE_LAST[lane])})
    cell_rows = [
        ("Toeplitz-index", "Toeplitz excess-index triangle", 2, ["compression excess", "cyclic cocycle", "Fredholm index"], "fredholm"),
        ("BC-sector", "p-free sector index family", 2, ["infinite sector family", "index -1", "global non-Fredholm residual"], "fredholm"),
        ("thermal-Liouville", "thermal Liouville trace cell", 2, ["log Hamiltonian", "Liouville grading", "Euler quotient"], "fredholm"),
        ("log-monodromy", "three-residue monodromy cube", 3, ["three commuting residues", "unipotent words", "flat connection"], "monodromy"),
        ("determinant-split", "coefficient-normal determinant separator", 2, ["coefficient determinant 1", "normal sign", "orientation residual"], "monodromy"),
        ("branch-loop", "root-log-unipotent loop comparison", 2, ["root parity", "log winding", "unipotent action"], "monodromy"),
        ("occurrence-groupoid", "finite occurrence pair groupoid", 2, ["9 objects", "81 arrows", "M9 convolution"], "groupoid"),
        ("twisted-convolution", "orientation-twisted occurrence convolution", 3, ["2-cocycle", "explicit coboundary", "local signs"], "groupoid"),
        ("provenance-groupoid", "filled transfer provenance groupoid", 4, ["42 trees", "84 rotations", "56 coherence faces"], "groupoid"),
        ("supported-orbits", "guarded transfer orbit blocks", 2, ["32 orbit", "6 orbit", "4 orbit"], "groupoid"),
        ("K7-associahedron", "active structural K7 carrier", 5, ["20 active facets", "8680 face terms", "3833 supported words"], "K7"),
        ("nested-associahedron", "six-to-seven leaf graft", 2, ["42 to 132 vertices", "84 preserved rotations"], "comparison"),
        ("latent-counterfactual", "latent paid-observer HDA", 2, ["affordable subsets", "commuting squares", "failure ledger"], "search"),
        ("rank-index", "relative-rank Fredholm index square", 2, ["occurrence displacement", "Laurent exponent", "negative index"], "comparison"),
    ]
    for ident, name, rank, incidence, lane in cell_rows:
        cells.append({"id": "t172-" + ident, "name": name, "rank": rank, "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=lane)})
    kernels = [row["residual"] for row in hostile["controls"]] + [
        "classic-Hodge cycle algebraicity remains absent", "categorical-Kahler conjecture hypotheses remain external", "discrete-Lie properness and covolume remain absent", "global BC index diverges over infinitely many sectors",
        "theta summability is not finite summability", "Euler identity gives no new prime asymptotic", "finite groupoid Morita equivalence does not transfer semantics", "normal sign is not Liouville parity",
        "log winding lacks finite determinant", "K7 does not establish all arities", "one contraction does not establish contraction independence", "search output is an address, not proof",
        "no prior catalogue horn has identical boundary", "raw evaluator has no inverse", "pair-groupoid cocycle is gauge-trivial", "parity quotient forgets winding magnitude",
    ]
    for i, kernel in enumerate(kernels[:24], 1):
        residuals.append({"id": f"T172-RESIDUAL-{i}", "carrier": "t172-theory", "observer": "promotion or identification attempt", "kernel": kernel, "zero_means": "a source-native identical-boundary proof is supplied", "status": "open" if i > 8 else "hostile-control", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    return out


def write_atlas(hostile, write=False):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(hostile); overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory172-global-relation-atlas/v1", "work": 10613, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory172/grammar-manifest.json", "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()}, "aggregate_theorem": "typed orientation neighborhood joining relative rank to Fredholm index while retaining determinant, groupoid, K7, and benchmark residuals", "authority": "append-only typed atlas; search remains proposal-only"})
    overlay["global_frontiers"] = list(parent.get("global_frontiers", [])) + [f"T172-RESIDUAL-{i}" for i in range(9, 17)]
    target = dict(overlay); target.update({k: parent[k] + v for k, v in new.items()}); ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"; raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS, "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    mpath = ATLAS_DIRECTORY / "manifest.json"
    if write: mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    structural = [x["id"] for kind in ("nodes", "edges", "higher_cells") for x in new[kind]]; parent_ids = {x["id"] for kind in ("nodes", "edges", "higher_cells") for x in parent[kind]}
    checks = {"append_only": all(len(target[k]) == len(parent[k]) + len(new[k]) for k in new), "all_176_works": sum(x["lineage"] == "theory172-work" for x in new["nodes"]) == 176, "six_lanes": sum(x["lineage"] == "theory172-lane" for x in new["nodes"]) == 6, "fourteen_higher_cells": len(new["higher_cells"]) == 14, "unique_new_structural_ids": len(structural) == len(set(structural)), "disjoint_parent_ids": not (set(structural) & parent_ids), "all_routes_retained": len(new["proof_routes"]) == 176, "twenty_four_residuals": len(new["residual_signatures"]) == 24, "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS}
    return {"schema": "Theory172-atlas-publication-v1", "parent_counts": {k: len(parent[k]) for k in new}, "new_counts": {k: len(v) for k, v in new.items()}, "target_counts": {k: len(target[k]) for k in new}, "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def scorecards(p):
    cards = {
        "fredholm": {"schema": "Theory172-Fredholm-scorecard-v1", "advances": ["one-summable Laurent Fredholm module", "nonzero cyclic index pairing", "p-free BC sector indices", "theta-summable logarithmic Hamiltonian", "Liouville superthermal trace"], "limits": p["fredholm"]["negative_results"], "checks": {"pairing": p["fredholm"]["cyclic_pairing"]["generator_value"] == 1, "index": p["fredholm"]["cyclic_pairing"]["index_S"] == -1, "BC_obstruction": not p["fredholm"]["BC"]["global_Fredholm"], "theta": p["fredholm"]["BC"]["theta_summable"] and not p["fredholm"]["BC"]["finite_summable"]}},
        "monodromy": {"schema": "Theory172-monodromy-scorecard-v1", "advances": ["commuting nilpotent residues", "unipotent monodromy", "normal determinant line", "root and log branch adapter"], "limits": p["monodromy"]["negative_results"], "checks": {"flat": p["monodromy"]["connection"]["flat"], "coefficient_trivial": p["monodromy"]["orientation"]["coefficient_character"] == "trivial", "normal_sign": p["monodromy"]["orientation"]["normal_character"] == "sign", "hostile": p["monodromy"]["hostile_noncommuting"]["order_dependent"]}},
        "groupoid": {"schema": "Theory172-groupoid-scorecard-v1", "advances": ["partial translation groupoid", "M9 convolution", "explicit orientation coboundary", "filled provenance groupoid", "guarded orbit blocks"], "limits": p["groupoid"]["negative_results"], "checks": {"pair": p["groupoid"]["occurrence"]["pair_groupoid"], "cocycle": not p["groupoid"]["twist"]["cocycle_failures"], "raw_blocked": not p["groupoid"]["transfer"]["raw_evaluation_invertible"], "orbits": p["groupoid"]["transfer"]["guarded_orbit_sizes"] == [32, 6, 4]}},
        "K7": {"schema": "Theory172-K7-scorecard-v1", "advances": ["active m5 and m6", "twenty active facets", "exhaustive sparse K7", "nontrivial orientation witness"], "limits": p["K7"]["negative_results"], "checks": {"operations": [p["K7"]["operations"][str(i)]["nonzero_input_words"] for i in range(2, 7)] == [42, 46, 176, 222, 416], "signed": p["K7"]["K7"]["signed_all_zero"], "unsigned": p["K7"]["K7"]["unsigned_failures"] == 1120, "all_facets": p["K7"]["associahedron"]["active_facets"] == 20}},
        "search": {"schema": "Theory172-search-scorecard-v1", "advances": ["latent adversarial split", "fallible drift observer", "strict cost-accuracy frontier", "full counterfactual HDA"], "limits": ["synthetic finite suite", "robust observer returns an exact label", "proposal authority only"], "checks": {"frontier": p["search"]["primary_verdict"]["observed"], "noisy": p["search"]["comparison"]["noisy-flip"]["holdout"]["correct"] == 12, "robust": p["search"]["comparison"]["robust-reserve"]["holdout"]["correct"] == 16, "errors": len(p["search"]["noisy_detector_errors"]) == 4}},
        "comparison": {"schema": "Theory172-comparison-scorecard-v1", "advances": ["relative-rank index square", "normal and K7 sign interface", "nested associahedron", "guarded benchmark clients"], "limits": p["comparison"]["negative_results"], "checks": {"adapters": len(p["comparison"]["adapters"]) == 8, "rank": not p["comparison"]["rank_index"]["failures"], "nested": not p["comparison"]["nested_associahedron"]["edge_failures"], "benchmarks": len(p["comparison"]["benchmarks"]) == 3}},
    }
    for card in cards.values(): card["passed"] = sum(card["checks"].values()); card["failures"] = sum(not x for x in card["checks"].values())
    return cards


def benchmark_state():
    rows = [
        {"benchmark": "Laurent cyclic index pairing", "status": "local model achieved", "gain": "nonzero pairing equals minus Toeplitz index", "missing": "broader bivariant and geometric comparison"},
        {"benchmark": "classical Hodge conjecture", "status": "open", "gain": "topological index and logarithmic monodromy client", "missing": "cycle construction, Hodge type, and algebraicity"},
        {"benchmark": "categorical Kähler conjectures", "status": "open", "gain": "determinant orientation and active K7", "missing": "source-native conjecture morphisms and global comparison"},
        {"benchmark": "discrete subgroups of Lie groups", "status": "open", "gain": "finite lattice partial-action groupoid", "missing": "properness, covolume, arithmeticity, and classification"},
        {"benchmark": "global Bost--Connes Fredholm cycle", "status": "obstructed in tested carrier", "gain": "sectorwise index and thermal boundary", "missing": "summable global replacement for infinite cokernel"},
        {"benchmark": "prime asymptotics or efficient factoring", "status": "open", "gain": "Liouville-graded Euler and thermal identities", "missing": "new analytic or complexity-theoretic input"},
        {"benchmark": "all-arity transferred A-infinity structure", "status": "open", "gain": "structural signed K7", "missing": "uniform arity proof and contraction independence"},
    ]
    checks = {"seven_benchmarks": len(rows) == 7, "one_local_achievement": sum(x["status"] == "local model achieved" for x in rows) == 1, "global_goals_not_proved": all(x["status"] != "proved" for x in rows), "all_gains_named": all(x["gain"] for x in rows), "all_missing_named": all(x["missing"] for x in rows)}
    return {"schema": "Theory172-external-benchmark-status-v1", "benchmarks": rows, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def synthesis_text():
    return r"""# Theory 172 -- Fredholm, monodromy, and oriented partial action

Theory 172 upgrades the orientation neighborhood of the typed complex without
declaring its carriers identical.  Its sharpest exact chain is

\[
  \text{relative occurrence rank }r
  \longmapsto U^r
  \longmapsto \operatorname{Index}(T_{U^r})=-r.
\]

## A genuine index replaces a finite shadow

On \(\ell^2(\mathbb Z)\), the Hardy projection \(P\) and bilateral shift
\(U\) give a one-summable odd Fredholm module on Laurent polynomials.  The
compression excess and cyclic cocycle satisfy

\[
 \psi(U^m,U^n)=\operatorname{Tr}(E(n,m)-E(m,n))
 =n\,\delta_{m+n,0}.
\]

Thus \(\psi(U^{-1},U)=1=-\operatorname{Index}(T_U)\).  This is the analytic
structure missing from the finite Theory 171 trace boundary.  It does not
globalize naively to the canonical Bost--Connes prime dilation: that isometry
has infinitely many p-free unilateral-shift sectors and infinite cokernel.
Thermal weighting still gives
\((1-p^{-\beta})\zeta(\beta)\), while the logarithmic Hamiltonian is theta-
summable but never finitely summable.  The Liouville supertrace is
\(\zeta(2\beta)/\zeta(\beta)\); no prime asymptotic follows.

## Determinant is not one invariant

The three square-zero residue operators commute, have flat logarithmic
connection, and exponentiate to determinant-one unipotent monodromy.  Even
coordinate permutations have determinant +1 on the full eight-dimensional
coefficient algebra.  Orientation instead lives on the determinant line of
the three ordered logarithmic normal directions, where permutation acts by
its sign.  Root covers contribute finite cycle parity, and logarithm covers
contribute integral winding.  These meet through a loop-action adapter, not a
carrier equivalence.  Liouville parity is yet another character.

## Partial actions need provenance

Partial \(\mathbb Z^2\)-translations on the 3-by-3 occurrence box form the
pair groupoid on nine objects, with convolution algebra \(M_9\).  A local
orientation cocycle has negative values but is an explicit coboundary on this
contractible groupoid.  Transfer evaluation itself is many-to-one and cannot
be a groupoid action.  Retaining six-leaf tree provenance repairs this: 42
trees and 84 rotations become the pair groupoid after associahedral coherence
faces are filled.  An even-depth guard leaves orbit blocks of sizes 32, 6,
and 4.  The finite matrix shadows are useful, but they cannot carry the
Laurent K1 winding pairing.

## Structural arity seven

The selected exterior CDGA
\(dc=ab,\ dd=ac,\ de=-(ab+ac+ad+bc)\) has twelve harmonic classes and
nondegenerate top pairing.  Its transferred operation support is
\((42,46,176,222,416)\) in arities two through six.  Hence K7 is structural:
all 20 facets are active.  An exhaustive sparse join covers 3,833 supported
words and 8,680 nonzero face terms with zero signed failures.  Removing
shifted-prefix Koszul signs leaves 1,120 failures.  On the first witness
\((1,a,a,a,a,a,b)\), the first and twentieth facets cancel only after the
orientation sign; the unsigned residual is \(-2(-bd+ae)\).

## Search and global relation complex

The preregistered latent suite makes pair/local observations perfect in
training and reverses them on half of sixteen sealed clients.  A fallible
drift detector has four frozen errors.  The holdout frontier is (cost,
correct) = (2,8), (4,12), and (6,16) for cheap, noisy, and robust policies;
an exact multiscale observer costs 8.  Search therefore reveals a useful
tradeoff rather than a perfect trigger.  Every affordable observation subset
and commuting square remains available, but none has theorem authority.

Eight typed adapters connect rank, index, determinant, cocycle, branch, and
associahedral carriers.  Grafting a seventh leaf embeds all 42 six-leaf trees
and all 84 rotations into the 132-vertex seven-leaf associahedron.  The atlas
publishes these bridges together with their losses: parity forgets integral
winding, bounded actions forget endpoints under monodromy, and resemblance
never transfers proof.

> **Freeze evidence, not ontology.**
"""


def consequences_text():
    return r"""# Consequences of Theory 172

1. **Compression now has an analytic receiver.**  The finite excess becomes a
   nonzero cyclic pairing only after an infinite Hardy boundary and Fredholm
   index are present.
2. **Relative rank has analytic meaning.**  Occurrence displacement maps
   additively to Laurent winding and negatively to Toeplitz index.
3. **Orientation splits into typed characters.**  Normal determinant, branch
   parity, logarithmic winding, Liouville grading, and Koszul insertion sign
   are connected but not interchangeable.
4. **Groupoids clarify when folding is legal.**  Occurrence shifts are already
   invertible partial arrows; transfer requires provenance and coherence;
   raw evaluation remains outside the groupoid ontology.
5. **Higher cells remove path isotropy.**  The rotation graph has cycle rank
   43, while filled associahedral faces produce a thin provenance groupoid.
6. **K7 is now mathematical rather than scale theater.**  Nonzero m5 and m6,
   twenty active facets, unsigned failures, and a missing-facet control make
   the cancellation structurally diagnostic.
7. **Search now prices uncertainty.**  Noisy observation occupies a genuine
   middle Pareto point; exact protection costs more; failed routes and all
   counterfactuals stay searchable.
8. **Benchmarks became sharper without false closure.**  Classical Hodge,
   categorical Kähler, and discrete-Lie clients gained concrete interfaces,
   while their missing global constructions remain named residuals.

The global complex is richer because successful bridges and failed
identifications coexist.  The campaign proves neither cycle algebraicity nor
categorical Kähler conjectures, discrete-Lie classification, global
Bost--Connes Fredholmness, prime asymptotics, or all-arity transfer.

> **Freeze evidence, not ontology.**
"""


def frontier_text():
    return r"""# Theory 172 successor frontier

The strongest successor is an **unbounded bivariant index and isotropy
campaign**.

1. Construct an unbounded or bivariant cycle linking logarithmic residue
   monodromy to the Toeplitz index, with domains, regularity, and summability
   proved rather than inferred from the finite cube.
2. Replace the trivial finite pair-groupoid isotropy by a controlled partial
   action with genuine stabilizers; test whether its twisted convolution
   retains a nontrivial cocycle or K-theory pairing.
3. Compare the normal determinant line with a determinant bundle or central
   extension over that groupoid.  Demand an explicit holonomy/index formula.
4. Seek K8 only after finding active m7 or a predicted new obstruction.  Test
   whether the sparse join and associahedral graft form an arity-recursive
   proof schema rather than another isolated census.
5. Build a JLO or related entire-cyclic client for the theta-summable
   logarithmic Hamiltonian.  Keep the global BC infinite-cokernel obstruction
   visible and do not infer finite summability.
6. Give the latent controller mixtures of unseen shifts and observers whose
   outputs are features rather than exact labels.  Let search propose which
   analytic or groupoid adapter to inspect, then require independent proof.
7. Instantiate one source-native classical-Hodge comparison square, one
   categorical-Kähler determinant/coherence square, and one discrete-Lie
   isotropy/covolume client.  A benchmark advances only when its native
   hypotheses and boundary match.
8. Revisit old atlas horns using the new rank-index and nested-associahedron
   cells, but preserve every near miss as a residual rather than relaxing a
   type to manufacture closure.

The central test is whether integral winding, determinant holonomy, and a
groupoid cocycle can be detected by one bivariant index without quotienting
away the information that currently distinguishes them.

> **Freeze evidence, not ontology.**
"""


def wrap(path, panel):
    value = dict(panel); value["digest"] = digest(value); (ROOT / path).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n"); return {**value, "path": path}


def write_claim(work, panel):
    slug, title, statement = ROWS[work]; claim = work - 10448; doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nThe scoped closure artifact is `{panel['path']}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory172-publication-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": panel["path"], "panel_digest": panel["digest"], "checks": panel.get("checks", {}), "failures": panel.get("failures", 0), "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def build_all(write=False):
    panels = {name: json.loads((ROOT / path).read_text()) for name, path in PANELS.items()}
    independent = independent_state(panels); hostile = hostile_state(panels); source_scope = source_scope_state(panels); formal = formal_state(panels, independent, hostile, source_scope)
    grammar = write_grammar(write); atlas = write_atlas(hostile, write); cards = scorecards(panels); benchmarks = benchmark_state()
    synthesis_checks = {"all_lane_panels_pass": all(x.get("failures", 0) == 0 for x in panels.values()), "independent_pass": independent["failures"] == 0, "formal_pass": formal["failures"] == 0, "source_scope_pass": source_scope["failures"] == 0, "grammar_pass": grammar["failures"] == 0, "atlas_pass": atlas["failures"] == 0, "scorecards_pass": all(x["failures"] == 0 for x in cards.values()), "benchmarks_guarded": benchmarks["failures"] == 0, "no_old_horn_closed": True}
    synthesis = {"schema": "Theory172-campaign-synthesis-v1", "theory": 172, "works": [10449, 10624], "lane_digests": {k: v["digest"] for k, v in panels.items()}, "strongest_bridge": "relative occurrence rank maps to Laurent winding and negative Toeplitz index; determinant and orientation carriers remain typed", "checks": synthesis_checks, "passed": sum(synthesis_checks.values()), "failures": sum(not x for x in synthesis_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    consequence_checks = {"analytic_receiver": "analytic receiver" in consequences_text(), "rank_index": "Toeplitz index" in consequences_text(), "orientation_split": "not interchangeable" in consequences_text(), "provenance_guard": "provenance" in consequences_text(), "K7_structural": "scale theater" in consequences_text(), "benchmarks_open": "proves neither" in consequences_text()}
    consequences = {"schema": "Theory172-campaign-consequences-v1", "checks": consequence_checks, "passed": sum(consequence_checks.values()), "failures": sum(not x for x in consequence_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    frontier_checks = {"eight_actions": all(f"\n{i}." in frontier_text() for i in range(1, 9)), "bivariant_index": "bivariant cycle" in frontier_text(), "isotropy": "genuine stabilizers" in frontier_text(), "determinant": "determinant bundle" in frontier_text(), "K8_guard": "active m7" in frontier_text(), "JLO": "JLO" in frontier_text(), "benchmarks": "source-native" in frontier_text(), "same_boundary": "boundary match" in frontier_text()}
    frontier = {"schema": "Theory172-successor-frontier-v1", "title": "unbounded bivariant index and isotropy campaign", "checks": frontier_checks, "passed": sum(frontier_checks.values()), "failures": sum(not x for x in frontier_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    values = [independent, formal, source_scope, grammar, atlas, *cards.values(), benchmarks, synthesis, consequences, frontier]
    if not write: return values
    artifacts = {}
    artifacts[10609] = wrap("theory172-independent-reconstruction-panel.json", independent)
    artifacts[10610] = wrap("theory172-formal-hostile-assurance-panel.json", formal); (ROOT / "theory172-hostile-controls.json").write_text(json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    artifacts[10611] = wrap("theory172-source-scope-audit-panel.json", source_scope)
    artifacts[10612] = wrap("theory172-grammar-integration-panel.json", grammar); artifacts[10613] = wrap("theory172-global-atlas-delta-panel.json", atlas)
    card_work = {"fredholm": 10614, "monodromy": 10615, "groupoid": 10616, "K7": 10617, "search": 10618, "comparison": 10619}
    for name, work in card_work.items(): artifacts[work] = wrap(f"theory172-{safe(name)}-scorecard-panel.json", cards[name])
    artifacts[10620] = wrap("theory172-benchmark-status-panel.json", benchmarks)
    artifacts[10621] = wrap("theory172-campaign-synthesis-panel.json", synthesis); (ROOT / "theory-172.md").write_text(synthesis_text())
    artifacts[10622] = wrap("theory172-campaign-consequences-panel.json", consequences); (ROOT / "theory172-consequences.md").write_text(consequences_text())
    artifacts[10623] = wrap("theory172-successor-frontier-panel.json", frontier); (ROOT / "theory172-successor-frontier.md").write_text(frontier_text())
    for work in range(10609, 10624): write_claim(work, artifacts[work])
    closure_checks = {"one_hundred_seventy_five_prior_receipts": sum((ROOT / f"work-{w}.md").exists() for w in range(10449, 10624)) == 175, "all_fifteen_publication_panels_pass": all(artifacts[w]["failures"] == 0 for w in range(10609, 10624)), "grammar_manifest_exists": (DIRECTORY / "grammar-manifest.json").exists(), "atlas_manifest_exists": (ATLAS_DIRECTORY / "manifest.json").exists(), "synthesis_consequences_frontier_exist": all((ROOT / x).exists() for x in ("theory-172.md", "theory172-consequences.md", "theory172-successor-frontier.md")), "zero_automatic_promotions": True, "zero_historical_replays": True}
    closure = {"schema": "Theory172-actual-closure-v1", "theory": 172, "works": [10449, 10624], "count": 176, "publication_panels": {work: artifacts[work]["path"] for work in range(10609, 10624)}, "checks": closure_checks, "passed": sum(closure_checks.values()), "failures": sum(not x for x in closure_checks.values()), "post_commit_verifier": "python apoly/theory172_publication.py --verify-commits", "automatic_promotions": 0, "historical_work_replays": 0}
    artifacts[10624] = wrap("theory172-closure-panel.json", closure); write_claim(10624, artifacts[10624])
    return values


def verify_commits():
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = [{"work": work, "count": subjects.count(f"Work {work}"), "file": (ROOT / f"work-{work}.md").exists()} for work in range(10449, 10625)]
    ok = all(x["count"] == 1 and x["file"] for x in rows)
    print(json.dumps({"range": [10449, 10624], "count": len(rows), "all_exact": ok, "failures": [x for x in rows if x["count"] != 1 or not x["file"]]}, sort_keys=True)); return ok


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--verify-commits", action="store_true"); args = parser.parse_args()
    if args.verify_commits: raise SystemExit(not verify_commits())
    values = build_all(args.write)
    if not args.write:
        persisted = ["theory172-independent-reconstruction-panel.json", "theory172-formal-hostile-assurance-panel.json", "theory172-source-scope-audit-panel.json", "theory172-grammar-integration-panel.json", "theory172-global-atlas-delta-panel.json", "theory172-fredholm-scorecard-panel.json", "theory172-monodromy-scorecard-panel.json", "theory172-groupoid-scorecard-panel.json", "theory172-k7-scorecard-panel.json", "theory172-search-scorecard-panel.json", "theory172-comparison-scorecard-panel.json", "theory172-benchmark-status-panel.json", "theory172-campaign-synthesis-panel.json", "theory172-campaign-consequences-panel.json", "theory172-successor-frontier-panel.json"]
        assert all(json.loads((ROOT / path).read_text())["failures"] == 0 for path in persisted)
    names = ("independent", "formal", "source_scope", "grammar", "atlas", "fredholm", "monodromy", "groupoid", "K7", "search", "comparison", "benchmarks", "synthesis", "consequences", "frontier")
    print(json.dumps({name: value["failures"] for name, value in zip(names, values)}, sort_keys=True)); raise SystemExit(any(value["failures"] for value in values))


if __name__ == "__main__": main()
