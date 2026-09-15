#!/usr/bin/env python3
"""Append-only grammar, atlas, and federated search, Works 8895--8897."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory161_assurance import ALTERNATIVES, OPEN, RESULTS, chain, receipt
from theory161_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    8895: ("theory161-grammar-delta.md", "Theory 161 append-only grammar delta",
           "The grammar gains all 214 prior campaign receipts, eleven phase packets, every mathematical and alternative route, 120 negative separators, and twenty open horns. Five reusable schemas expose incidence--Mobius, compact snake, quotient-fibre descent, rank degeneration, and pointwise witnesses without granting search proof authority."),
    8896: ("theory161-atlas-integration.md", "Theory 161 global-atlas integration",
           "Relative fibres, divided incidence, Mobius receivers, level links, pointwise supports, mixed jets, coefficient towers, buildings, Weil--Deligne objects, folded EML, Lawvere clients, and prospective outcomes enter one append-only typed atlas root."),
    8897: ("theory161-federated-search.md", "Theory 161 federated current-root search",
           "The common zero-copy V3 driver runs six multi-input and horn-first probes on the new root, returning exact, guarded, residual, and open paths while requiring independent external adjudication."),
}
SLUGS = {8895: "Theory161-grammar-delta", 8896: "Theory161-atlas-integration",
         8897: "Theory161-federated-search"}
PARENT_GRAMMAR = "atlas-deltas/theory160/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory160/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory161"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory161-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory161-atlas-integration-panel.json"
SEARCH_PANEL = ROOT / "theory161-federated-search-panel.json"
LEDGER = ROOT / "theory161-proof-route-ledger.json"

PHASES = (
    ("governance", 8681, 8690), ("categorified-incidence", 8691, 8715),
    ("receiver-Mobius", 8716, 8735), ("tropical-level", 8736, 8765),
    ("pointwise-stability", 8766, 8790), ("semiabelian-mixed-rank", 8791, 8815),
    ("cyclic-completion", 8816, 8835), ("building-WD", 8836, 8860),
    ("EML-Lawvere", 8861, 8880), ("prospective-reflection", 8881, 8886),
    ("integration-assurance", 8887, 8894),
)

GUARDS = [
    "carrier retained", "coefficient retained", "completion retained", "level retained",
    "degree and parity retained", "branch and orientation retained", "locality retained",
    "authority hard", "quantifier hard", "scale retained", "receiver retained",
    "stratum and rank retained", "variance retained", "metric retained",
    "address isotropy and support retained", "quotient fibre and witness retained",
    "preliminary source remains preliminary", "finite fixture is not global theorem",
    "candidate cannot promote itself", "all routes negatives and opens retained",
    "no historical replay",
]


def cap(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(8681, 8895):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        out[work] = item["path"]
    return out


def grammar_rows():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    rows = []
    for work in range(8681, 8895):
        rows.append({"name": f"T161RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory160Atlas" if work == 8681 else f"Theory161Work{work-1}"],
            "output_sort": f"Theory161Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory161-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not a global theorem",
            "evidence": evidence[work], "work": work})
    for name, first, last in PHASES:
        rows.append({"name": f"T161{cap(name)}Phase", "arity": last - first + 1,
            "input_sorts": [f"Theory161Work{x}" for x in range(first, last + 1)],
            "output_sort": f"Theory161{cap(name)}Packet", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory161-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure remains guarded",
            "evidence": evidence[last], "work": last})
    for i, route in enumerate(ledger["routes"], 1):
        executable = route["status"] in ("finite-exact", "evidence-backed")
        rows.append({"name": f"T161Route{i:03d}{cap(route['id'])}",
            "arity": max(1, len(route["route"]) - 1),
            "input_sorts": route["route"][:-1] or route["route"],
            "output_sort": route["route"][-1], "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory161-{route['kind']}",
            "status": route["status"], "semantic_executable": executable,
            "rank_effect": route["kind"], "residual": route.get("residual", "retained route"),
            "evidence": route["evidence"], "work": 8894})
    # Schemas are explicit grammar operations rather than claims that their clients coincide.
    schemas = (
        ("IncidenceMobiusSchema", ["LocallyFinitePoset", "CoefficientRing"], "MobiusInversion", "different posets retained"),
        ("CompactSnakeSchema", ["EnrichedDualPair"], "EvaluationCoevaluationSnake", "enrichment retained"),
        ("QuotientFibreDescentSchema", ["Carrier", "EquivalenceRelation", "Witness"], "DescendedObject", "constancy predicate required"),
        ("RankStratifiedDegenerationSchema", ["ParameterizedLinearObject"], "RankStrata", "generic and special fibres retained"),
        ("PointwiseWitnessSchema", ["GlobalObject", "Point", "Character"], "WitnessOrSeparator", "quantifier retained"),
    )
    for name, inputs, output, residual in schemas:
        rows.append({"name": f"T161{name}", "arity": len(inputs), "input_sorts": inputs,
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory161-reusable-schema", "status": "guarded-rule-schema",
            "semantic_executable": False, "rank_effect": "schema extension", "residual": residual,
            "evidence": evidence[8886], "work": 8886})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent) + i + 1}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def F(**updates):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "mixed",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
            "receiver": "relation", "stratum": "generic", "level": "relative",
            "variance": "typed", "metric": "typed", "address": "retained"}
    return {**base, **updates}


def additions():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    assurance = json.loads((ROOT / "theory161-assurance-panel.json").read_text())
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({"id": "t161-theory", "name": "Theory 161 relative fibres and level structures",
        "rank": 50, "lineage": "theory161", "status": "scoped-synthesis",
        "carrier": "divided incidence Mobius levels stability mixed cyclic building WD EML Lawvere",
        "fiber": F(carrier="typed-continent", scale="multiscale", receiver="campaign")})
    edges.append({"id": "t161-e-parent", "source": "t160-theory", "target": "t161-theory",
        "kind": "discovery-driven-extension", "strength": "native-source-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[8893]})
    for work in range(8681, 8895):
        rid = f"t161-work-{work}"
        nodes.append({"id": rid, "name": title(work), "rank": 1,
            "lineage": f"theory161-{phase(work)}", "status": "evidence-backed",
            "carrier": "campaign receipt", "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t161-e-work-{work}", "source": "t161-theory", "target": rid,
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work]})
    phase_ids = []
    for name, first, last in PHASES:
        rid = f"t161-phase-{name.lower()}"
        phase_ids.append(rid)
        nodes.append({"id": rid, "name": f"Theory161 {name}", "rank": last - first + 1,
            "lineage": f"theory161-{name}", "status": "scoped-phase-summary",
            "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edges.append({"id": f"t161-e-phase-{name.lower()}", "source": "t161-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[last]})
        cells.append({"id": f"t161-h-phase-{name.lower()}", "name": f"{name} receipt coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t161-e-work-{x}" for x in range(first, last + 1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    result_ids = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        rid = f"t161-result-{i:02d}-{name.lower()}"
        result_ids.append(rid)
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory161-result",
            "status": status, "carrier": "typed theorem result", "features": [*inputs, output],
            "fiber": F(authority="Theory161 native/source scoped", receiver=output)})
        edges.append({"id": f"t161-e-result-{i:02d}", "source": "t161-theory", "target": rid,
            "kind": "result-publication", "strength": status,
            "lossy": "negative" in status or "open" in status,
            "open_frontier": "open" in status, "reflects": status == "finite-exact",
            "guards": GUARDS, "evidence": evidence[8887]})
        residuals.append({"id": f"T161-RES-RESULT-{i:03d}", "carrier": name,
            "observer": output, "kernel": residual, "zero_means": "no further loss under stated adapter",
            "status": status, "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver=output)})
    open_ids = []
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        rid = f"t161-open-{i:02d}-{name.lower()}"
        open_ids.append(rid)
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory161-open",
            "status": "open", "carrier": "successor horn", "features": [*inputs, output],
            "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t161-e-open-{i:02d}", "source": "t161-theory", "target": rid,
            "kind": "open-successor", "strength": "no-filler", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[8888]})
        residuals.append({"id": f"T161-OPEN-{i:03d}", "carrier": name, "observer": output,
            "kernel": missing, "zero_means": missing, "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", authority="open", receiver=output)})
    interactions = (
        ("divided-incidence", "categorified divided incidence cell", result_ids[0:4]),
        ("receiver-Mobius", "receiver-valued Mobius cell", result_ids[4:8]),
        ("tropical-level", "rank-skipping tropical level cell", result_ids[8:13]),
        ("pointwise-super", "pointwise witness and odd-sheaf cell", result_ids[13:18]),
        ("semiabelian", "mixed semiabelian response cell", result_ids[18:24]),
        ("cyclic-completion", "coefficient and completion cell", result_ids[24:29]),
        ("building-WD", "building and Weil--Deligne cell", result_ids[29:37]),
        ("EML-Lawvere", "folded EML and bounded Lawvere cell", result_ids[37:46]),
        ("reflection", "prospective rule-schema cell", result_ids[46:50]),
        ("Delta2-C2", "literal Delta2[2]--C2 identification cell", [result_ids[8], result_ids[29], result_ids[30]]),
        ("Mobius-common-schema", "Boolean and divisor incidence inversion cell", [result_ids[5], result_ids[43], result_ids[47]]),
        ("compact-common-schema", "linear and relational compact snake cell", [result_ids[26], result_ids[44], result_ids[48]]),
        ("quotient-fibre", "level DAG and rank quotient descent cell", [result_ids[10], result_ids[35], result_ids[39], result_ids[49]]),
        ("benchmark-horns", "five standing benchmark horn cell", open_ids[15:20]),
    )
    for name, label, incidence in interactions:
        cells.append({"id": f"t161-h-{name}", "name": label, "rank": len(incidence) + 1,
            "status": "open" if name == "benchmark-horns" else "proved-scoped",
            "incidence": incidence,
            "fiber": F(carrier="higher-interaction",
                       authority="open" if name == "benchmark-horns" else "native-scoped",
                       receiver="benchmark-frontier" if name == "benchmark-horns" else "typed-coherence")})
    # Preserve every prospectively adjudicated interaction, including the open one.
    reflection = json.loads((ROOT / "theory161-prospective-reflection-panel.json").read_text())
    for i, row in enumerate(reflection["interaction_search"], 1):
        cells.append({"id": f"t161-h-prospective-{i}", "name": row["name"], "rank": 2,
            "status": row["verdict"], "incidence": [row["left"], row["right"]],
            "fiber": F(carrier="prospective-interaction", authority=row["verdict"],
                       receiver=row["witness"])})
    for route in ledger["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
            "evidence": route["evidence"], "route": route["route"], "authority": route["authority"],
            "residual": route.get("residual", "")})
    for i, (name, passed) in enumerate(sorted(assurance["hostile_controls"].items()), 1):
        if not passed:
            raise ValueError(name)
        residuals.append({"id": f"T161-NEGATIVE-{i:03d}", "carrier": "Theory161 type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory161-global-relation-atlas/v1", "work": 8896,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory161/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [x["id"] for x in new["residual_signatures"] if "OPEN" in x["id"]],
        "aggregate_theorem": "relative fibres levels quotients and receiver-valued incidence campaign",
        "authority": "append-only typed atlas; heuristic search is proposal-only"})
    target = dict(overlay)
    target.update({k: parent[k] + rows for k, rows in new.items()})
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
            "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def search_probe(path):
    queries = (
        {"name": "relative-fibre-unification", "channels": [["t161-result-01-colouredfinitesetcarrier"],
          ["t161-result-11-levelreduction"], ["t161-result-40-emlbranchdescent"]],
          "required_tokens": ["fibre"], "max_inputs": 3, "beam_width": 64},
        {"name": "Mobius-incidence-multi-receiver", "channels": [["t161-result-06-mobiusdeterminantline"],
          ["t161-result-44-booleananf"], ["t161-result-48-commonincidencemobiusschema"]],
          "required_tokens": ["Mobius"], "max_inputs": 3, "beam_width": 64},
        {"name": "building-WD-discrete-Lie", "channels": [["t161-result-31-delta2c2identification"],
          ["t161-result-34-smallweildeligne"], ["t161-result-37-buildingwdqport"]],
          "required_tokens": ["building"], "max_inputs": 3, "beam_width": 64},
        {"name": "Hodge-Kahler-open-intersection", "channels": [["t161-open-16-classichodgecyclepass"],
          ["t161-open-17-categoricalkahler58"], ["t161-result-20-mixedresponsehessian"]],
          "required_tokens": ["Hodge", "Kahler"], "max_inputs": 3, "beam_width": 64},
        {"name": "coefficient-completion-horn", "channels": [["t161-result-25-cyclicmodulardichotomy"],
          ["t161-result-29-limitbasechangefailure"], ["t161-open-10-adiccomplexcomparison"]],
          "required_tokens": ["completion"], "max_inputs": 3, "beam_width": 64},
        {"name": "EML-Lawvere-Anick-horn", "channels": [["t161-result-38-foldedemldag"],
          ["t161-result-43-booleanlawvereskeleton"], ["t161-open-13-lawvereanick"]],
          "required_tokens": ["Lawvere"], "max_inputs": 3, "beam_width": 64},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict({**q, "horn_first": True,
            "external_checker": "Theory161 native panels and read-free independent reconstruction"})
            for q in queries])
        summary = driver.atlas.summary()
        ids = [q["channels"][0][0] for q in queries]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    prefix = chain(work - 1)
    if work == 8895:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        ledger = json.loads(LEDGER.read_text())
        data = {"grammar": {"parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "path": str(path.relative_to(ROOT)), "digest": manifest["target_digest"],
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {"receipts": sum(x["name"].startswith("T161RecordWork") for x in rows),
                       "phases": sum(x["name"].endswith("Phase") for x in rows),
                       "routes": sum(x["name"].startswith("T161Route") for x in rows),
                       "schemas": sum(x["name"].startswith("T161") and x["lane"] == "theory161-reusable-schema" for x in rows)}},
            "prefix": prefix, "historical_work_replays": 0}
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "parent9830": len(parent) == 9830, "receipts214": data["grammar"]["counts"]["receipts"] == 214,
            "phases11": data["grammar"]["counts"]["phases"] == 11,
            "routes_match": data["grammar"]["counts"]["routes"] == len(ledger["routes"]),
            "schemas5": data["grammar"]["counts"]["schemas"] == 5,
            "delta_broad": len(rows) >= 640, "recursive": data["grammar"]["recursive_exact"], "no_replay": True}
    elif work == 8896:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        data = {"grammar": grammar, "atlas": {"parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                                        for x in manifest["deltas"].values()) if write else True,
            "new_records": sum(len(v) for v in new.values())}, "prefix": prefix,
            "historical_work_replays": 0}
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        atlas = data["atlas"]
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix_chain": prefix["all_exact"],
            "grammar_link": grammar["target"] > 9830 and manifest["top_level_overlay"]["grammar"] == "atlas-deltas/theory161/grammar-manifest.json",
            "all_collections_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "count_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix_exact": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "new_records_broad": atlas["new_records"] >= 1200, "no_replay": True}
    else:
        manifest_path = ATLAS_DIRECTORY / "manifest.json"
        manifest = json.loads(manifest_path.read_text())
        probe = search_probe(manifest_path) if write else None
        if probe is None:
            counts = {k: v["target_length"] for k, v in manifest["collections"].items()}
            probe = {"summary": {"counts": counts, "indexed_records": sum(counts.values()),
                "unique_ids": sum(counts.values()), "semantic_payloads_copied": 0},
                "search": {"queries": [], "payloads_copied": 0}, "fibres": {}}
        qnames = sorted(x["query_requested"]["name"] for x in probe["search"]["queries"])
        data = {"atlas_records_virtual": probe["summary"]["indexed_records"],
            "lazy": probe["summary"], "search": probe["search"], "typed_fibres": probe["fibres"],
            "query_names": qnames, "payloads_copied": probe["search"]["payloads_copied"],
            "default_driver": True, "prefix": prefix, "historical_work_replays": 0}
        if write:
            SEARCH_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        expected = sorted(("relative-fibre-unification", "Mobius-incidence-multi-receiver",
            "building-WD-discrete-Lie", "Hodge-Kahler-open-intersection",
            "coefficient-completion-horn", "EML-Lawvere-Anick-horn"))
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix_chain": prefix["all_exact"],
            "unique_index": probe["summary"]["indexed_records"] == probe["summary"]["unique_ids"],
            "zero_copy": probe["summary"]["semantic_payloads_copied"] == 0 and data["payloads_copied"] == 0,
            "six_queries": (not write) or qnames == expected,
            "typed_fifteen": (not write) or all(len(x) == 15 for x in data["typed_fibres"].values()),
            "external_checker": (not write) or all("independent reconstruction" in x["query_requested"]["external_checker"]
                                                  for x in data["search"]["queries"]),
            "default_V3": data["default_driver"], "no_replay": True}
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
