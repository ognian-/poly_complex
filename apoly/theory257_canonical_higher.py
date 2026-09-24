"""Source-role review of exactly 187 canonical higher-cell declarations.

Higher incidence is an addressed collection of boundaries/inputs, not a proof
of coherence. This module keeps each actual boundary, its native port debts,
the origin constructor and available source operands without executing it.
"""
from __future__ import annotations
import ast
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re
import time

from theory257_adjudication import digest, selected
from theory257_role_kernels import ROOT, SnapshotSources, require, dict_fields, literal_environment

ATLAS = "evidence/Relative-presentation-descent-promoted-atlas-v1.json"
ALLOCATION = "adjudication/theory257/canonical-higher-allocation-v1.json"
GENERATORS = {
    "Astra-generative-correspondence-relation": "astra_generative_correspondence_relation_atlas",
    "exact-cotangent-relation": "exact_cotangent_relation_atlas",
    "nonconjugate-multiplihedron-relation": "nonconjugate_multiplihedron_relation_atlas",
    "canonical-comparison-relation": "canonical_comparison_relation_atlas",
    "equivariant-painted-prism-relation": "equivariant_painted_prism_relation_atlas",
    "transverse-extension-promoted": "transverse_extension_promoted_atlas",
    "stratified-extension-promoted": "stratified_extension_promoted_atlas",
    "coxeter-lyapunov-incidence-promoted": "coxeter_lyapunov_incidence_promoted_atlas",
    "reflected-matrix-tropical-promoted": "reflected_matrix_tropical_promoted_atlas",
    "controlled-decomposition-promoted": "controlled_decomposition_promoted_atlas",
    "Krasner-residual-promoted": "krasner_residual_promoted_atlas",
    "cyclotomic-transfer-promoted": "cyclotomic_transfer_promoted_atlas",
    "multilevel-Mackey-promoted": "multilevel_mackey_promoted_atlas",
    "elliptic-adaptive-promoted": "elliptic_adaptive_promoted_atlas",
    "Schubert-Bott-promoted": "schubert_bott_promoted_atlas",
    "Retrospective-wave-one-promoted": "retrospective_wave_one_promoted_atlas",
    "Retrospective-wave-two-promoted": "retrospective_wave_two_promoted_atlas",
    "Retrospective-wave-three-promoted": "retrospective_wave_three_promoted_atlas",
    "Natural-correspondence-promoted": "natural_correspondence_promoted_atlas",
    "Toric-observer-Kan-promoted": "toric_observer_kan_promoted_atlas",
    "Coefficiented-native-lift-promoted": "coefficiented_native_lift_promoted_atlas",
    "Nonlinear-coefficiented-descent-promoted": "nonlinear_coefficiented_descent_promoted_atlas",
    "Valuation-coset-promoted": "valuation_coset_promoted_global_relation",
    "Valued-apartment-promoted": "valued_apartment_global_relation_ingestion",
    "Witt-Cech-promoted": "witt_cech_global_relation_ingestion",
    "Relative-strategy-promoted": "relative_strategy_global_ingestion",
    "Relative-handle-promoted": "relative_handle_campaign_close",
    "Relative-presentation-descent-promoted": "relative_presentation_descent_close",
}
EARLY = {"h": "monodromy_residual_envelope", "dH": "stacky_descent_ranked_atlas",
         "tH": "homotopy_descent_global_atlas", "nH": "dirichlet_stasheff_relation_atlas",
         "rjH": "response_jet_forest_relation_atlas", "gpiH": "grove_plucker_relation_atlas",
         "gncH": "generative_nested_grove_relation_atlas"}


def walk_values(value, pointer=""):
    yield pointer, value
    if isinstance(value, dict):
        for key, item in value.items():
            escaped = str(key).replace("~", "~0").replace("/", "~1")
            yield from walk_values(item, pointer + "/" + escaped)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from walk_values(item, pointer + "/" + str(i))


def identifier_pattern(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return re.escape(node.value)
    if isinstance(node, ast.JoinedStr):
        return "".join(re.escape(x.value) if isinstance(x, ast.Constant) else ".+" for x in node.values)
    return None


class CanonicalHigher:
    def __init__(self, root=ROOT):
        self.s = SnapshotSources(root)
        self.arrays = {}
        self.trees = {}
        self.input_cache = {}
        self.ids = set(self.s.data(ALLOCATION)["record_ids"])
        require(len(self.ids) == 187, "canonical higher allocation changed")

    def atlas_at(self, path):
        data = self.s.data(path)
        if "higher_cells" in data:
            return data, ""
        if isinstance(data.get("atlas"), dict) and "higher_cells" in data["atlas"]:
            return data["atlas"], "/atlas"
        return None, None

    def index(self, path, collection):
        key = path, collection
        if key not in self.arrays:
            data, prefix = self.atlas_at(path)
            require(data is not None and collection in data, "missing native atlas collection")
            result = {}
            for i, row in enumerate(data[collection]):
                require(row["id"] not in result, "duplicate native incidence ID")
                result[row["id"]] = (row, self.s.ref(path, json_pointer=f"{prefix}/{collection}/{i}"))
            self.arrays[key] = result
        return self.arrays[key]

    def ancestry(self, payload):
        path, seen, refs = ATLAS, set(), []
        while True:
            require(path not in seen, "cyclic native ancestry")
            seen.add(path)
            found, ref = self.index(path, "higher_cells")[payload["id"]]
            require(digest(found) == digest(payload), "inherited higher declaration changed")
            refs.append(ref)
            data, _ = self.atlas_at(path)
            parent = data.get("parent")
            if not isinstance(parent, str) or not parent.endswith(".json"):
                break
            older, _ = self.atlas_at(parent)
            if older is None or payload["id"] not in self.index(parent, "higher_cells"):
                break
            path = parent
        return path, refs

    def generator(self, origin, payload):
        prefix = next((x for x in EARLY if re.fullmatch(re.escape(x) + r"\d+", payload["id"])), None)
        if prefix:
            stem = EARLY[prefix]
        else:
            key = Path(origin).name.removesuffix("-atlas-v1.json")
            require(key in GENERATORS, "native generator not reviewed")
            stem = GENERATORS[key]
        path = f"apoly/{stem}.py"
        if path not in self.trees:
            self.trees[path] = ast.parse(self.s.text(path))
        tree = self.trees[path]
        sites = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields and {"id", "name", "rank", "incidence", "status"} <= fields.keys():
                pattern = identifier_pattern(fields["id"])
                if pattern and re.fullmatch(pattern, payload["id"]):
                    sites.append({"line": node.lineno, "native_constructor": ast.unparse(node)})
            if isinstance(node, (ast.Tuple, ast.List)) and node.elts:
                first = node.elts[0]
                if isinstance(first, ast.Constant) and first.value == payload["id"]:
                    sites.append({"line": node.lineno, "literal_origin_arguments": ast.literal_eval(node)})
        # Some tables allocate ID by enumeration and name by a literal tuple.
        if not sites:
            for node in ast.walk(tree):
                if isinstance(node, (ast.Tuple, ast.List)) and any(isinstance(x, ast.Constant) and x.value == payload["name"] for x in node.elts):
                    try:
                        sites.append({"line": node.lineno, "literal_origin_arguments": ast.literal_eval(node)})
                    except (ValueError, TypeError):
                        pass
        require(bool(sites), "no source-local higher constructor or literal argument")
        labels = {payload["name"], payload["name"].removesuffix(" evidence coherence")}
        labels.update(re.findall(r"\bQ\d+\b", payload["name"]))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Tuple, ast.List)) and any(isinstance(x, ast.Constant) and x.value in labels for x in node.elts):
                try:
                    value = ast.literal_eval(node)
                    sites.append({"line": node.lineno, "literal_origin_arguments": value})
                except (ValueError, TypeError):
                    pass
        return path, tree, sites

    def index_operands(self, path, tree, payload):
        """Resolve an explicit {index:i} through its native enumerate reader."""
        witness = payload.get("witness")
        if not (isinstance(witness, dict) and set(witness) == {"index"} and type(witness["index"]) is int):
            return []
        constants = literal_environment(tree)
        readers = {}
        for assignment in ast.walk(tree):
            if not isinstance(assignment, ast.Assign) or not isinstance(assignment.value, ast.Call):
                continue
            call = assignment.value
            if isinstance(call.func, ast.Name) and call.func.id in {"load", "_load"} and len(call.args) == 1:
                arg = call.args[0]
                file = arg.value if isinstance(arg, ast.Constant) else constants.get(arg.id) if isinstance(arg, ast.Name) else None
                if isinstance(file, str):
                    for target in assignment.targets:
                        if isinstance(target, ast.Name):
                            readers[target.id] = file
        anchors = []
        for loop in ast.walk(tree):
            if not (isinstance(loop, ast.For) and isinstance(loop.iter, ast.Call)
                    and isinstance(loop.iter.func, ast.Name) and loop.iter.func.id == "enumerate"):
                continue
            expr = loop.iter.args[0]
            if not (isinstance(expr, ast.Subscript) and isinstance(expr.value, ast.Name)
                    and isinstance(expr.slice, ast.Constant) and expr.value.id in readers):
                continue
            file = readers[expr.value.id]
            if file != payload.get("evidence"):
                continue
            calls = [n for n in ast.walk(loop) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                     and n.func.id in {"hcell", "higher_cell"}]
            if not calls:
                continue
            start = ast.literal_eval(loop.iter.args[1]) if len(loop.iter.args) == 2 else 0
            position = witness["index"] - start
            values = self.s.data(file)[expr.slice.value]
            require(0 <= position < len(values), "native witness index out of range")
            value = values[position]
            if isinstance(value, dict) and "heart_involution" in value:
                require(payload["status"] == ("heart-involution" if value["heart_involution"] else "derived-residual"), "BGP index changes native heart/derived verdict")
            anchors.append({"kind": "indexed-native-row-operand", "source": self.s.ref(file, json_pointer=f"/{expr.slice.value}/{position}"),
                            "generator": self.s.ref(path, line=loop.lineno), "value": value,
                            "index_rule": {"stored_index": witness["index"], "enumerate_start": start}})
        require(len(anchors) == 1, "indexed native witness lacks a unique source reader")
        return anchors

    def inputs(self, path, tree, origin, boundary):
        if path not in self.input_cache:
            files = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                     and n.value.startswith("evidence/") and n.value.endswith(".json")}
            data, _ = self.atlas_at(origin)
            if isinstance(data.get("grammar"), str):
                files.add(data["grammar"])
            files.discard(origin)
            self.input_cache[path] = files
        files = set(self.input_cache[path])
        for item in boundary:
            evidence = item["edge"].get("evidence")
            if isinstance(evidence, str) and evidence.endswith(".json"):
                files.add(evidence)
        result = []
        for file in sorted(files):
            if self.s.path(file).is_file():
                data = self.s.data(file)
                # Parent/atlas incidence itself is not independent source support.
                if not (isinstance(data, dict) and ("higher_cells" in data or "atlas" in data)):
                    result.append((file, data))
        return result

    def adjudicate(self, row):
        require(row["record_id"] in self.ids and row["collection"] == "higher_cells"
                and row["stratum"] == "canonical-base", "outside allocated canonical higher frame")
        p, selected_ref = self.s.selected_occurrence(row)
        require(type(p.get("rank")) is int and isinstance(p.get("incidence"), list), "untyped cell declaration")
        require(all(isinstance(x, str) for x in p["incidence"]), "untyped incidence address")
        origin, refs = self.ancestry(p)
        edges, nodes = self.index(origin, "edges"), self.index(origin, "nodes")
        boundary = []
        for eid in p["incidence"]:
            require(eid in edges, "unresolved native incidence edge")
            edge, edge_ref = edges[eid]
            require(edge["source"] in nodes and edge["target"] in nodes, "unresolved incidence carrier")
            source, source_ref = nodes[edge["source"]]
            target, target_ref = nodes[edge["target"]]
            boundary.append({"edge": deepcopy(edge), "source_carrier": deepcopy(source),
                             "target_carrier": deepcopy(target), "native_map_supplied_by_this_review": False})
            refs.extend((edge_ref, source_ref, target_ref))
        path, tree, sites = self.generator(origin, p)
        refs.extend(self.s.ref(path, line=site["line"]) for site in sites)
        inputs = self.inputs(path, tree, origin, boundary)
        evidence = p.get("evidence")
        if isinstance(evidence, str):
            refs.append(self.s.ref(evidence))
            if evidence.endswith(".json") and all(file != evidence for file, _ in inputs):
                inputs.append((evidence, self.s.data(evidence)))
        wanted_name = p["name"].removeprefix("grammar-cell-")
        rules, anchors = [], []
        query_tokens = set(re.findall(r"(?:NCD|VCQ|Q)\d+", p["name"], re.I))
        for file, data in inputs:
            for pointer, value in walk_values(data):
                if isinstance(value, dict) and {"name", "input_sorts", "output_sort"} <= value.keys() and value["name"] == wanted_name:
                    rules.append({"source": self.s.ref(file, json_pointer=pointer), "production": value})
                elif isinstance(value, dict) and "theorems" in p and value.get("theorems") == p["theorems"]:
                    anchors.append({"kind": "formal-group-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, list) and "theorems" in p and value == p["theorems"]:
                    anchors.append({"kind": "formal-group-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, str) and value == p["name"] and any(x in pointer.lower() for x in ("theorem", "formal")):
                    anchors.append({"kind": "formal-name-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, dict) and query_tokens and str(value.get("id", "")).lower() in {x.lower() for x in query_tokens}:
                    anchors.append({"kind": "prospective-query-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, dict) and value.get("question") == p["name"]:
                    anchors.append({"kind": "prospective-query-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, list) and len(value) >= 2 and isinstance(value[0], str) and value[0] in query_tokens and value[1] == p["status"]:
                    anchors.append({"kind": "native-question-outcome-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(value, dict) and value.get("law") == p["name"] and "boundary" in value:
                    if p["id"].startswith("rpd-h-native-"):
                        require(p["incidence"] == ["rh-e-op-" + name for name in value["boundary"]] and p["status"] == value["status"], "native operation law projection differs")
                    anchors.append({"kind": "native-operation-law-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
                elif isinstance(p.get("witness"), dict) and isinstance(value, dict) and value == p["witness"]:
                    anchors.append({"kind": "exact-native-witness-operand", "source": self.s.ref(file, json_pointer=pointer), "value": value})
        anchors.extend(self.index_operands(path, tree, p))
        # Identical inherited grammar copies are alternatives, not new proofs.
        unique_rules = {digest(item["production"]): item for item in rules}
        role = "explicit-native-incidence-grouping"
        if unique_rules:
            require(len(unique_rules) == 1, "same-name production contracts disagree")
            rule = next(iter(unique_rules.values()))["production"]
            require(p["status"] == rule.get("status"), "production cell changes native authority label")
            if "evidence" in p:
                require(p["evidence"] == rule.get("evidence"), "production cell changes evidence address")
            role = "production-input-incidence-not-filled-operation"
        elif any(a["kind"].startswith("formal-") for a in anchors):
            role = "formal-statement-address-group-not-geometric-coherence"
        elif any(a["kind"] == "prospective-query-operand" for a in anchors):
            role = "prospective-question-incidence-not-solved-obligation"
        elif p.get("witness") is not None:
            role = "retained-native-witness-or-index-not-replayed-proof"
        if not p["incidence"]:
            role = "empty-boundary-search-declaration-not-native-filler"
        production_contacts = []
        for item in unique_rules.values():
            rule = item["production"]
            targets = {x["edge"]["target"] for x in boundary}
            expected_targets = {nid for nid, (node, _) in nodes.items() if node.get("carrier") == rule["output_sort"]}
            incoming = [eid for eid, (edge, _) in edges.items() if edge["target"] in targets]
            production_contacts.append({"production": rule.get("id"), "output_sort": rule["output_sort"],
                "actual_targets": sorted(targets), "same_output_carrier": bool(targets) and targets <= expected_targets,
                "is_all_incoming_at_declared_targets": p["incidence"] == incoming,
                "input_name_contacts": [{"slot": i, "sort": sort, "matching_edges": [x["edge"]["id"] for x in boundary if x["source_carrier"].get("carrier") == sort]}
                                        for i, sort in enumerate(rule["input_sorts"])],
                "all_input_instances_still_required": True, "native_binding_verified": False})
        constraints = [{"source": self.s.ref(file), "native_constraints": {key: value for key, value in data.items()
                        if any(word in key.lower() for word in ("scope", "guard", "hypothes", "authority", "limitation"))}}
                       for file, data in inputs if isinstance(data, dict) and file == evidence]
        claim = {"declared_cell": deepcopy(p), "origin_array": origin,
                 "native_generator": path, "native_constructor_sites": sites,
                 "actual_boundary_inputs": boundary, "source_production_operands": rules,
                 "source_native_operands": anchors, "source_role": role,
                 "production_name_contacts_not_bindings": production_contacts, "native_evidence_constraints": constraints,
                 "operative_scope": "the exact source cell groups these named boundaries, ports or proof addresses; registering it does not supply a chain-level filler or verify a coherence identity"}
        debt = [
            {"uninstantiated_boundary_maps": [x["edge"]["id"] for x in boundary]},
            {"source_local_guards": [{"edge": x["edge"]["id"], "guards": x["edge"].get("guards", []),
                                      "residual": x["edge"].get("residual"), "declared_strength": x["edge"].get("strength")} for x in boundary]},
            {"all_uninstantiated_production_slots": [{"production": item["production"].get("id"),
                "slots": [{"slot": i, "sort": sort} for i, sort in enumerate(item["production"]["input_sorts"])],
                "output": item["production"]["output_sort"], "guards": item["production"].get("guards"),
                "residual": item["production"].get("residual")} for item in unique_rules.values()]},
            "source rank is a relative address/coherence label; a cell with one incidence edge is not thereby a geometric two-cell",
            "supply the native coefficiented boundary operator, orientations, actual maps and filler identity before inferring coherence; source closed/exact/Lean labels are retained attribution only",
        ]
        refs.extend(a["source"] for a in anchors)
        refs.extend(item["source"] for item in rules)
        return {"record_id": row["record_id"], "payload_sha256": row["payload_sha256"],
                "collection": "higher_cells", "source_ref": selected_ref, "support_sources": refs,
                "schema": "theory257-canonical-higher-review/v1", "review_complete": True,
                "record_role_verified": True, "mathematical_claim_verified": False,
                "automatic_promotions": 0, "kernel_id": role,
                "disposition": "reviewed-native-incidence-declaration-with-coherence-debt",
                "retained_claim": claim, "retained_debt": debt,
                "checks": {"selected_occurrence_exact": True, "unchanged_native_ancestry": True,
                           "every_incidence_edge_and_endpoint_resolved": True,
                           "source_local_constructor_retained": True, "coherence_not_inferred_from_registration": True}}


def build():
    began = time.time()
    kernel = CanonicalHigher()
    rows = [r for r in selected() if r["record_id"] in kernel.ids]
    require(len(rows) == 187, "selection/allocation mismatch")
    records, unresolved = [], []
    for row in rows:
        try:
            records.append(kernel.adjudicate(row))
        except (ValueError, KeyError, TypeError, IndexError, FileNotFoundError) as exc:
            unresolved.append({"record_id": row["record_id"], "reason": str(exc)})
    return {"schema": "theory257-canonical-higher-packet/v1", "records": records,
            "allocated": 187, "reviewed": len(records), "unresolved": unresolved,
            "source_pins": kernel.s.pins, "source_unchanged": kernel.s.verify_unchanged(),
            "role_counts": dict(Counter(r["kernel_id"] for r in records)),
            "automatic_promotions": 0, "mathematical_claims_verified": 0,
            "execution_timing": {"start_epoch": began, "end_epoch": time.time()}}


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True))
