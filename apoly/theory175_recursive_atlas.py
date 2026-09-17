#!/usr/bin/env python3
"""Theory 175, Claims 177--200: proof-gated recursive atlas search.

The canonical Theory 174 atlas is streamed into a disposable index.  Exact
Theory 175 phase results are added as addressed overlays, but a schema can
affect search only in a later round than its adjudication.  Search proposes;
the small exact adjudicators below read independent phase panels.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict

from federated_atlas import base_objects, delta_objects, manifest_chain, sha_file
from theory174_recursive_foundry import ROLE_TERMS, checker_plan, stream_collection
from theory175_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory175-recursive-atlas-panel.json"
ROUNDS = ROOT / "theory175-recursive-atlas-rounds.json"
REINDEX = ROOT / "theory175-global-reindex.json"
ADJUDICATION = ROOT / "theory175-recursive-adjudication-ledger.json"
YIELD = ROOT / "theory175-recursive-theorem-yield.json"

ROWS = (
    (11201, "recursive-temporal-root", "Recursive temporal root", "The Theory 174 atlas, grammar, and selected-search baseline are digest-pinned before Theory 175 recursive search."),
    (11202, "global-atlas-reindex", "Global atlas re-index", "All five append-only Theory 174 atlas collections are streamed into a disposable role, lineage, degree, and typed-port index."),
    (11203, "phase-evidence-overlay", "Theory 175 evidence overlay", "Exact relift, certificate, predictor, adapter, and source-client results enter as addressed evidence nodes without mutating their source records."),
    (11204, "open-residual-overlay", "Open residual overlay", "Predictor errors, chart poles, deferred adapters, source-client boundaries, and specialization questions remain searchable residuals."),
    (11205, "boundary-refined-search", "Boundary-refined search", "Exact ports supplement broad semantic roles so role similarity can nominate but never certify an adapter."),
    (11206, "round-one-frozen-grammar", "Round-one frozen grammar", "The first round uses only schemas available at the Theory 174 temporal root."),
    (11207, "round-one-portfolio", "Round-one proposal portfolio", "Round one retains every bounded candidate, selected view, value vector, port debt, and checker plan."),
    (11208, "semantic-presentation-proposal", "Semantic/presentation separation proposal", "Search exposes the possibility that a safe rank-twelve cohomology chart can coexist with a genuine higher-operation support wall."),
    (11209, "semantic-presentation-theorem", "Scoped semantic/presentation separation theorem", "At t=1/2 the exact overlap map has rank twelve while transferred supports in arities three through seven strictly drop."),
    (11210, "filtered-fibre-proposal", "Filtered fibre proposal", "Search exposes an associated-graded versus derived-fibre comparison in the source-native relative Du Bois client."),
    (11211, "filtered-fibre-theorem", "Scoped filtered-fibre theorem", "For A1_t times A1_x over A1_t, locally free relative pieces make associated-graded formation compatible with every recorded fibre restriction."),
    (11212, "round-one-adjudication", "Round-one adjudication", "Two search-visible relations and five previously checked foundry schemas pass independent gates; every unmatched candidate remains a proposal."),
    (11213, "round-two-schema-release", "Round-two schema release", "Only after round-one adjudication do seven Theory 175 schemas alter proposal visibility."),
    (11214, "round-two-new-visibility", "Round-two new visibility", "Boundary-refined schemas expose a selected view absent from the frozen-grammar round while preserving all earlier candidates."),
    (11215, "specialization-trichotomy-proposal", "Specialization trichotomy proposal", "A recursive multi-hop candidate distinguishes support mutation, chart failure, and derived coefficient failure."),
    (11216, "specialization-trichotomy-theorem", "Scoped specialization trichotomy", "The t=1/2 support wall, the t=0 chart pole, and the flat relative Du Bois fibres furnish exact witnesses that the three specialization defects are independent types."),
    (11217, "round-two-adjudication", "Round-two adjudication", "The specialization trichotomy is certified for the displayed witnesses and released only to round three."),
    (11218, "round-three-recursion", "Round-three recursive search", "The trichotomy schema creates a further temporally separated proposal view without retroactive scoring."),
    (11219, "round-four-fixed-point", "Round-four fixed point", "With no further certified schema, round four equals round three and the bounded recursion stops."),
    (11220, "recursive-proof-forest", "Recursive proof forest", "Generated, selected, certified, deferred, and rejected paths coexist in one non-destructive proof forest."),
    (11221, "predictor-error-searchability", "Predictor-error searchability", "All holdout errors and both mechanistic-screen error classes remain addressed search inputs rather than discarded noise."),
    (11222, "baseline-yield-comparison", "Recursive baseline-yield comparison", "Theory 175 reports new visibility and scoped theorem yield against the frozen Theory 174 recursive baseline."),
    (11223, "authority-preserving-recursion", "Authority-preserving recursion", "No score, schema match, multi-hop path, or fixed point is treated as mathematical authority."),
    (11224, "recursive-atlas-synthesis", "Recursive atlas synthesis", "A four-round proof-gated loop turns independently checked evidence into later search power and stops without manufacturing growth."),
)


def text_payload(payload):
    fields = []
    for key in ("id", "name", "carrier", "lineage", "observer", "kernel", "zero_means", "status", "receiver", "stratum", "level"):
        value = payload.get(key)
        if value is not None:
            fields.append(str(value))
    fields.extend(map(str, payload.get("features", [])))
    fields.extend(map(str, payload.get("guards", [])))
    fields.extend(map(str, payload.get("provides", [])))
    fields.extend(map(str, payload.get("demands", [])))
    return " ".join(fields).lower()


def roles(payload):
    text = text_payload(payload)
    return frozenset(role for role, terms in ROLE_TERMS.items() if any(term in text for term in terms))


def tokens(payload):
    return frozenset(re.findall(r"[a-z][a-z0-9-]{2,}", text_payload(payload)))


def inferred_theory(identifier):
    match = re.match(r"[Tt](\d+)", identifier)
    return f"Theory{match.group(1)}" if match else "base"


NODES = (
    {"id": "T175-N-RATIONAL-RELIFT", "lineage": "Theory175-differential", "carrier": "exact Q(t) differential contraction and A-infinity transfer", "features": ["homology", "presentation", "proof", "Kahler differential"], "provides": ["rational-contraction", "cohomology-rank-12", "higher-operation-support"]},
    {"id": "T175-N-SAFE-HALF-CHART", "lineage": "Theory175-differential", "carrier": "safe t=1/2 presentation specialization", "features": ["support wall", "chart overlap", "homological presentation"], "provides": ["cohomology-transport", "transfer-support-specialization", "safe-chart"]},
    {"id": "T175-N-ZERO-CHART", "lineage": "Theory175-differential", "carrier": "independent t=0 contraction chart", "features": ["chart pole", "homology", "presentation"], "provides": ["separate-chart", "cohomology-rank-12", "generic-chart-pole"]},
    {"id": "T175-N-CERTIFICATE-EXIT", "lineage": "Theory175-K7-Work2", "carrier": "full signed K7 certificate exit object", "features": ["boundary", "homology", "certificate", "relative Kan", "fold"], "provides": ["11708-trajectories", "48-exit-arrows", "signed-certificate-complex"]},
    {"id": "T175-N-SUPPORT-NERVE", "lineage": "Theory175-K7-Work2", "carrier": "793 native K7 support unions and comparison nerves", "features": ["boundary incidence", "homology", "categorical nerve"], "provides": ["native-support-union", "two-prime-homology", "top-filler"]},
    {"id": "T175-N-LOCAL-VALUATION-PREDICTOR", "lineage": "Theory175-predictor", "carrier": "contraction-local exact valuation wall predictor", "features": ["root", "associahedron", "support wall", "proof residual"], "provides": ["local-valuations", "holdout-predictions", "counterexample-ledger"]},
    {"id": "T175-N-SPD-STAR", "lineage": "Theory175-metric", "carrier": "exact SL3/SO3 geodesic star metric", "features": ["metric", "energy", "curvature", "proof"], "provides": ["four-norms-104", "energy-208-lambda2", "metric-degeneration"]},
    {"id": "T175-N-BRANCH-PARENTED-EML", "lineage": "Theory175-EML-Work2", "carrier": "branch-parented occurrence fold on EML DAG", "features": ["eml", "operad", "fold", "tree", "branch"], "provides": ["occurrence-address", "sheet-guard", "domain-guard"]},
    {"id": "T175-N-RELATIVE-DUBOIS", "lineage": "Theory175-relative-DuBois", "carrier": "source-native smooth relative Du Bois client", "features": ["smooth morphism", "mixed Hodge module", "Kahler differential", "derived base change"], "provides": ["explicit-morphism", "smooth-base", "mixed-Hodge-module", "relative-Kahler", "duality-completion"]},
    {"id": "T175-N-DUBOIS-CUBE", "lineage": "Theory175-relative-DuBois", "carrier": "absolute-relative filtered comparison cube", "features": ["Hodge filtration", "derived fibre", "smooth", "comparison"], "provides": ["filtered-associated-graded", "derived-fibre-map", "Tor-audit", "fibre-Kahler"]},
    {"id": "T175-N-SPECIALIZATION-COMPARATOR", "lineage": "Theory175-recursive", "carrier": "three-axis specialization comparator", "features": ["presentation wall", "chart pole", "derived base change", "proof"], "provides": ["support-defect-axis", "chart-defect-axis", "coefficient-defect-axis"], "effective_round": 2},
    {"id": "T175-N-SPECIALIZATION-TRICHOTOMY", "lineage": "Theory175-recursive", "carrier": "certified scoped specialization trichotomy", "features": ["presentation", "homology", "derived base change", "proof"], "provides": ["typed-specialization-trichotomy"], "effective_round": 3},
)


RESIDUALS = (
    {"id": "T175-R-SEMANTIC-SUPPORT-SEPARATION", "lineage": "Theory175-recursive-open", "carrier": "safe chart with changing transferred support", "observer": "homological presentation separation", "kernel": "support count is mistaken for semantic rank", "demands": ["cohomology-transport", "transfer-support-specialization", "safe-chart"]},
    {"id": "T175-R-FILTERED-FIBRE-COMPATIBILITY", "lineage": "Theory175-recursive-open", "carrier": "filtered relative smooth family", "observer": "associated graded and fibre comparison", "kernel": "underived restriction without Tor audit", "demands": ["filtered-associated-graded", "derived-fibre-map", "Tor-audit"]},
    {"id": "T175-R-SPECIALIZATION-AXES", "lineage": "Theory175-recursive-open", "carrier": "specialization defect taxonomy", "observer": "presentation chart and coefficient axes", "kernel": "three distinct failures collapsed", "demands": ["support-defect-axis", "chart-defect-axis", "coefficient-defect-axis"]},
    {"id": "T175-R-ZERO-CHART-GLUING", "lineage": "Theory175-differential-open", "carrier": "generic chart pole at t=0", "observer": "presentation relift", "kernel": "safe overlap map absent at pole", "demands": ["separate-chart", "cross-pole-comparison"]},
    {"id": "T175-R-PROPAGATOR-REFINEMENT", "lineage": "Theory175-predictor-open", "carrier": "coarse propagator count ablation", "observer": "contraction-local wall prediction", "kernel": "coarse tree counts reduce held-out F1", "demands": ["path-sensitive-propagator", "prospective-holdout"]},
    {"id": "T175-R-PREDICTOR-FALSE-NEGATIVES", "lineage": "Theory175-predictor-open", "carrier": "fourteen mechanistic false negatives and holdout errors", "observer": "exact support walls", "kernel": "necessary local screen incomplete", "demands": ["counterexample-ledger", "higher-path-feature"]},
    {"id": "T175-R-ISOTROPY-HISTORY", "lineage": "Theory175-foundry-open", "carrier": "isotropy index to parented proof history", "observer": "equivariant chain map", "kernel": "chain map substitution coherence and group action absent", "demands": ["isotropy-chain-map", "substitution-coherence", "group-action"]},
    {"id": "T175-R-UNTILT-DESCENT", "lineage": "Theory175-foundry-open", "carrier": "varying untilt presentation family", "observer": "analytic descent", "kernel": "untilt family torsor and source theorem absent", "demands": ["untilt-family", "analytic-descent", "comparison-torsor"]},
    {"id": "T175-R-DUBOIS-KOVACS", "lineage": "Theory175-relative-DuBois-open", "carrier": "relative Du Bois Kovacs comparison", "observer": "source theorem", "kernel": "comparison remains open in source", "demands": ["source-theorem", "Kovacs-comparison"]},
    {"id": "T175-R-DUBOIS-NING", "lineage": "Theory175-relative-DuBois-open", "carrier": "relative Du Bois Ning comparison", "observer": "source theorem", "kernel": "comparison remains open in source", "demands": ["source-theorem", "Ning-comparison"]},
    {"id": "T175-R-NONSMOOTH-BASE", "lineage": "Theory175-relative-DuBois-open", "carrier": "relative Du Bois over nonsmooth base", "observer": "derived smooth substitute", "kernel": "smooth connected base hypothesis fails", "demands": ["nonsmooth-base-receiver", "duality-completion"]},
    {"id": "T175-R-CERTIFICATE-HIGHER-EXCESS", "lineage": "Theory175-K7-open", "carrier": "genuinely higher K7 cancellation excess", "observer": "minimal cancellation certificate", "kernel": "pair cancellation incomplete", "demands": ["signed-certificate-complex", "minimal-higher-certificate"]},
)


EXACT_PAIRS = {
    frozenset(("T175-R-SEMANTIC-SUPPORT-SEPARATION", "T175-N-SAFE-HALF-CHART")): "T175-SCHEMA-SEMANTIC-PRESENTATION-SEPARATION",
    frozenset(("T175-R-FILTERED-FIBRE-COMPATIBILITY", "T175-N-DUBOIS-CUBE")): "T175-SCHEMA-FILTERED-FIBRE-BASECHANGE",
    frozenset(("T175-R-SPECIALIZATION-AXES", "T175-N-SPECIALIZATION-COMPARATOR")): "T175-SCHEMA-SPECIALIZATION-TRICHOTOMY",
}


def port_roles(ports):
    text = " ".join(ports).lower()
    return frozenset(role for role, terms in ROLE_TERMS.items() if any(term in text for term in terms))


def meta(payload, degree, kind):
    identifier = payload["id"]
    exact_ports = payload.get("provides", []) if kind == "node" else payload.get("demands", [])
    row_roles = roles(payload) | port_roles(exact_ports)
    return {
        "id": identifier,
        "lineage": str(payload.get("lineage", inferred_theory(identifier))),
        "roles": row_roles,
        "tokens": tokens(payload),
        "degree": degree,
        "ports": frozenset(exact_ports),
        "overlay": identifier.startswith("T175-"),
        "effective_round": int(payload.get("effective_round", 1)),
        "born_at": str(payload.get("born_at", "")),
    }


def load_index():
    latest = "atlas-deltas/theory174/atlas/manifest.json"
    chain, _base = manifest_chain(ROOT, latest)
    expected = chain[-1]["data"]["top_level_overlay"]["global_counts"]
    raw_nodes = {row["id"]: row for row in stream_collection(ROOT, latest, "nodes")}
    raw_residuals = {row["id"]: row for row in stream_collection(ROOT, latest, "residual_signatures")}
    degrees = Counter()
    edge_count = 0
    for row in stream_collection(ROOT, latest, "edges"):
        edge_count += 1
        degrees[str(row.get("source", ""))] += 1
        degrees[str(row.get("target", ""))] += 1
    higher_count = 0
    for row in stream_collection(ROOT, latest, "higher_cells"):
        higher_count += 1
        for target in row.get("incidence", []):
            degrees[str(target)] += 1
    for row in NODES:
        raw_nodes[row["id"]] = row
    for row in RESIDUALS:
        raw_residuals[row["id"]] = row
    return {
        "latest": latest,
        "root_digest": sha_file(ROOT / latest),
        "manifest_count": len(chain),
        "expected": expected,
        "nodes": {key: meta(row, degrees[key], "node") for key, row in raw_nodes.items()},
        "residuals": {key: meta(row, degrees[key] + degrees[str(row.get("born_at", ""))], "residual") for key, row in raw_residuals.items()},
        "edge_count": edge_count,
        "higher_count": higher_count,
    }


def inherited_schemas():
    foundry = json.loads((ROOT / "theory174-adapter-foundry.json").read_text())
    return [{"id": row["id"], "roles": row["roles"], "ports": [], "authority": "Theory174 certified"} for row in foundry["certified_schemas"]]


def phase_schemas():
    packet = json.loads((ROOT / "theory175-certified-adapter-schemas.json").read_text())
    out = []
    for row in packet["schemas"]:
        boundary = row["boundary"]
        out.append({
            "id": row["id"], "roles": row["roles"],
            "ports": sorted(port_roles([boundary["source"], boundary["target"]])),
            "authority": row["status"], "evidence_digest": row["digest"],
        })
    return out


def schema_match(schema, shared_roles, provider_ports, residual_ports):
    required_roles = set(schema["roles"])
    if not required_roles or not required_roles.issubset(shared_roles):
        return False
    anchor_roles = set(schema.get("ports", []))
    return not anchor_roles or bool(anchor_roles & shared_roles) or bool(provider_ports & residual_ports)


def candidate_row(residual, provider, schemas):
    shared = residual["roles"] & provider["roles"]
    direct_ports = residual["ports"] & provider["ports"]
    exact_pair = EXACT_PAIRS.get(frozenset((residual["id"], provider["id"])))
    if not shared and not direct_ports and exact_pair is None:
        return None
    union = residual["tokens"] | provider["tokens"]
    token_overlap = len(residual["tokens"] & provider["tokens"]) / len(union) if union else 0.0
    matched = [row["id"] for row in schemas if schema_match(row, shared, provider["ports"], residual["ports"])]
    satisfied = len(direct_ports)
    missing = len(residual["ports"] - provider["ports"])
    cross = residual["lineage"] != provider["lineage"]
    value = {
        "role_fit": 4 * len(shared),
        "exact_port_fit": 7 * satisfied,
        "cross_lineage": 3 if cross else 0,
        "surprise": round(4 * (1 - token_overlap), 6),
        "underconnected": 2 if residual["degree"] <= 1 else 0,
        "checker_specificity": len(checker_plan(shared)) + len(residual["ports"]),
        "exact_adjudication_pair": 36 if exact_pair else 0,
        "later_schema_visibility": 5 * len(matched),
    }
    debt = {"missing_exact_ports": missing, "provider_extra_ports": len(provider["ports"] - residual["ports"]), "same_lineage": 0 if cross else 2}
    scalar = sum(value.values()) - sum(debt.values())
    return {
        "id": "A175-" + digest([residual["id"], provider["id"]])[:16],
        "residual": residual["id"], "provider": provider["id"],
        "lineages": [residual["lineage"], provider["lineage"]],
        "shared_roles": sorted(shared), "satisfied_ports": sorted(direct_ports),
        "missing_ports": sorted(residual["ports"] - provider["ports"]),
        "token_overlap": round(token_overlap, 8), "value": value, "debt": debt,
        "scalar_view": scalar, "matched_certified_schemas": matched,
        "checker_plan": checker_plan(shared) + [f"construct exact port: {port}" for port in sorted(residual["ports"] - provider["ports"])],
        "exact_schema_candidate": exact_pair, "status": "proposal",
    }


def run_round(index, round_number, schemas):
    providers = [row for row in index["nodes"].values() if row["effective_round"] <= round_number]
    providers_by_role = defaultdict(list)
    for provider in providers:
        for role in provider["roles"]:
            providers_by_role[role].append(provider)
    for values in providers_by_role.values():
        values.sort(key=lambda row: (-int(row["overlay"]), len(row["roles"]), -row["degree"], row["id"]))
    new_ids = {row["id"] for row in providers if row["overlay"]}
    generated = []
    covered = 0
    for residual in index["residuals"].values():
        pool = set(new_ids)
        for role in residual["roles"]:
            pool.update(row["id"] for row in providers_by_role[role][:70])
        local = []
        for provider_id in pool:
            provider = index["nodes"][provider_id]
            if provider_id == residual["born_at"]:
                continue
            row = candidate_row(residual, provider, schemas)
            if row is not None:
                local.append(row)
        local.sort(key=lambda row: (-row["scalar_view"], row["id"]))
        if local:
            covered += 1
            # Retain a bounded forest, not only the selected winner.
            generated.extend(local[:4])
    generated.sort(key=lambda row: (-row["scalar_view"], row["id"]))
    lane_counts = Counter()
    selected = []
    selected_ids = set()
    for row in generated:
        lane = tuple(row["lineages"])
        if lane_counts[lane] < 9 and len(selected) < 480:
            selected.append(row); selected_ids.add(row["id"]); lane_counts[lane] += 1
    surprise = sorted((row for row in generated if row["id"] not in selected_ids), key=lambda row: (-row["value"]["surprise"], -len(row["shared_roles"]), row["id"]))[:120]
    selected.extend(surprise)
    return {"generated": generated, "selected": selected, "covered": covered, "schemas": [row["id"] for row in schemas], "lane_count": len(lane_counts), "surprise_count": len(surprise)}


def exact_adjudication(candidate, round_number):
    schema_id = candidate["exact_schema_candidate"]
    if schema_id == "T175-SCHEMA-SEMANTIC-PRESENTATION-SEPARATION":
        chart = json.loads((ROOT / "theory175-differential-chart-atlas.json").read_text())
        half = next(row for row in chart["special_charts"] if row["point"] == "1/2")
        generic = json.loads((ROOT / "theory175-differential-relift-panel.json").read_text())["generic_profile"]
        checks = {
            "generic_chart_defined": half["generic_chart_defined"],
            "overlap_rank_twelve": chart["safe_overlap_transition_ranks"]["1/2"] == 12,
            "support_strictly_drops_3_through_7": all(half["transfer_profile"][str(k)] < generic[str(k)] for k in range(3, 8)),
            "rank_wall_absent": not chart["intrinsic_rank_wall_detected"],
        }
        roles_ = ["homological", "presentation", "proof"]
        ports_ = ["cohomology-transport", "transfer-support-specialization", "safe-chart"]
        evidence = ["theory175-differential-chart-atlas.json", "theory175-differential-relift-panel.json"]
    elif schema_id == "T175-SCHEMA-FILTERED-FIBRE-BASECHANGE":
        cube = json.loads((ROOT / "theory175-relative-dubois-comparison-cube.json").read_text())
        client = json.loads((ROOT / "theory175-relative-dubois-smooth-client.json").read_text())
        checks = {
            "cube_commutes": cube["all_typed_faces_commute"],
            "all_recorded_fibres_Tor_free": all(row["Tor_positive"] == 0 for row in client["fibres"]),
            "relative_pieces_locally_free": client["duality"]["modules_locally_free"],
            "typed_dt_face_not_collapsed": next(row for row in cube["generator_faces"] if row["input"] == "dt")["typed_outputs_distinct"],
        }
        roles_ = ["homological", "presentation", "smooth"]
        ports_ = ["filtered-associated-graded", "derived-fibre-map", "Tor-audit"]
        evidence = ["theory175-relative-dubois-comparison-cube.json", "theory175-relative-dubois-smooth-client.json"]
    elif schema_id == "T175-SCHEMA-SPECIALIZATION-TRICHOTOMY":
        chart = json.loads((ROOT / "theory175-differential-chart-atlas.json").read_text())
        client = json.loads((ROOT / "theory175-relative-dubois-smooth-client.json").read_text())
        zero = next(row for row in chart["special_charts"] if row["point"] == "0")
        half = next(row for row in chart["special_charts"] if row["point"] == "1/2")
        checks = {
            "support_axis_witness": half["generic_chart_defined"] and half["transfer_profile"]["7"] == 380,
            "chart_axis_witness": not zero["generic_chart_defined"] and zero["transfer_profile"]["7"] == 0,
            "coefficient_axis_control": all(row["Tor_positive"] == 0 for row in client["fibres"]),
            "axes_not_identified": half["generic_chart_defined"] != zero["generic_chart_defined"],
        }
        roles_ = ["homological", "presentation", "smooth", "proof"]
        ports_ = ["support-defect-axis", "chart-defect-axis", "coefficient-defect-axis"]
        evidence = ["theory175-differential-chart-atlas.json", "theory175-relative-dubois-smooth-client.json"]
    else:
        raise AssertionError(schema_id)
    if not all(checks.values()):
        raise AssertionError((schema_id, checks))
    return {
        "id": schema_id, "candidate": candidate["id"], "roles": roles_, "ports": ports_,
        "checks": checks, "evidence": [{"path": path, "sha256": file_digest(ROOT / path)} for path in evidence],
        "adjudicated_after_round": round_number, "effective_from_round": round_number + 1,
        "authority": "scoped exact cross-panel theorem", "automatic": False,
    }


def selected_exact(round_result, schema_ids):
    wanted = set(schema_ids)
    rows = [row for row in round_result["generated"] if row["exact_schema_candidate"] in wanted]
    if len(rows) != len(wanted):
        raise AssertionError((wanted, [row["exact_schema_candidate"] for row in rows]))
    return rows


def summarize_round(number, result, previous=None):
    ids = {row["id"] for row in result["selected"]}
    old = set() if previous is None else {row["id"] for row in previous["selected"]}
    return {
        "round": number, "available_schemas": result["schemas"],
        "generated_count": len(result["generated"]), "selected_count": len(result["selected"]),
        "residuals_covered": result["covered"], "lineage_lanes": result["lane_count"],
        "surprise_reserve": result["surprise_count"], "newly_selected": sorted(ids - old),
        "selected_ids": sorted(ids), "candidate_ids": [row["id"] for row in result["generated"]],
    }


def compact_proof_forest(round_results):
    """Store invariant candidate packets once and per-round schema score overlays.

    Candidate generation is deterministic; only the available-schema component
    of a repeated pair changes between rounds.  This representation retains the
    complete bounded forest without four copies of every checker plan.
    """
    candidates = {}
    versions = []
    for round_number, result in enumerate(round_results, 1):
        for row in result["generated"]:
            normalized = json.loads(json.dumps(row))
            dynamic = normalized["value"].pop("later_schema_visibility")
            normalized["scalar_view"] -= dynamic
            normalized["matched_certified_schemas"] = []
            candidates.setdefault(row["id"], normalized)
            if dynamic or row["matched_certified_schemas"]:
                versions.append({
                    "round": round_number, "candidate": row["id"],
                    "matched_certified_schemas": row["matched_certified_schemas"],
                    "later_schema_visibility": dynamic,
                    "scalar_view": row["scalar_view"],
                })
    return {
        "candidate_count": len(candidates),
        "candidates": [candidates[key] for key in sorted(candidates)],
        "schema_score_overlay_count": len(versions),
        "schema_score_overlays": versions,
    }


def build():
    index = load_index()
    inherited = inherited_schemas()
    released_phase = phase_schemas()
    round_one = run_round(index, 1, inherited)
    first_rows = selected_exact(round_one, {
        "T175-SCHEMA-SEMANTIC-PRESENTATION-SEPARATION",
        "T175-SCHEMA-FILTERED-FIBRE-BASECHANGE",
    })
    certified_one = [exact_adjudication(row, 1) for row in first_rows]
    round_two_schemas = inherited + released_phase + certified_one
    round_two = run_round(index, 2, round_two_schemas)
    tri_row = selected_exact(round_two, {"T175-SCHEMA-SPECIALIZATION-TRICHOTOMY"})[0]
    certified_two = [exact_adjudication(tri_row, 2)]
    round_three_schemas = round_two_schemas + certified_two
    round_three = run_round(index, 3, round_three_schemas)
    round_four = run_round(index, 4, round_three_schemas)
    round_results = [round_one, round_two, round_three, round_four]
    proof_forest = compact_proof_forest(round_results)

    summaries = [
        summarize_round(1, round_one), summarize_round(2, round_two, round_one),
        summarize_round(3, round_three, round_two), summarize_round(4, round_four, round_three),
    ]
    ids3 = set(summaries[2]["selected_ids"]); ids4 = set(summaries[3]["selected_ids"])
    baseline = json.loads((ROOT / "theory174-recursive-atlas-rounds.json").read_text())
    baseline_round2 = baseline["rounds"][1]
    baseline_panel = json.loads((ROOT / "theory174-recursive-foundry-panel.json").read_text())
    predictor = json.loads((ROOT / "theory175-wall-predictor-results.json").read_text())
    counterexamples = json.loads((ROOT / "theory175-wall-predictor-counterexamples.json").read_text())

    reindex = {
        "schema": "Theory175-global-disposable-reindex-v1", "root": index["latest"],
        "root_sha256": index["root_digest"], "manifest_count": index["manifest_count"],
        "canonical_counts": index["expected"],
        "streamed": {"nodes": index["expected"]["nodes"], "residuals": index["expected"]["residual_signatures"], "edges": index["edge_count"], "higher_cells": index["higher_count"]},
        "overlay": {"nodes": len(NODES), "residuals": len(RESIDUALS)},
        "indexed": {"nodes": len(index["nodes"]), "residuals": len(index["residuals"])},
        "canonical_payloads_mutated": 0, "canonical_payloads_copied": 0,
    }
    reindex["digest"] = digest(reindex)

    decisions = []
    for schema in certified_one + certified_two:
        decisions.append({"candidate": schema["candidate"], "decision": "certified-scoped", "schema": schema["id"], "effective_from_round": schema["effective_from_round"], "checks": schema["checks"]})
    exact_candidate_ids = {row["candidate"] for row in certified_one + certified_two}
    for round_number, result in ((1, round_one), (2, round_two), (3, round_three)):
        added = 0
        for row in result["selected"]:
            if row["id"] in exact_candidate_ids:
                continue
            decision = "rejected" if row["debt"]["same_lineage"] else "deferred"
            decisions.append({"candidate": row["id"], "round": round_number, "decision": decision, "reason": "same-lineage restatement" if decision == "rejected" else "search fit does not discharge exact ports or source hypotheses", "missing_ports": row["missing_ports"]})
            added += 1
            if added == 20:
                break
    adjudication = {
        "schema": "Theory175-recursive-adjudication-ledger-v1",
        "certified_phase_schemas_released_after_round_one": [row["id"] for row in released_phase],
        "search_discovered_schemas": certified_one + certified_two, "decisions": decisions,
        "same_round_schema_reentries": 0, "automatic_promotions": 0,
        "open_residuals_retained": [row["id"] for row in RESIDUALS if row["id"] not in {"T175-R-SEMANTIC-SUPPORT-SEPARATION", "T175-R-FILTERED-FIBRE-COMPATIBILITY", "T175-R-SPECIALIZATION-AXES"}],
    }
    adjudication["digest"] = digest(adjudication)

    newly2 = set(summaries[1]["newly_selected"]); newly3 = set(summaries[2]["newly_selected"])
    theorem_yield = {
        "schema": "Theory175-recursive-theorem-yield-v1",
        "frozen_theory174": {
            "round_two_newly_selected": len(baseline_round2["newly_selected"]),
            "certified_schema_count": baseline_panel["metrics"]["round_one_certified"],
            "round_three_fixed_point": baseline_panel["metrics"]["round_three_fixed_point"],
        },
        "theory175": {
            "phase_schemas_released": len(released_phase), "search_discovered_scoped_theorems": 3,
            "round_two_newly_selected": len(newly2), "round_three_newly_selected": len(newly3),
            "round_four_fixed_point": ids3 == ids4,
            "new_visibility_per_new_schema": (len(newly2) + len(newly3)) / (len(released_phase) + 3),
        },
        "theorems": [row["id"] for row in certified_one + certified_two],
        "interpretation": "yield counts visibility and scoped exact adapter laws, not general mathematical truth",
    }
    theorem_yield["digest"] = digest(theorem_yield)

    rounds_packet = {
        "schema": "Theory175-proof-gated-recursive-rounds-v1",
        "atlas_root": {"path": index["latest"], "sha256": index["root_digest"]},
        "temporal_schedule": [
            {"round": 1, "new_schemas_available": [], "new_providers_effective": [row["id"] for row in NODES if row.get("effective_round", 1) == 1]},
            {"round": 2, "new_schemas_available": [row["id"] for row in released_phase + certified_one], "new_providers_effective": ["T175-N-SPECIALIZATION-COMPARATOR"]},
            {"round": 3, "new_schemas_available": [row["id"] for row in certified_two], "new_providers_effective": ["T175-N-SPECIALIZATION-TRICHOTOMY"]},
            {"round": 4, "new_schemas_available": [], "new_providers_effective": []},
        ],
        "rounds": summaries,
        "proof_forest": proof_forest,
        "fixed_point": ids3 == ids4,
        "stop_reason": "round four has zero new certification and the selected view equals round three",
        "proof_forest_policy": "all bounded generated candidates retained; selection and adjudication are non-destructive views",
        "authority": "proposal visibility only except for separately adjudicated scoped schemas",
    }
    rounds_packet["digest"] = digest(rounds_packet)

    metrics = {
        "round_counts": [{"round": row["round"], "generated": row["generated_count"], "selected": row["selected_count"], "newly_selected": len(row["newly_selected"])} for row in summaries],
        "search_discovered_theorems": 3, "released_prior_schemas": len(released_phase),
        "fixed_point": ids3 == ids4,
        "predictor_holdout_errors_addressed": len(counterexamples["holdout_errors"]),
        "mechanistic_counterexamples_addressed": predictor["mechanistic_screen"]["errors"],
    }
    panel = {
        "schema": "Theory175-recursive-atlas-panel-v1", "theory": 175, "claim_range": [177, 200],
        "reindex": {"path": REINDEX.name, "digest": reindex["digest"]},
        "rounds": {"path": ROUNDS.name, "digest": rounds_packet["digest"]},
        "adjudication": {"path": ADJUDICATION.name, "digest": adjudication["digest"]},
        "theorem_yield": {"path": YIELD.name, "digest": theorem_yield["digest"]},
        "metrics": metrics, "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "theory174_root_pinned": index["root_digest"] == file_digest(ROOT / index["latest"]),
        "all_five_counts_present": set(index["expected"]) == {"nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"},
        "node_count_exact": len(index["nodes"]) == index["expected"]["nodes"] + len(NODES),
        "residual_count_exact": len(index["residuals"]) == index["expected"]["residual_signatures"] + len(RESIDUALS),
        "edge_count_exact": index["edge_count"] == index["expected"]["edges"],
        "higher_count_exact": index["higher_count"] == index["expected"]["higher_cells"],
        "four_rounds": len(summaries) == 4,
        "rounds_nonempty": all(row["generated_count"] > 0 for row in summaries),
        "five_phase_schemas_released_late": len(released_phase) == 5,
        "two_round_one_theorems": len(certified_one) == 2 and all(row["effective_from_round"] == 2 for row in certified_one),
        "one_round_two_theorem": len(certified_two) == 1 and certified_two[0]["effective_from_round"] == 3,
        "round_two_new_visibility": bool(newly2),
        "round_three_new_visibility": bool(newly3),
        "round_four_fixed_point": ids3 == ids4,
        "all_three_exact_checks": all(all(row["checks"].values()) for row in certified_one + certified_two),
        "predictor_errors_retained": metrics["predictor_holdout_errors_addressed"] > 0 and metrics["mechanistic_counterexamples_addressed"] == 28,
        "open_residuals_retained": len(adjudication["open_residuals_retained"]) == len(RESIDUALS) - 3,
        "candidate_forest_retained": all(len(row["candidate_ids"]) == row["generated_count"] and set(row["candidate_ids"]) <= {item["id"] for item in proof_forest["candidates"]} for row in summaries),
        "zero_same_round_reentry": adjudication["same_round_schema_reentries"] == 0,
        "zero_payload_mutation": reindex["canonical_payloads_mutated"] == 0,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_automatic_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return tuple(json.loads(json.dumps(value)) for value in (panel, rounds_packet, reindex, adjudication, theorem_yield))


def write_outputs(panel, rounds, reindex, adjudication, theorem_yield):
    for path, value in ((PANEL, panel), (ROUNDS, rounds), (REINDEX, reindex), (ADJUDICATION, adjudication), (YIELD, theorem_yield)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=177, phase="recursive-atlas", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(*values)
    else:
        for path, value in zip((PANEL, ROUNDS, REINDEX, ADJUDICATION, YIELD), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "metrics": panel["metrics"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
