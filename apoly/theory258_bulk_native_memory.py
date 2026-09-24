"""Exact native archival emitter interpretation, without witness computation.

Only five byte-pinned publication factories are supported. We interpret their
route-field projections and finite enumerations, not their theorem generators,
checks, atlas builds or mathematical witness implementations. Full selected
payload equality is mandatory; unsupported source expressions have no value.
"""
from __future__ import annotations
import ast
from collections import Counter
from copy import deepcopy
import gzip
import json
import time

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import require, projection_value, literal_environment, bind_projection
from theory257_canonical_declarations import CanonicalDeclarations, ATLAS
from theory258_bulk_selection import selected

FACTORIES = {
    "RWO": ("retrospective_wave_one_promoted_atlas", "6a053e6baa92575aa039fcf01189bc09d806fbaad5ed48c32e78b6397880bc1c"),
    "RWT": ("retrospective_wave_two_promoted_atlas", "b060ac4ca7bae60eed376912a71f4cb4762f4bcde59aa98d72fcf4b5d94e282a"),
    "RW3": ("retrospective_wave_three_promoted_atlas", "7f12d77b1e8b653f6df6ce796b9dd3e926fc3d0977cb9e785d11a9c0752a82a6"),
    "SBG": ("schubert_bott_promoted_atlas", "fb22749f89989f1e7c4d1b59a80543d70d97308dc1611c0490d1d5a51effdbc7"),
    "EAG": ("elliptic_adaptive_promoted_atlas", "2747110da46e2b6ff618ab6e4b0abb56361a5c1c64066c5f38ec8c27f9adcd58"),
}
INPUT = "adjudication/theory258/bulk-exceptions-v2.json"
OUTPUT = "adjudication/theory258/bulk-native-memory-v1.jsonl.gz"
SUMMARY = "adjudication/theory258/bulk-native-memory-summary-v1.json"


class DataMap(ast.NodeTransformer):
    """Only the native map(str, finite_data) display operation is additional."""
    def __init__(self, env): self.env = env
    def visit_Call(self, node):
        node = self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id == "map":
            require(len(node.args) == 2 and not node.keywords and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "str", "unsupported display map")
            value = projection_value(node.args[1], self.env)
            require(isinstance(value, (list, tuple)) and len(value) <= 100, "display map is not bounded data")
            key = "__display_map_" + str(len(self.env))
            self.env[key] = [str(x) for x in value]
            return ast.Name(id=key, ctx=ast.Load())
        return node


def expression(node, env):
    local = dict(env)
    return projection_value(DataMap(local).visit(deepcopy(node)), local)


class NativeRouteEmitter:
    """Finite declarative fragment with no Python eval/import/exec."""
    def __init__(self, sources, prefix):
        self.sources, self.prefix = sources, prefix
        stem, pin = FACTORIES[prefix]
        self.path = f"apoly/{stem}.py"
        self.tree = ast.parse(sources.text(self.path, pin))
        self.rows, self.errors, self.read_paths = {}, [], set()
        self.route_helper = None
        self.env = {**literal_environment(self.tree), "ROOT": "", "__declaration_paths__": True,
                    "__json_source__": self.data, "__text_source__": self.text}
        build = next(n for n in self.tree.body if isinstance(n, ast.FunctionDef) and n.name == "build")
        # Prepare only literal/data-loading assignments, not earlier node/edge
        # loops. Undefined mathematical functions remain undefined.
        begin = next(i for i, n in enumerate(build.body) if isinstance(n, ast.Assign)
                     and any(isinstance(t, ast.Name) and t.id == ("routes" if prefix in ("RW3", "RWT") else "proof_routes") for t in n.targets))
        for node in build.body[:begin]:
            if isinstance(node, ast.Assign):
                try:
                    value = expression(node.value, self.env)
                    for target in node.targets: bind_projection(target, value, self.env)
                except (ValueError, KeyError, TypeError, IndexError, AttributeError):
                    pass
        tail = []
        for node in build.body[begin:]:
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ("all_nodes", "nodes", "new_node_ids") for t in node.targets):
                break
            tail.append(node)
        self.walk(tail, self.env, [])

    def data(self, path):
        self.read_paths.add(path)
        return self.sources.data(path)

    def text(self, path):
        self.read_paths.add(path)
        return self.sources.text(path)

    def keep(self, value, line, context):
        require(isinstance(value, dict) and {"id", "role", "status", "works"} <= set(value), "not a native route record")
        if not value["id"].startswith(self.prefix + "-"): return
        require(value["id"] not in self.rows, "duplicate emitted native route")
        self.rows[value["id"]] = {"payload": deepcopy(value), "line": line,
                                   "native_loop_operands": deepcopy(context)}

    def walk(self, statements, env, context):
        for node in statements:
            try:
                if isinstance(node, ast.FunctionDef):
                    require(node.name == "route", "unexpected helper in route fragment")
                    self.route_helper = node
                elif isinstance(node, ast.Assign):
                    if (isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                            and node.value.func.id == "Counter" and not node.value.args and not node.value.keywords):
                        value = Counter()
                    else: value = expression(node.value, env)
                    for target in node.targets:
                        if isinstance(target, ast.Subscript):
                            container = expression(target.value, env)
                            require(isinstance(container, dict), "only field dictionaries are mutable")
                            container[expression(target.slice, env)] = value
                        else: bind_projection(target, value, env)
                elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add):
                    value = expression(node.value, env)
                    if isinstance(node.target, ast.Name):
                        key = node.target.id
                        env[key] += value
                        if key == "proof_routes":
                            for row in value: self.keep(row, node.lineno, context)
                    elif isinstance(node.target, ast.Subscript):
                        obj = expression(node.target.value, env)
                        require(isinstance(obj, Counter), "only route counters support indexed addition")
                        obj[expression(node.target.slice, env)] += value
                    else: raise ValueError("unsupported augmented assignment")
                elif isinstance(node, ast.For):
                    values = list(expression(node.iter, env))
                    require(len(values) <= 30000, "finite archive enumeration bound")
                    for i, value in enumerate(values):
                        bind_projection(node.target, value, env)
                        ctx = [*context, {"source_expression": ast.unparse(node.iter), "ordinal_zero_based": i,
                                          "target": ast.unparse(node.target), "value": deepcopy(value)}]
                        self.walk(node.body, env, ctx)
                elif isinstance(node, ast.If):
                    self.walk(node.body if expression(node.test, env) else node.orelse, env, context)
                elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                    call = node.value
                    if isinstance(call.func, ast.Name) and call.func.id == "route":
                        require(self.route_helper is not None and not call.keywords, "unknown route helper")
                        names = [x.arg for x in self.route_helper.args.args]
                        local = dict(env)
                        for name, default in zip(names[-len(self.route_helper.args.defaults):], self.route_helper.args.defaults):
                            local[name] = expression(default, env)
                        local.update(zip(names, (expression(arg, env) for arg in call.args)))
                        self.walk(self.route_helper.body, local, context)
                    elif (isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name)
                          and call.func.value.id in ("routes", "proof_routes") and call.func.attr == "append"):
                        require(len(call.args) == 1 and not call.keywords, "route append arity")
                        value = expression(call.args[0], env)
                        self.keep(value, node.lineno, context)
                    else: raise ValueError("unsupported native route call")
                else: raise ValueError("unsupported route-fragment statement")
            except (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration) as error:
                self.errors.append({"line": node.lineno, "reason": str(error)})


class NativeMemory:
    def __init__(self):
        self.c = CanonicalDeclarations()
        self.s, self.emitters = self.c.s, {}

    def adjudicate(self, row):
        require(row["stratum"] == "canonical-base" and row["collection"] == "proof_routes", "outside canonical route archive")
        p, source_ref = self.s.selected_occurrence(row)
        prefix = p["id"].split("-")[0]
        require(prefix in FACTORIES, "unsupported native archive factory")
        if prefix not in self.emitters: self.emitters[prefix] = NativeRouteEmitter(self.s, prefix)
        emitter = self.emitters[prefix]
        hit = emitter.rows.get(p["id"])
        require(hit is not None and digest(hit["payload"]) == row["payload_sha256"], "full native archive projection differs or is unsupported")
        refs = self.c.ancestry(ATLAS, "proof_routes", p)
        refs += [self.s.ref(emitter.path, line=hit["line"])]
        refs += [self.s.ref(path, role="native-input-of-publication-fragment") for path in sorted(emitter.read_paths)]
        # The actual native operand carries concrete coefficient/shape/branch
        # fields. They remain in full; this fragment does not validate them.
        claim = {"native_record": p, "native_loop_operands": hit["native_loop_operands"],
                 "reviewed_family_argument": "theory258-bulk-native-memory.md",
                 "operative_scope": "exact archival registration of the displayed finite witness, source result, guarded request or proof choice; no witness computation or new theorem authority",
                 "underlying_mathematics": "available only under its original proved/source-scoped guards; not independently recertified here"}
        return {"record_id": row["record_id"], "collection": row["collection"], "stratum": row["stratum"],
                "payload_sha256": row["payload_sha256"], "source_ref": source_ref, "support_sources": refs,
                "record_role_verified": True, "review_complete": True, "mathematical_claim_verified": False,
                "fresh_mathematical_result": False, "automatic_promotions": 0,
                "kernel_id": f"native-{prefix}-archive-operand-projection", "disposition": "reviewed-native-witness-memory-not-reproved",
                "main_adjudication_status": "pending", "retained_claim": claim,
                "retained_debt": ["All actual native coefficient/domain/branch/orientation/variance and realization guards survive.",
                                  "An indexed panel or declared pass is not an independent proof, runtime construction, or proof of compatibility on a new receiver.",
                                  "Preserve the full native loop operands and proof alternatives; global or geometric upgrades require their own mathematics."]}


def run():
    started = time.monotonic()
    ids = {r["record_id"] for r in json.loads((ROOT / INPUT).read_text())["records"]}
    rows = [r for r in selected() if r["record_id"] in ids and r["collection"] == "proof_routes"
            and r["record_id"].split("-")[0] in FACTORIES]
    engine = NativeMemory()
    decisions, exceptions = [], []
    for row in rows:
        try: decisions.append(engine.adjudicate(row))
        except (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration, FileNotFoundError) as error:
            exceptions.append({"record_id": row["record_id"], "reason": str(error), "review_complete": False})
    require(all(engine.s.verify_unchanged().values()), "native archive source changed")
    raw = "".join(json.dumps(r, sort_keys=True) + "\n" for r in decisions).encode()
    install(OUTPUT, gzip.compress(raw, mtime=0))
    summary = {"schema": "Theory258-native-witness-memory-v1", "allocated": len(rows), "supported": len(decisions),
               "exceptions": exceptions, "by_kernel": dict(Counter(r["kernel_id"] for r in decisions)),
               "interpreter_exceptions": {k: e.errors for k, e in engine.emitters.items()},
               "source_pins": engine.s.pins, "script_elapsed_seconds": time.monotonic() - started,
               "decision_records": OUTPUT, "decision_records_sha256": file_sha(ROOT / OUTPUT),
               "argument_sha256": file_sha(ROOT / "theory258-bulk-native-memory.md"),
               "code_sha256": file_sha(ROOT / "apoly/theory258_bulk_native_memory.py"),
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0}
    install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if k not in ("source_pins", "interpreter_exceptions")}, indent=2))


if __name__ == "__main__": run()
