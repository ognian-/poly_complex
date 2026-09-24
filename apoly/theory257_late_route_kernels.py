"""Read-only native publication projections for the allocated late route tail.

This checks the meaning of historical route declarations, not the underlying
mathematical theorems. No historical generator, theorem, or search is executed.
Only whitelisted finite field expressions are interpreted; unsupported inputs
remain unresolved, never wildcard matches.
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
from theory257_role_kernels import (
    ROOT, SnapshotSources, SourceAddressLookup, bind_projection,
    dict_fields, literal_environment, projection_value, require,
)


class RouteExpressions(ast.NodeTransformer):
    """Normalize a few inspected pure native record accessors, no eval/exec."""
    def __init__(self, env):
        self.env = env

    def constant(self, value):
        key = "__route_value_" + str(len(self.env))
        self.env[key] = value
        return ast.Name(id=key, ctx=ast.Load())

    def visit_Attribute(self, node):
        node = self.generic_visit(node)
        try:
            value = projection_value(node.value, self.env)
            if isinstance(value, dict) and node.attr in value:
                return self.constant(value[node.attr])
        except (ValueError, KeyError, TypeError, AttributeError):
            pass
        return node

    def visit_Call(self, node):
        node = self.generic_visit(node)
        if not isinstance(node.func, ast.Name):
            return node
        name = node.func.id
        if name == "str" and len(node.args) == 1:
            try:
                value = projection_value(node.args[0], self.env)
            except KeyError:
                # A comprehension binds this value later, in its own scope.
                return node
            require(isinstance(value, (str, int, list, tuple, dict)), "nondata str conversion")
            return self.constant(str(value))
        if name in {"final_routes", "final_ledger"} and "__final_ledger__" in self.env:
            return self.constant(self.env["__final_ledger__"])
        if name not in {"theorem_kind", "_decision_id", "_row_field", "_successor_text", "_halo_index"}:
            return node
        args = [projection_value(x, self.env) for x in node.args]
        kwargs = {x.arg: projection_value(x.value, self.env) for x in node.keywords}
        if name == "theorem_kind":
            value = args[0].lower() in {"theorem", "thm", "thminfo"}
        elif name == "_decision_id":
            keys = ("macro_id", "id") if kwargs.get("macro", False) else ("candidate_id", "id")
            value = next((args[0][k] for k in keys if k in args[0]), None)
        elif name == "_row_field":
            value = next((args[0][k] for k in args[1:] if k in args[0]), kwargs.get("default"))
        elif name == "_successor_text":
            item = args[0]
            value = item if isinstance(item, str) else item.get("frontier", item.get("title", item.get("name", json.dumps(item, sort_keys=True))))
        else:
            # The halo structures are deliberately not generalized by guessing.
            raise ValueError("halo index requires an explicit reviewed adapter")
        return self.constant(value)

    def visit_IfExp(self, node):
        node = self.generic_visit(node)
        # Native Python truthiness of finite data is part of the projection.
        truth = bool(projection_value(node.test, self.env))
        node.test = ast.Constant(value=truth)
        return node


def expression(node, env):
    local = dict(env)
    normalized = RouteExpressions(local).visit(deepcopy(node))
    return projection_value(normalized, local)


def route_projections(tree, initial):
    output, errors = [], []

    def keep(value, statement, fn, context):
        if isinstance(value, (list, tuple)):
            for item in value:
                keep(item, statement, fn, context)
        elif isinstance(value, dict) and {"id", "role", "route", "authority", "evidence", "status"} <= value.keys():
            output.append({"payload": deepcopy(value), "line": statement.lineno,
                           "function": fn, "native_loop_operands": deepcopy(context)})

    def walk(statements, env, fn, context):
        for statement in statements:
            try:
                if isinstance(statement, ast.Assign):
                    value = expression(statement.value, env)
                    for target in statement.targets:
                        bind_projection(target, value, env)
                        if isinstance(target, ast.Name) and target.id == "routes":
                            keep(value, statement, fn, context)
                elif isinstance(statement, ast.For):
                    # Ignore unrelated node/edge/cell construction loops. A
                    # missing intermediate stays unresolved, never guessed.
                    if not any(isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                               and isinstance(n.func.value, ast.Name) and n.func.value.id in {"routes", "hostile", "interaction_ids"}
                               and n.func.attr in {"append", "extend"} for n in ast.walk(statement)):
                        continue
                    values = list(expression(statement.iter, env))
                    require(len(values) <= 3000, "finite publication loop bound")
                    for ordinal, value in enumerate(values):
                        if (isinstance(statement.target, ast.Name) and statement.target.id in {"work", "w"}
                                and type(value) is int and value not in env.get("__selected_work_ids__", set())):
                            continue
                        local = dict(env)
                        bind_projection(statement.target, value, local)
                        nested = [*context, {"source_expression": ast.unparse(statement.iter),
                                           "target": ast.unparse(statement.target),
                                           "ordinal_zero_based": ordinal, "value": deepcopy(value)}]
                        walk(statement.body, local, fn, nested)
                elif isinstance(statement, ast.If):
                    truth = expression(statement.test, env)
                    walk(statement.body if truth else statement.orelse, env, fn, context)
                elif isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
                    call = statement.value
                    if (isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name)
                            and call.func.attr in {"append", "extend"} and len(call.args) == 1):
                        variable = call.func.value.id
                        # Other field lists may feed a later pure route expression.
                        value = expression(call.args[0], env)
                        if variable == "routes":
                            keep(value, statement, fn, context)
                        if variable in env and isinstance(env[variable], list):
                            if call.func.attr == "append":
                                env[variable].append(value)
                            else:
                                env[variable].extend(value)
            except (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration) as exc:
                if "routes" in ast.unparse(statement):
                    errors.append({"line": statement.lineno, "error": str(exc)[:300]})

    for fn in tree.body:
        if isinstance(fn, ast.FunctionDef) and fn.name in {"additions", "atlas_additions", "atlas_rows", "atlas_bundle"}:
            walk(fn.body, dict(initial), fn.name, [])
    return output, errors


class RouteSources(SnapshotSources):
    def __init__(self, root):
        super().__init__(root)
        self.active_paths = None

    def raw(self, relative, expected=None):
        if self.active_paths is not None:
            self.active_paths.add(relative)
        return super().raw(relative, expected)


class LateRouteKernels:
    def __init__(self, root=ROOT, record_ids=()):
        self.sources = RouteSources(root)
        self.cache = {}
        self.errors = {}
        self.record_ids = set(record_ids)
        self.environments = {}

    def receipt(self, work):
        require(type(work) is int, "work must be integer")
        links = re.findall(r"\((evidence/[^)]+\.json)\)", self.sources.text(f"work-{work}.md"))
        require(bool(links), "native work receipt address absent")
        # Native publications use the single primary Work evidence link.
        require(len(set(links)) == 1, "ambiguous work receipt link")
        value = links[0]
        data = self.sources.data(value)
        require(data.get("work") == work, "receipt work identity mismatch")
        failures = data.get("failures", data.get("phase_failures"))
        require(failures in (None, 0, []), "receipt reports nonzero failures")
        return value

    def import_literals(self, tree, theory):
        env = {}
        for item in tree.body:
            if not (isinstance(item, ast.ImportFrom) and item.module and
                    re.fullmatch(rf"theory{theory}_(common|campaign|catalog|search|interactions)", item.module)):
                continue
            path = f"apoly/{item.module}.py"
            imported = ast.parse(self.sources.text(path))
            values = literal_environment(imported)
            for name in item.names:
                if name.name in values:
                    env[name.asname or name.name] = values[name.name]
            # The dataclass declaration fixes the positional Rule contract.
            if any(name.name == "RULES" for name in item.names):
                cls = next((n for n in imported.body if isinstance(n, ast.ClassDef) and n.name == "Rule"), None)
                if cls:
                    fields = [n for n in cls.body if isinstance(n, ast.AnnAssign)]
                    defaults = {n.target.id: ast.literal_eval(n.value) for n in fields if n.value is not None}
                    assignment = next(n for n in imported.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "RULES" for t in n.targets))
                    rules = []
                    for call in assignment.value.elts:
                        require(isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "Rule", "nonliteral Rule declaration")
                        rule = {**defaults, **{field.target.id: ast.literal_eval(arg) for field, arg in zip(fields, call.args)}}
                        rule.update({kw.arg: ast.literal_eval(kw.value) for kw in call.keywords})
                        rules.append(rule)
                    env["RULES"] = rules
        return env

    def prepare(self, theory):
        if theory in self.cache:
            return self.cache[theory]
        self.sources.active_paths = set()
        path = f"apoly/theory{theory}_" + ("atlas.py" if theory < 159 else "publication.py")
        tree = ast.parse(self.sources.text(path))
        env = {**self.import_literals(tree, theory), **literal_environment(tree)}
        env.update({"ROOT": "", "__declaration_paths__": True,
                    "__json_source__": self.sources.data, "__text_source__": self.sources.text,
                    "__receipt_resolver__": self.receipt,
                    "__title_resolver__": lambda w: self.sources.text(f"work-{w}.md").splitlines()[0],
                    "__native_cap__": True, "__safe_pattern__": ("[^a-z0-9]+", "-", "-")})
        env["__selected_work_ids__"] = {int(m[1]) for identifier in self.record_ids
                                        if (m := re.search(r"(?:WORK|RECEIPT)-(\d+)$", identifier))}
        env["__declarative_helpers__"] = {fn.name: fn for fn in tree.body if isinstance(fn, ast.FunctionDef) and fn.name in {
            "F", "fibre", "node", "phase_fibre", "schema_specs", "phase_bounds", "reflection", "assurance", "feedback"}}
        # Literal top-level result tuples may contain pure F(...) field dicts.
        for statement in tree.body:
            if isinstance(statement, ast.Assign):
                try:
                    value = expression(statement.value, env)
                    for target in statement.targets:
                        bind_projection(target, value, env)
                except (ValueError, KeyError, TypeError, AttributeError):
                    pass
        lookup = SourceAddressLookup(self.receipt)
        env.update({"evidence": lookup, "ev": lookup, "receipts": lookup})
        # Function argument sources are pinned named native artifacts, not atlas records.
        parameter_sources = {"dependency": f"theory{theory}-formal-dependency-complex.json",
                             "ranking": f"theory{theory}-successor-ranking.json",
                             "search": f"theory{theory}-search.json"}
        if theory == 203:
            parameter_sources["search"] = "theory203-formal-search-candidates.json"
        for name, source in parameter_sources.items():
            if self.sources.path(source).exists():
                env[name] = self.sources.data(source)
        if 156 <= theory <= 158:
            name = "reflection" if theory == 158 else "feedback"
            helper = env["__declarative_helpers__"].get(name)
            require(helper is not None, "native feedback reader absent")
            value = expression(ast.Call(func=ast.Name(id=name, ctx=ast.Load()), args=[], keywords=[]), env)
            env["search" if theory == 158 else "fb"] = value
            env["hostile"] = self.sources.data(f"theory{theory}-assurance-panel.json")["hostile_controls"]
        if theory in {165, 166, 167}:
            ledger = self.sources.data(f"theory{theory}-proof-ledger.json")
            # Current frozen ledgers already contain the publication extras.
            # No absent row is invented from a filename or status.
            selected_here = {x for x in self.record_ids if x.startswith(f"T{theory}-")}
            require(selected_here <= {x["id"] for x in ledger["routes"]}, "selected route absent from frozen final ledger")
            env["ledger"] = env["__final_ledger__"] = ledger
        records, errors = route_projections(tree, env)
        index = {}
        for record in records:
            identifier = record["payload"]["id"]
            index.setdefault(identifier, []).append(record)
        self.cache[theory] = (path, index)
        self.errors[theory] = errors
        self.environments[theory] = sorted(self.sources.active_paths)
        self.sources.active_paths = None
        return path, index

    def adjudicate(self, row):
        payload, occurrence = self.sources.selected_occurrence(row)
        theory = int(re.search(r"theory(\d+)", row["source_address"]["path"])[1])
        path, index = self.prepare(theory)
        matches = [item for item in index.get(row["record_id"], []) if digest(item["payload"]) == row["payload_sha256"]]
        require(bool(matches), "no complete native route field projection")
        match = matches[0]
        evidence = payload["evidence"]
        self.sources.raw(evidence)
        role = payload["role"]
        if role in {"Lean shadow", "kernel-proof-address"}:
            boundary = "named formal-shadow/environment-export address, not fresh kernel verification and not a proof of broader client geometry"
        elif role in {"receipt", "campaign receipt", "campaign-receipt"}:
            boundary = "publication/claim receipt address, not a mathematical derivation or independent theorem"
        elif role == "read-free check":
            boundary = "named finite reconstruction check result in its frozen panel; no new execution or universal theorem"
        elif role == "hostile separator" and theory in {154, 155}:
            boundary = "aggregate phase-count control slot only; the projected index does not identify an individual hostile witness"
        elif "schema" in role:
            boundary = "declared construction contract with source-local inputs/output/authority; neither execution binding nor theorem promotion follows"
        elif role in {"open", "open frontier", "open successor port", "open-horn", "ranked-successor", "ranked-manual-successor"}:
            boundary = "precisely identified open obligation/successor proposal; review of its meaning does not discharge it"
        else:
            boundary = "retained source-scoped route, candidate, separator, or manual verdict; names/sequence/status alone prove no implication or native receiver map"
        operands = match["native_loop_operands"]
        claim = {"route_id": payload["id"], "native_role": role,
                 "native_route": deepcopy(payload["route"]),
                 "declared_status": payload["status"], "declared_authority": payload["authority"],
                 "scope": boundary, "native_loop_operands": operands}
        refs = [occurrence, self.sources.ref(path, line=match["line"], function=match["function"]), self.sources.ref(evidence)]
        refs.extend(self.sources.ref(p, role="native-source-environment") for p in self.environments[theory]
                    if p != path and p != evidence and not p.startswith("evidence/") and not p.startswith("work-"))
        if role == "Lean shadow":
            panel = self.sources.data(evidence)
            source = panel["file"]
            text = self.sources.text(source, panel["sha256"])
            name = payload["route"][0]
            found = re.search(r"(?m)^\s*(?:theorem|lemma)\s+" + re.escape(name) + r"\b", text)
            require(found is not None, "formal panel name absent from its pinned Lean source")
            line = text.count("\n", 0, found.start()) + 1
            end = re.search(r"(?m)^\s*(?:theorem|lemma|def|end|namespace)\b", text[found.end():])
            stop = found.end() + end.start() if end else len(text)
            claim["formal_source_statement"] = text[found.start():stop].strip()
            claim["historical_build_returncode"] = panel.get("returncode")
            refs.append(self.sources.ref(source, line=line))
        return {"record_id": row["record_id"], "payload_sha256": row["payload_sha256"],
                "collection": "proof_routes", "schema": "theory257-late-route-review/v1",
                "review_complete": True, "record_role_verified": True,
                "mathematical_claim_verified": False, "automatic_promotions": 0,
                "disposition": "reviewed-native-route-declaration",
                "kernel_id": "complete-native-route-field-projection",
                "retained_claim": claim,
                "support_sources": refs,
                "retained_debt": [{key: deepcopy(payload[key]) for key in ("guard", "guard_debt", "residual", "residuals", "source_rules") if key in payload},
                                  boundary, "all source-local premises, guards, missing inputs and proof obligations remain; automatic promotions = 0"],
                "checks": {"selected_native_occurrence": True, "full_native_field_projection": True,
                           "evidence_bytes_pinned": True, "role_is_not_mathematical_proof": True}}


def build():
    began = time.time()
    allocation_path = "adjudication/theory257/late-route-allocation-v1.json"
    engine = LateRouteKernels()
    allocation = engine.sources.data(allocation_path)
    ids = set(allocation["record_ids"])
    engine.record_ids = ids
    require(len(ids) == len(allocation["record_ids"]) == 1132, "allocation changed")
    rows = [row for row in selected() if row["record_id"] in ids]
    require(len(rows) == len(ids), "selected allocation coverage changed")
    decisions, unresolved = [], []
    for row in rows:
        try:
            decisions.append(engine.adjudicate(row))
        except (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration, FileNotFoundError) as exc:
            unresolved.append({"record_id": row["record_id"], "payload_sha256": row["payload_sha256"], "reason": str(exc)})
    return {"schema": "theory257-late-route-review-packet/v1", "advisory_only": True,
            "allocated": len(ids), "reviewed": len(decisions), "unresolved": unresolved,
            "mathematical_claims_verified": 0, "automatic_promotions": 0,
            "role_counts": dict(Counter(row["retained_claim"]["native_role"] for row in decisions)),
            "records": decisions, "source_pins": engine.sources.pins,
            "source_unchanged": engine.sources.verify_unchanged(),
            "projection_errors": engine.errors,
            "execution_timing": {"start_epoch": began, "end_epoch": time.time()},
            "timing_scope": "checker execution only; reviewer elapsed interval reported separately"}


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True))
