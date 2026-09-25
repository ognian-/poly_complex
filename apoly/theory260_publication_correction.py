"""Append-only correction of one Theory260 declaration; never rewrites v1.

The native receiver and frozen planner are unchanged. Importing this module
does not publish anything. build() is an explicit publication operation and
must only be invoked by the main agent after review.
"""
from copy import deepcopy
from hashlib import sha256
import json

from atlas_delta_adapter import canonical, digest_value
from theory154_atlas import fast_materialize
from theory253_global_index import grammar_chain
from theory257_adjudication import ROOT, file_sha, install, json_data


PARENT_V1 = {
    "atlas": "atlas-deltas/theory260/atlas/manifest.json",
    "grammar": "atlas-deltas/theory260/grammar-manifest.json",
    "coordinates": "theory260-coordinate-delta.json",
    "registry": "adjudication/theory260/operational-records-v1.jsonl.gz",
}
CURRENT_V2 = {
    **PARENT_V1,
    "atlas": "atlas-deltas/theory260/atlas/manifest-v2.json",
    "grammar": "atlas-deltas/theory260/grammar-manifest-v2.json",
}
PUBLICATION_V2 = "theory260-publication-v2.json"
GRAMMAR_DELTA_V2 = "atlas-deltas/theory260/grammar-correction-v2.jsonl"
LIVE_V2 = {"entrypoint": "apoly/theory260_live_search_v2.py", "class": "AtlasConstructiveCurrentSearch"}
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
EVIDENCE = "theory260-publication-correction.md"
RECEIVER = "apoly/theory260_receivers.py"
RECEIVER_SHA256 = "5113d292f832c38c396ac5c54d82002e6ecf33c0bfef78e03e94ffe2442d11e3"
V1_MANIFEST_SHA256 = {
    "atlas": "4af42f0d36f68712fc226c32ab3e31b9ca6c52eccb76cdf7f1e715616d8facab",
    "grammar": "234f8cc33dad51bb7d532a07120e545e7263298578c7bf5190d2e74c0a9a2e60",
    "coordinates": "59c7301b7eb49105a138c5899875293d34dc4e1e507bca6c636d182835e9dfff",
}


def load(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT / path)}


def seal(value):
    return {**value, "digest": digest_value(value)}


def correction_metadata():
    return {
        "id": "Theory260FormalJetInputBindingCorrection-v2",
        "rejected_old_production": "P44384",
        "rejected_old_input_sorts": ["SimpleRootPolynomial", "ZeroConstantSeries"],
        "replacement_production": "P44393",
        "replacement_input_sorts": ["TruncatedFormalJet", "ZeroConstantSeries"],
        "reason": "The named substitution receiver consumes truncated coefficients, not a polynomial/root packet.",
        "rejection_scope": "old native input binding only; not the finite formal-substitution theorem or receiver",
        "old_record_retained_unchanged": True,
        "receiver_unchanged": True,
        "planner_rule_library_unchanged": True,
        "semantic_execution_authority_added": False,
        "automatic_promotions": 0,
        "evidence": EVIDENCE,
    }


def corrected_declaration():
    guards = [
        "automatic_promotions=0",
        "manual packing of the exact two supplied series; no source-text or polynomial-to-coefficient inference",
        "both input coefficient tags are Q; entries are exact integers or rational strings, not floats or booleans",
        "both inputs declare the same integer order N with 0<=N<=32",
        "both supplied coefficient arrays have exactly N+1 entries; different precisions require a separately reviewed common truncation",
        "ZeroConstantSeries.coefficients[0]=0",
        "retain the supplied coefficient order: entry k is the coefficient of t^k",
        "output is f(parameter(t)) modulo t^(N+1), not a parameter inverse, analytic continuation, or simple-root solver",
        "rejected input is not a mathematical nonexistence conclusion",
    ]
    packing = {
        "coefficient": {
            "constant": "Q",
            "require_equal_to": ["TruncatedFormalJet.coefficient", "ZeroConstantSeries.coefficient"],
        },
        "coefficients": {"copy_from": "TruncatedFormalJet.coefficients", "preserve_order": True},
        "parameter": {"copy_from": "ZeroConstantSeries.coefficients", "preserve_order": True},
        "order": {"copy_from": "TruncatedFormalJet.order", "require_equal_to": "ZeroConstantSeries.order"},
    }
    return {
        "id": "P44393",
        "name": "Theory260[formal-jet-substitution-corrected-input-binding]",
        "arity": 2,
        "input_sorts": ["TruncatedFormalJet", "ZeroConstantSeries"],
        "output_sort": "ComposedFormalJet",
        "guards": guards,
        "status": "main-adjudicated declaration correction for unchanged exact finite receiver",
        "residual": "No generic atlas binding or polynomial-to-jet producer is admitted by this correction.",
        "semantic_executable": False,
        "executor": None,
        "evidence": EVIDENCE,
        "corrects_production": "P44384",
        "correction": correction_metadata(),
        "native_input_fields": ["coefficient", "coefficients", "parameter", "order"],
        "input_role_fields": {
            "TruncatedFormalJet": ["coefficient", "coefficients", "order"],
            "ZeroConstantSeries": ["coefficient", "coefficients", "order"],
        },
        "manual_input_packing": packing,
        "manual_native_api": {
            "path": RECEIVER,
            "entrypoint": "construct",
            "kind": "formal_jet_reparameterization",
            "invocation": "construct('formal_jet_reparameterization', packed_payload)",
            "result_statuses": ["constructed", "rejected"],
            "packing": packing,
            "requires": "manual review of the same supplied coefficient arrays and shared order before packing",
        },
        "sort_authority": "explicit abstract input roles and manual packet description; no automatic execution binding",
        "automatic_promotions": 0,
    }


def verify_receiver_contract():
    """Small necessary checks of the exact existing receiver; no publication."""
    from theory260_receivers import construct
    if file_sha(ROOT / RECEIVER) != RECEIVER_SHA256:
        raise ValueError("receiver changed; review the correction's packet contract again")
    base = {"coefficient": "Q", "coefficients": [2, 3, 5, 7],
            "parameter": [0, 1, 2, 0], "order": 3}
    positive = construct("formal_jet_reparameterization", base)
    assert positive["status"] == "constructed"
    assert positive["coefficients"] == ["2", "3", "11", "27"]
    zero = construct("formal_jet_reparameterization",
                     {"coefficient": "Q", "coefficients": [4], "parameter": [0], "order": 0})
    assert zero["status"] == "constructed" and zero["coefficients"] == ["4"]
    hostile = {
        "nonzero_parameter_constant": {**base, "parameter": [1, 1, 2, 0]},
        "wrong_jet_length": {**base, "coefficients": [2, 3, 5]},
        "wrong_parameter_length": {**base, "parameter": [0, 1, 2]},
        "changed_shared_order_without_truncation": {**base, "order": 2},
        "wrong_coefficient": {**base, "coefficient": "Z"},
        "order_out_of_cap": {**base, "order": 33},
        "floating_entry": {**base, "coefficients": [2, 3.0, 5, 7]},
        "polynomial_not_coefficients": {"coefficient": "Q", "polynomial": [[0, 1, 1]],
                                        "parameter": [0, 1], "order": 1},
    }
    outcomes = {}
    for name, payload in hostile.items():
        result = construct("formal_jet_reparameterization", payload)
        assert result["status"] == "rejected", (name, result)
        outcomes[name] = {"status": result["status"], "reason": result["reason"],
                          "input_digest": result["input_digest"]}
    return {
        "authority": "exact checks on the unchanged supplied-input receiver, not new execution authority",
        "receiver": pin(RECEIVER),
        "positive_input": base,
        "positive_output_coefficients": positive["coefficients"],
        "positive_input_digest": positive["input_digest"],
        "zero_order_output_coefficients": zero["coefficients"],
        "hostile_controls": outcomes,
        "automatic_promotions": 0,
    }


def build():
    """Publish only fresh v2 files. Main-agent approval is required before calling."""
    for kind, expected in V1_MANIFEST_SHA256.items():
        if file_sha(ROOT / PARENT_V1[kind]) != expected:
            raise ValueError("published v1 parent changed: " + kind)
    before = {path: file_sha(ROOT / path) for path in PARENT_V1.values()}
    before["theory260-publication.json"] = file_sha(ROOT / "theory260-publication.json")
    witnesses = verify_receiver_contract()
    evidence_pin = pin(EVIDENCE)
    parent_grammar, _ = grammar_chain(ROOT, PARENT_V1["grammar"])
    assert len(parent_grammar) == 44392
    old = next(row for row in parent_grammar if row["id"] == "P44384")
    assert old["input_sorts"] == ["SimpleRootPolynomial", "ZeroConstantSeries"]
    assert old["manual_native_api"] == {
        "path": RECEIVER, "entrypoint": "construct", "kind": "formal_jet_reparameterization"}
    assert old["semantic_executable"] is False and old["executor"] is None
    declaration = corrected_declaration()
    assert not any(row["id"] == declaration["id"] for row in parent_grammar)
    grammar_rows = parent_grammar + [declaration]
    raw = (canonical({"ordinal": len(parent_grammar), "payload": declaration}) + "\n").encode()
    grammar_manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_V1["grammar"],
        "parent_manifest_sha256": file_sha(ROOT / PARENT_V1["grammar"]),
        "parent_length": len(parent_grammar), "parent_target_digest": digest_value(parent_grammar),
        "delta_path": GRAMMAR_DELTA_V2, "delta_sha256": sha256(raw).hexdigest(),
        "delta_length": 1, "target_length": len(grammar_rows), "target_digest": digest_value(grammar_rows),
        "declaration_corrections": [correction_metadata()], "automatic_promotions": 0,
    }
    parent = fast_materialize(PARENT_V1["atlas"])
    parent_ids = {row["id"] for row in parent["nodes"]}
    assert "t260-formal-jet-substitution" in parent_ids
    node_id = "t260-formal-jet-substitution-input-correction-v2"
    edge_id = "t260-e-formal-jet-substitution-input-correction-v2"
    assert node_id not in parent_ids
    new = {collection: [] for collection in COLLECTIONS}
    new["nodes"].append({
        "id": node_id, "name": "Formal substitution input-role correction",
        "rank": 1, "lineage": "theory260", "carrier": EVIDENCE,
        "receiver": "truncated rational formal substitution with exact shared-order inputs",
        "status": "main-adjudicated append-only binding correction; unchanged receiver",
        "grammar_production": "P44393", "correction": correction_metadata(),
        "guards": declaration["guards"], "automatic_promotions": 0,
        "fiber": {"coefficient": "Q", "authority": "declaration correction, no new theorem or execution authority",
                  "domain": "two explicit supplied truncated series at the same order N, 0<=N<=32",
                  "grading": "coefficient position k is formal t-degree k; no analytic degree claim"},
    })
    new["edges"].append({
        "id": edge_id, "source": node_id, "target": "t260-formal-jet-substitution",
        "kind": "corrects-native-input-binding-not-mathematical-theorem",
        "strength": "exact declared packet correction", "evidence": EVIDENCE,
        "old_production": "P44384", "replacement_production": "P44393",
        "guards": declaration["guards"], "automatic_promotions": 0,
    })
    for collection in COLLECTIONS:
        assert len({row["id"] for row in parent[collection] + new[collection]}) == len(parent[collection]) + len(new[collection])
    overlay = deepcopy(load(PARENT_V1["atlas"])["top_level_overlay"])
    overlay.update({
        "identifier": "Coh_poly/Theory260-composable-receivers/v2",
        "parent": PARENT_V1["atlas"], "grammar": CURRENT_V2["grammar"],
        "aggregate_theorem": "Composable finite receivers, exact profunctor and cochain comparisons, and bounded explicit-input construction programs; enriched and native geometric frontiers remain guarded.",
        "new_counts": {c: len(new[c]) for c in COLLECTIONS},
        "global_counts": {c: len(parent[c]) + len(new[c]) for c in COLLECTIONS},
        "declaration_corrections": list(overlay.get("declaration_corrections", [])) + [correction_metadata()],
        "rejected_native_bindings": list(overlay.get("rejected_native_bindings", [])) + [{
            "production": "P44384", "replacement": "P44393", "scope": "SimpleRootPolynomial input role only",
            "history_preserved": True, "evidence": EVIDENCE}],
    })
    # V1's live wrapper is itself retained because published smoke/closure
    # artifacts pin it. The root supplies a separate v2 current-surface class.
    previous_live = overlay.get("active_search", {}).get("entrypoint")
    overlay["active_search"] = {
        **overlay.get("active_search", {}), **LIVE_V2,
        "parent_live_entrypoint": previous_live,
        "postheldout_live_hardening": pin(LIVE_V2["entrypoint"]),
        "current_surface": CURRENT_V2,
        "declaration_correction_only": True,
        "frozen_experiment_unchanged": True,
    }
    target = {**overlay, **{c: parent[c] + new[c] for c in COLLECTIONS}}
    deltas, collections, atlas_raw = {}, {}, {}
    for c in COLLECTIONS:
        length = len(parent[c])
        segment = "".join(canonical({"collection": c, "ordinal": length + i, "payload": row}) + "\n"
                          for i, row in enumerate(new[c])).encode()
        path = f"atlas-deltas/theory260/atlas/{c}-correction-v2.jsonl"
        atlas_raw[path] = segment
        deltas[c] = {"path": path, "file_sha256": sha256(segment).hexdigest(), "record_count": len(new[c])}
        collections[c] = {"parent_length": length, "delta_length": len(new[c]),
                          "target_length": length + len(new[c]), "target_collection_digest": digest_value(target[c])}
    atlas_manifest = {
        "format_version": 2, "parent_manifest": PARENT_V1["atlas"],
        "parent_manifest_sha256": file_sha(ROOT / PARENT_V1["atlas"]),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target),
    }
    # All content is prepared and verified before the first append-only write.
    install(GRAMMAR_DELTA_V2, raw)
    install(CURRENT_V2["grammar"], json_data(grammar_manifest))
    for path, segment in atlas_raw.items():
        install(path, segment)
    install(CURRENT_V2["atlas"], json_data(atlas_manifest))
    assert digest_value(fast_materialize(CURRENT_V2["atlas"])) == atlas_manifest["target_semantic_digest"]
    reconstructed, _ = grammar_chain(ROOT, CURRENT_V2["grammar"])
    assert reconstructed == grammar_rows and reconstructed[:-1] == parent_grammar
    assert all(file_sha(ROOT / path) == original for path, original in before.items())
    receipt = seal({
        "schema": "Theory260CurrentPublication-v2",
        "parent_publication": pin("theory260-publication.json"),
        **{kind: pin(CURRENT_V2[kind]) for kind in ("atlas", "grammar", "coordinates")},
        "registry": pin(CURRENT_V2["registry"]), "correction": correction_metadata(),
        "correction_argument": evidence_pin, "receiver_contract_checks": witnesses,
        "v1_prefixes_preserved": True, "grammar_added": 1,
        "atlas_added": {c: len(new[c]) for c in COLLECTIONS}, "automatic_promotions": 0,
        "scope": "one input-role correction and current aggregate description; no receiver change or execution promotion",
    })
    install(PUBLICATION_V2, json_data(receipt))
    return {"publication": PUBLICATION_V2, "grammar": CURRENT_V2["grammar"],
            "atlas": CURRENT_V2["atlas"], "new_production": "P44393",
            "grammar_count": len(grammar_rows), "global_counts": overlay["global_counts"],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
