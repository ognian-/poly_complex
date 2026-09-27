"""Paid macros over actual registered, ordered typed constructor ASTs.

This serializes plans. It does not skip native checker calls, discharge guards,
create source bindings, or produce mathematical certificates.
"""
from __future__ import annotations

from copy import deepcopy
from collections import defaultdict
import json
from pathlib import Path

from theory285_compression import digest, file_sha

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ENGINE = "86f7d953643456a6bc42efcdfd8afbbfa3b953aff24478552ad909793ed3fe73"


def typed_ast(expression, slot_types, rules, bindings=None):
    if set(expression) == {"slot"}:
        index = expression["slot"]
        if type(index) is not int or not 0 <= index < len(slot_types):
            raise ValueError("unknown typed slot")
        leaf = {"kind": "port", "index": index, "type": slot_types[index]}
        if bindings is not None:
            leaf["binding"] = deepcopy(bindings[index])
        return leaf
    if set(expression) != {"rule", "inputs"} or expression["rule"] not in rules:
        raise ValueError("unknown constructor AST")
    rule = rules[expression["rule"]]
    children = [typed_ast(x, slot_types, rules, bindings) for x in expression["inputs"]]
    if tuple(result_type(x) for x in children) != tuple(rule.inputs):
        raise ValueError("constructor ordered input sorts mismatch")
    return {"kind": "call", "rule": rule.name, "contract": rule.contract_id,
            "output": rule.output, "inputs": children}


def result_type(node):
    return node["type"] if node["kind"] == "port" else node["output"]


def tree_cost(node):
    if node["kind"] == "port":
        return 1
    return 1 + len(node["inputs"]) + sum(tree_cost(x) for x in node["inputs"])


def normalize(node):
    """Abstract ports in first-occurrence order; never sort ordered coinputs."""
    positions, bindings = {}, []

    def walk(value):
        if value["kind"] == "port":
            key = digest(value)
            if key not in positions:
                positions[key] = len(bindings)
                bindings.append(deepcopy(value))
            return {"kind": "port", "index": positions[key], "type": value["type"]}
        return {**{key: value[key] for key in ("kind", "rule", "contract", "output")},
                "inputs": [walk(child) for child in value["inputs"]]}
    return walk(node), bindings


def contracts(node):
    if node["kind"] == "port":
        return set()
    return {node["contract"]} | set().union(*(contracts(x) for x in node["inputs"]))


def make_macro(node, engine_context):
    shape, bindings = normalize(node)
    schema = {"shape": shape, "port_types": [x["type"] for x in bindings],
              "guard_contracts": sorted(contracts(node)), "engine_context": engine_context}
    return {**schema, "id": "typed-" + digest(schema)[:24],
            "definition_cost": tree_cost(shape) + 1 + len(bindings) + len(schema["guard_contracts"])}


def compress(node, dictionary, context, debt):
    """Exact best parsing under supplied dictionary; guards are retained debt."""
    if not isinstance(debt, list) or not debt:
        raise ValueError("explicit nonempty guard-debt/receipt record required")
    if node["kind"] == "port":
        return 1, deepcopy(node)
    shape, bindings = normalize(node)
    children = [compress(x, dictionary, context, debt) for x in node["inputs"]]
    options = [(1 + len(children) + sum(c for c, _ in children),
                {**node, "inputs": [value for _, value in children]})]
    for macro in dictionary:
        if macro["engine_context"] == context and macro["shape"] == shape:
            use = {"kind": "macro", "id": macro["id"], "bindings": bindings,
                   "engine_context": context, "guard_debt": deepcopy(debt),
                   "binding_fingerprint": digest([bindings, context, debt])}
            options.append((1 + 2 * len(bindings) + len(debt), use))
    return min(options, key=lambda item: (item[0], digest(item[1])))


def expand(node, dictionary, context, debt):
    if node["kind"] == "port":
        return deepcopy(node)
    if node["kind"] == "call":
        return {**node, "inputs": [expand(x, dictionary, context, debt) for x in node["inputs"]]}
    by_id = {macro["id"]: macro for macro in dictionary}
    if node.get("kind") != "macro" or node.get("id") not in by_id:
        raise ValueError("unknown macro")
    macro = by_id[node["id"]]
    bindings = node["bindings"]
    if (node.get("engine_context") != context or macro["engine_context"] != context
            or node.get("guard_debt") != debt
            or node.get("binding_fingerprint") != digest([bindings, context, debt])
            or [x.get("type") for x in bindings] != macro["port_types"]):
        raise ValueError("changed ordered binding, guard debt, sort or engine")

    def replace(value):
        if value["kind"] == "port":
            return deepcopy(bindings[value["index"]])
        return {**value, "inputs": [replace(x) for x in value["inputs"]]}
    return replace(macro["shape"])


def unique_rows(rows):
    by_ast = {}
    for row in rows:
        key = digest([row["ast"], row["context"], row["guard_debt"]])
        if key not in by_ast:
            by_ast[key] = {**row, "aliases": []}
        else:
            by_ast[key]["aliases"].append(row["id"])
    return list(by_ast.values())


def cost(rows, dictionary):
    rows = unique_rows(rows)
    payload = sum(compress(r["ast"], dictionary, r["context"], r["guard_debt"])[0] for r in rows)
    definitions = sum(m["definition_cost"] for m in dictionary)
    return {"payload": payload, "definitions_ports_guard_schema": definitions,
            "total": payload + definitions, "unique_ast_requests": len(rows),
            "effective_root_contract_families": len({r["family"] for r in rows})}


def subtree_nodes(node):
    if node["kind"] == "call":
        yield node
        for child in node["inputs"]:
            yield from subtree_nodes(child)


def learn(rows, cap=8, minimum_families=2):
    support, pool = defaultdict(set), {}
    for row in unique_rows(rows):
        for node in subtree_nodes(row["ast"]):
            macro = make_macro(node, row["context"])
            support[macro["id"]].add(row["family"])
            pool[macro["id"]] = macro
    pool = {key: value for key, value in pool.items() if len(support[key]) >= minimum_families}
    dictionary, events = [], []
    candidate_count = len(pool)
    while pool and len(dictionary) < cap:
        before = cost(rows, dictionary)["total"]
        scored = sorted((cost(rows, dictionary + [macro])["total"] - before, key)
                        for key, macro in pool.items())
        delta, key = scored[0]
        if delta >= 0:
            break
        dictionary.append(pool.pop(key))
        events.append({"macro": key, "net_gain": -delta, "independent_families": len(support[key])})
    for row in rows:
        _, encoded = compress(row["ast"], dictionary, row["context"], row["guard_debt"])
        if expand(encoded, dictionary, row["context"], row["guard_debt"]) != row["ast"]:
            raise AssertionError("typed expansion not reversible")
    return dictionary, events, candidate_count


def shared_dag_cost(rows):
    nodes = {}

    def add(node):
        key = digest(node)
        nodes[key] = node
        if node["kind"] == "call":
            for child in node["inputs"]:
                add(child)
    for row in unique_rows(rows):
        add(row["ast"])
    return {"nodes": len(nodes), "ordered_edges": sum(len(n.get("inputs", [])) for n in nodes.values()),
            "root_references": len(unique_rows(rows)),
            "scope": "existing exact structural sharing; not macro dictionary or tree occurrences"}


def run():
    from theory284_native import engine
    e = engine([])
    if e._rules_digest != EXPECTED_ENGINE:
        raise ValueError("pinned native engine changed")
    rows = []
    for name, spec in e._interfaces.items():
        for index, template in enumerate(spec.templates):
            ast = typed_ast(template, spec.input_types, e._rules)
            if result_type(ast) != spec.output_type:
                raise ValueError("interface output sort mismatch")
            rows.append({"id": name + ":" + str(index), "ast": ast,
                         "family": ast["contract"], "context": e._rules_digest,
                         "guard_debt": ["native receiver execution remains required"]})
    dictionary, events, count = learn(rows)
    # Supplied new literal requests, not newly discovered theorems or families.
    spec = e._interfaces["cm-diagonal-stabilizer"]
    workload, given = [], []
    for n in range(1, 5):
        for codimension in range(1, n + 1):
            value = {"carrier": "E=C/(Z+iZ)", "coefficient": "Q", "n": n, "codimension": codimension}
            oid = f"cm-{n}-{codimension}"
            bindings = [{"id": oid, "type": "CMProduct", "payload_digest": digest(value)}]
            ast = typed_ast(spec.templates[0], spec.input_types, e._rules, bindings)
            workload.append({"id": oid, "ast": ast, "family": ast["contract"],
                             "context": e._rules_digest, "guard_debt": ["native receiver execution remains required"]})
            given.append({"id": oid, "type": "CMProduct", "value": value, "payload_digest": digest(value)})
    # Deliberately supplied one-family reuse candidate, not learned as independent evidence.
    macro = make_macro(workload[0]["ast"], e._rules_digest)
    after = cost(workload, [macro])
    encoded = []
    for row in workload:
        _, term = compress(row["ast"], [macro], row["context"], row["guard_debt"])
        assert expand(term, [macro], row["context"], row["guard_debt"]) == row["ast"]
        encoded.append({"id": row["id"], "term": term})
    return {"schema": "Theory285TypedCompression-v1", "code_sha256": file_sha(__file__),
            "design_sha256": file_sha(ROOT / "theory285-compression-typed-design.md"),
            "engine_digest": e._rules_digest, "native_source_pins": e._pins,
            "calibration": {"classification": "historical registered interface corpus, no holdout",
                "interface_count": len(e._interfaces), "rule_count": len(e._rules),
                "raw_template_count": len(rows), "candidate_count": count,
                "before": cost(rows, []), "after": cost(rows, dictionary),
                "dictionary": dictionary, "events": events, "shared_dag": shared_dag_cost(rows),
                "rows": unique_rows(rows)},
            "counterfactual_reuse": {"classification": "ten supplied unexecuted CM requests, one family; serialization only",
                "given": given, "dictionary": [macro], "encoded_goals": encoded,
                "before": cost(workload, []), "after": after, "shared_dag": shared_dag_cost(workload),
                "native_checker_calls": 0, "guard_debt_discharged": False},
            "prospective_card_reranking": "not applicable: frozen cards lack source-to-native AST bindings",
            "lossless_expansion_checked": True, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
