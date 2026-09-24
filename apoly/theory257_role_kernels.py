"""Narrow source-grounded role predicates, not mathematical claim verifiers.

Reviewed schema arguments are in theory257-schema-kernels.md. The predicates
check exact selected occurrences, native generator projections and cross-linked
work/claim addresses. Every verdict has mathematical_claim_verified=False.
Unsupported records remain unresolved. No generator or theorem is executed.
"""
from __future__ import annotations

import ast
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import subprocess

from theory257_adjudication import digest
from theory257_interfaces import json_pointer


ROOT = Path(__file__).resolve().parents[1]
PUBLICATION_THEORIES = tuple(range(174, 242))
# SHA256(canonical({path: sha256(file)})) over the 68 inspected native
# publication sources. Seven normalized receipt templates were reviewed.
PUBLICATION_SOURCE_SET_SHA256 = "8f7fb1232ee1c234015d0455b503b82e453d16a3fa72991b60bb0862660d230e"
SIDECAR_THEORIES = (124, *range(129, 139))
EXTENSION_PATHS = ([f"apoly/theory{n}_campaign.py" for n in range(203, 217)]
                   + [f"apoly/theory{n}_integration.py" for n in SIDECAR_THEORIES]
                   + [f"apoly/theory{n}_{kind}.py" for n in (146, 147)
                      for kind in ("atlas", "reflection")])
EXTENSION_SOURCE_SET_SHA256 = "8b8da25053676a729ce65212af3d62b32d02763cd759955b9d2ac4a37741250d"
MIDDLE_WORK_PATHS = {n: f"apoly/theory{n}_" + ("integration" if n < 143 else "atlas" if n < 159 else "publication") + ".py"
                     for n in range(139, 174)}
MIDDLE_WORK_SOURCE_SET_SHA256 = "72c352d09a3546a3ac5440c6a901ae344964e6e6d9f746f189dfe703e5820058"
DECLARATION_EXTRA_PATHS = {n: f"apoly/theory{n}_" + ("closure" if n <= 115 else "integration" if n <= 128 else "publication") + ".py"
                           for n in (*range(110, 129), *range(242, 254))}
DECLARATION_EXTRA_SOURCE_SHA256 = "b46897802394dea03e786f86efa3a7f453e15816bf98f4954b60e8b89cee64ff"
MIDDLE_CATALOG_PINS = {
    "apoly/theory165_catalog.py": "8fdd9ebc5de5bdda8aa0f99d558b76a970824135350b4b9972fbd26a181b8c44",
    "apoly/theory166_catalog.py": "6958711477bb390490f131b5b1bf99b7e98701e72c6d11d5c5837eda8b73ce17",
    "apoly/theory167_catalog.py": "4678fe723737f422b7ce8e37e5f552ccecf93bab7ad449e27ced215b93e3f049",
}
SEARCH_SOURCE_PINS = {
    "apoly/theory110_search.py": "1d405741021a5d5e9ffc1a8ee19dc6ad140cfe4ddd46d111d083ed9b8c1e9660",
    "apoly/theory110_closure.py": "d9fb2e2f402ec9d40a14565ed515b935e8d642359618aba6883fddc1db4d4718",
    "apoly/theory111_search.py": "e692b297971c09184bd86a33b597dc008c17921788f21aca7bf565756acb2dd8",
    "apoly/theory111_closure.py": "2ab7fc8ea6350682631af9704d5942540e2ca41ea8ccac50e5eb092228f7af70",
    "apoly/theory112_search.py": "c0176fc4fad52b551d34a2a9a5b87f1c18d10bb10e7abe3c4b6800f70d17527d",
    "apoly/theory112_closure.py": "132787e9b35188354abca3db20afe4385d41722d7c2154fea524bf7d9d2827d2",
    "apoly/theory113_unification_search.py": "7b90ece251c0cb41ee89eb177b5d352da57d2be40796af31047fb524b06c1a4b",
    "apoly/theory113_closure.py": "46cac4b803723ef1d3bdfb2960a7b2e56f27e0649bbcf0fd85abc5e86d3ac853",
    "theory110-search-routes.jsonl": "f15956c4a88aeb9c657c27b55424c20f9cfaabeb717bc6229391c1be4bb0a66d",
    "theory111-search-routes.jsonl": "980d7f03fdf4694752578d14c64292b43da2de48eaf7346baff4e3c7e71b655b",
    "theory112-search-routes.jsonl": "c5d999dd9b4d0cb7c52a61788288c33f7bdc29d151117ee69adb09da5cdaaff6",
    "theory113-search-routes.jsonl": "1369113e8b796aca13416387202fe02ef076a3ee9dce56d76a8f672259d1007e",
    "theory113-storage-search-contract.md": "d9ff31fca20edd17ff8fd7db7f969db89c752d0e56a366f97a5254cb1f7f4240",
}


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def require(condition, reason: str):
    if not condition:
        raise ValueError(reason)


class SourceAddressLookup(dict):
    """Lazy pinned work-address table; only the reader may create entries."""
    def __init__(self, reader):
        super().__init__(); self.reader = reader

    def __missing__(self, key):
        value = self.reader(key); self[key] = value
        return value

    def __deepcopy__(self, memo):
        return self


class DeclaredFields(dict):
    """Literal frozen dataclass fields, not a constructed mathematical object."""


class DeclaredPath(str):
    """Source address syntax only; no filesystem method is exposed."""


class SnapshotSources:
    """Read-only byte snapshots; pins and exact occurrences accompany verdicts.

    Cached bytes are frozen for this audit, not claims about mutable current
    files. verify_unchanged() checks the on-disk sources at publication time.
    """
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.bytes = {}
        self.parsed = {}
        self.indices = {}
        self.pins = {}

    def path(self, relative):
        require(isinstance(relative, str) and relative and not Path(relative).is_absolute(),
                "source must be root-relative")
        path = (self.root / relative).resolve()
        require(path.is_relative_to(self.root), "source escapes root")
        require(path.name != "theory257-blind-key.json", "blind key is not a role source")
        return path

    def raw(self, relative, expected=None):
        if relative not in self.bytes:
            raw = self._read(relative)
            self.bytes[relative] = raw
            self.pins[relative] = sha(raw)
        if expected is not None:
            require(self.pins[relative] == expected, f"source hash mismatch: {relative}")
        return self.bytes[relative]

    def _read(self, relative):
        historical = re.fullmatch(r"git:([0-9a-f]{40}):(.+)", relative)
        if historical:
            self.path(historical[2])  # including the blind-key and root guards
            return subprocess.run(["git", "show", f"{historical[1]}:{historical[2]}"],
                                  cwd=self.root, check=True, capture_output=True).stdout
        return self.path(relative).read_bytes()

    def text(self, relative, expected=None):
        return self.raw(relative, expected).decode()

    def data(self, relative, expected=None):
        raw = self.raw(relative, expected)
        if relative not in self.parsed:
            self.parsed[relative] = ([json.loads(line) for line in raw.splitlines()]
                                     if relative.endswith(".jsonl") else json.loads(raw))
        return self.parsed[relative]

    def ref(self, relative, **locator):
        self.raw(relative)
        return {"path": relative, "sha256": self.pins[relative], **locator}

    def by_id(self, relative, collection=None, expected=None):
        key = (relative, collection)
        data = self.data(relative, expected)
        if key not in self.indices:
            is_lines = relative.endswith(".jsonl")
            values = data if is_lines else data["productions" if collection == "grammar" else collection]
            index = {}
            for number, wrapper in enumerate(values):
                payload = wrapper.get("payload", wrapper) if is_lines else wrapper
                require(payload["id"] not in index, "duplicate source ID")
                loc = ({"line": number + 1, "json_pointer": "/payload" if "payload" in wrapper else ""}
                       if is_lines else {"json_pointer": f"/{collection}/{number}"})
                index[payload["id"]] = (payload, self.ref(relative, **loc))
            self.indices[key] = index
        return self.indices[key]

    def selected_occurrence(self, row):
        address, locator = row["source_address"], row["source_locator"]
        data = self.data(address["path"], address["sha256"])
        if "line" in locator:
            line = locator["line"]
            require(type(line) is int and line >= 1, "invalid selected line")
            data = data[line - 1]
            require(data.get("ordinal", address["ordinal"]) == address["ordinal"],
                    "selected ordinal mismatch")
        payload = json_pointer(data, locator.get("json_pointer", ""))
        require(payload.get("id") == row["record_id"], "selected source ID mismatch")
        require(digest(payload) == row["payload_sha256"] == digest(row["payload"]),
                "selected payload/source mismatch")
        return payload, self.ref(address["path"], **locator)

    def verify_unchanged(self):
        return {relative: sha(self._read(relative)) == expected
                for relative, expected in self.pins.items()}


def literal_assignment(tree, name, function=None):
    scope = tree
    if function is not None:
        scope = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                     and node.name == function)
    for node in ast.walk(scope):
        if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == name
                                               for target in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError(f"missing literal native assignment: {name}")


def dict_fields(node):
    if not isinstance(node, ast.Dict) or any(not isinstance(key, ast.Constant)
                                          or not isinstance(key.value, str) for key in node.keys):
        return None
    return {key.value: value for key, value in zip(node.keys, node.values)}


def receipt_template(tree):
    """Find the inspected nonexecuting declaration, not any receipt-like name."""
    for node in ast.walk(tree):
        fields = dict_fields(node)
        if fields is None:
            continue
        try:
            if (ast.literal_eval(fields["input_sorts"]) == ["ScopedEvidence"]
                    and ast.literal_eval(fields["output_sort"]) == "ClaimReceipt"
                    and ast.literal_eval(fields["semantic_executable"]) is False
                    and ast.literal_eval(fields["arity"]) == 1):
                return node
        except (KeyError, ValueError):
            pass
    raise ValueError("unsupported native receipt declaration")


def expand_receipt_template(node, work, evidence, guards):
    """Evaluate only the seven reviewed literal templates, never Python code."""
    def value(expr):
        if isinstance(expr, ast.Constant):
            return expr.value
        if isinstance(expr, ast.Name):
            if expr.id in ("work", "w"):
                return work
            if expr.id == "GUARDS":
                return guards
        if isinstance(expr, (ast.List, ast.Tuple)):
            return [value(item) for item in expr.elts]
        if isinstance(expr, ast.JoinedStr):
            return "".join(str(value(item.value)) if isinstance(item, ast.FormattedValue)
                           else str(value(item)) for item in expr.values)
        if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Name) and len(expr.args) == 1:
            if expr.func.id == "list" and isinstance(expr.args[0], ast.Name) and expr.args[0].id == "GUARDS":
                return list(guards)
            if expr.func.id in ("expected", "expected_evidence", "evidence_for") and (
                isinstance(expr.args[0], ast.Name) and expr.args[0].id in ("w", "work")
            ):
                return evidence
        raise ValueError("unreviewed native receipt template expression")
    return {key: value(expr) for key, expr in dict_fields(node).items()}


def projection_value(expr, env):
    """Restricted declarative field projection; not eval/import/exec."""
    if isinstance(expr, ast.Constant):
        return expr.value
    if isinstance(expr, ast.Name):
        return env[expr.id]
    if isinstance(expr, ast.Attribute):
        value = projection_value(expr.value, env)
        if isinstance(value, DeclaredPath) and expr.attr in {"name", "stem", "suffix"}:
            return getattr(Path(value), expr.attr)
        require(isinstance(value, DeclaredFields), "attribute is not a reviewed literal record field")
        return value[expr.attr]
    if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Div):
        left, right = projection_value(expr.left, env), projection_value(expr.right, env)
        require(isinstance(left, str) and isinstance(right, str), "only native path concatenation is declarative division")
        return str(Path(left) / right)
    if isinstance(expr, ast.Dict):
        fields = dict_fields(expr)
        if fields is not None:
            return {key: projection_value(item, env) for key, item in fields.items()
                    if not (key == "id" and env.get("__omit_allocated_grammar_id__") and "input_sorts" in fields)}
        result = {}
        for key, item in zip(expr.keys, expr.values):
            if key is None:
                value = projection_value(item, env)
                require(isinstance(value, dict), "projection expansion is not a dictionary")
                result.update(value)
            else:
                result[projection_value(key, env)] = projection_value(item, env)
        return result
    if isinstance(expr, (ast.List, ast.Tuple, ast.Set)):
        result = []
        for item in expr.elts:
            if isinstance(item, ast.Starred):
                result.extend(projection_value(item.value, env))
            else:
                result.append(projection_value(item, env))
        return tuple(result) if isinstance(expr, ast.Tuple) else set(result) if isinstance(expr, ast.Set) else result
    if isinstance(expr, ast.JoinedStr):
        result = ""
        for item in expr.values:
            if isinstance(item, ast.FormattedValue):
                spec = projection_value(item.format_spec, env) if item.format_spec else ""
                result += format(projection_value(item.value, env), spec)
            else:
                result += projection_value(item, env)
        return result
    if isinstance(expr, ast.Subscript):
        return projection_value(expr.value, env)[projection_value(expr.slice, env)]
    if isinstance(expr, ast.Slice):
        return slice(*(projection_value(value, env) if value is not None else None
                       for value in (expr.lower, expr.upper, expr.step)))
    if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.USub):
        return -projection_value(expr.operand, env)
    if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.Not):
        return not projection_value(expr.operand, env)
    if isinstance(expr, ast.DictComp):
        result = {}
        def expand(index, local):
            if index == len(expr.generators):
                result[projection_value(expr.key, local)] = projection_value(expr.value, local)
                return
            gen = expr.generators[index]
            values = list(projection_value(gen.iter, local))
            require(len(values) <= 2000, "dictionary declaration bound")
            for value in values:
                nested = dict(local); bind_projection(gen.target, value, nested)
                if all(projection_value(test, nested) for test in gen.ifs):
                    expand(index + 1, nested)
        expand(0, env)
        return result
    if isinstance(expr, ast.BoolOp) and isinstance(expr.op, (ast.Or, ast.And)):
        value = projection_value(expr.values[0], env)
        for item in expr.values[1:]:
            if (isinstance(expr.op, ast.Or) and value) or (isinstance(expr.op, ast.And) and not value):
                return value
            value = projection_value(item, env)
        return value
    if isinstance(expr, ast.BinOp) and isinstance(expr.op, (ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Mod)):
        left, right = projection_value(expr.left, env), projection_value(expr.right, env)
        if isinstance(expr.op, ast.Add):
            return left + right
        if isinstance(expr.op, ast.Sub):
            return left - right
        if isinstance(expr.op, ast.FloorDiv):
            return left // right
        if isinstance(expr.op, ast.Mod):
            return left % right
        return left * right
    if isinstance(expr, ast.Compare) and len(expr.ops) == len(expr.comparators) == 1:
        left, right = projection_value(expr.left, env), projection_value(expr.comparators[0], env)
        if isinstance(expr.ops[0], ast.Eq):
            return left == right
        if isinstance(expr.ops[0], ast.In):
            return left in right
        if isinstance(expr.ops[0], ast.NotIn):
            return left not in right
        comparisons = {ast.NotEq: lambda: left != right, ast.Lt: lambda: left < right,
                       ast.LtE: lambda: left <= right, ast.Gt: lambda: left > right,
                       ast.GtE: lambda: left >= right, ast.Is: lambda: left is right,
                       ast.IsNot: lambda: left is not right}
        if type(expr.ops[0]) in comparisons:
            return comparisons[type(expr.ops[0])]()
        raise ValueError("unreviewed comparison")
    if isinstance(expr, ast.Compare) and len(expr.ops) > 1:
        values = [expr.left, *expr.comparators]
        return all(projection_value(ast.Compare(left=values[i], ops=[op], comparators=[values[i+1]]), env)
                   for i, op in enumerate(expr.ops))
    if isinstance(expr, ast.IfExp):
        test = projection_value(expr.test, env)
        require(isinstance(test, (bool, int, str, list, tuple, dict)) or test is None,
                "native conditional has no literal truth value")
        return projection_value(expr.body if test else expr.orelse, env)
    if isinstance(expr, (ast.ListComp, ast.SetComp, ast.GeneratorExp)):
        require(len(expr.generators) == 1, "unreviewed nested comprehension")
        generator = expr.generators[0]
        result = []
        for item in projection_value(generator.iter, env):
            local = dict(env)
            bind_projection(generator.target, item, local)
            if all(projection_value(test, local) for test in generator.ifs):
                result.append(projection_value(expr.elt, local))
        return set(result) if isinstance(expr, ast.SetComp) else result
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Name):
        if expr.func.id == "Path" and env.get("__declaration_paths__"):
            require(len(expr.args) == 1, "native path syntax arity")
            return DeclaredPath(projection_value(expr.args[0], env))
        if expr.func.id == "lane" and "__rrsj_lane__" in env:
            require(projection_value(expr.args[0], env) == env["work"], "RRSJ Work lane changed")
            return env["__rrsj_lane__"]
        if expr.func.id == "primary_evidence" and "__rrsj_evidence__" in env:
            require(projection_value(expr.args[0], env) == env["work"], "RRSJ evidence Work changed")
            return env["__rrsj_evidence__"]
        if expr.func.id in {"receipts", "receipt_map", "_receipt_map", "evidence_map"} and "__address_table__" in env:
            return env["__address_table__"]
        if expr.func.id in env.get("__record_schemas__", {}):
            fields, defaults = env["__record_schemas__"][expr.func.id]
            require(len(expr.args) <= len(fields), "literal dataclass arity")
            values = deepcopy(defaults)
            values.update(zip(fields, (projection_value(a, env) for a in expr.args)))
            for kw in expr.keywords:
                require(kw.arg in fields, "unknown literal dataclass field")
                values[kw.arg] = projection_value(kw.value, env)
            require(set(values) == set(fields), "literal dataclass required field absent")
            return DeclaredFields(values)
        if expr.func.id in {"phase", "phase_for"} and "__phase_lookup__" in env:
            return env["__phase_lookup__"][projection_value(expr.args[0], env)]
        if expr.func.id == "load" and "__json_source__" in env:
            require(len(expr.args) == 1, "source load arity")
            return env["__json_source__"](projection_value(expr.args[0], env))
        if expr.func.id in {"file_digest", "digest_file"} and "__source_digest__" in env:
            require(len(expr.args) == 1 and not expr.keywords, "native source digest arity")
            return env["__source_digest__"](projection_value(expr.args[0], env))
        if expr.func.id == "str" and env.get("__declaration_paths__"):
            require(len(expr.args) == 1, "native source path string arity")
            value = projection_value(expr.args[0], env)
            require(isinstance(value, (str, int, float, list, tuple, dict, bool)) or value is None,
                    "nonliteral str conversion")
            return str(value)
        if expr.func.id in {"safe", "_slug"} and "__safe_pattern__" in env:
            require(len(expr.args) == 1, "safe slug arity")
            pattern, replacement, trim = env["__safe_pattern__"]
            value = str(projection_value(expr.args[0], env))
            return re.sub(pattern, replacement, value.lower() if env.get("__safe_lower__", True) else value).strip(trim)
        if expr.func.id in {"phase_name", "cap"} and env.get("__native_cap__"):
            require(len(expr.args) == 1, "native cap arity")
            return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", projection_value(expr.args[0], env)) if x)
        if expr.func.id in {"expected", "expected_evidence", "work_evidence", "evidence_link", "evidence_for"} and "__receipt_resolver__" in env:
            require(len(expr.args) == 1, "native receipt accessor arity")
            return env["__receipt_resolver__"](projection_value(expr.args[0], env))
        if expr.func.id in {"title", "work_title"} and "__title_resolver__" in env:
            return env["__title_resolver__"](projection_value(expr.args[0], env))
        if expr.func.id in env.get("__declarative_helpers__", {}):
            fn = env["__declarative_helpers__"][expr.func.id]
            depth = env.get("__declaration_depth__", 0)
            require(depth < 8, "declarative helper recursion bound")
            local = {**env, "__declaration_depth__": depth + 1}
            names = [a.arg for a in fn.args.args]
            for name, default in zip(names[len(names)-len(fn.args.defaults):], fn.args.defaults):
                local[name] = projection_value(default, env)
            for arg, default in zip(fn.args.kwonlyargs, fn.args.kw_defaults):
                if default is not None:
                    local[arg.arg] = projection_value(default, env)
            require(len(expr.args) <= len(names) or fn.args.vararg is not None, "declarative helper argument count")
            local.update(zip(names, (projection_value(a, env) for a in expr.args)))
            if fn.args.vararg:
                local[fn.args.vararg.arg] = [projection_value(a, env) for a in expr.args[len(names):]]
            kwargs = {}
            for kw in expr.keywords:
                if kw.arg is None:
                    kwargs.update(projection_value(kw.value, env))
                else:
                    kwargs[kw.arg] = projection_value(kw.value, env)
            named = set(names) | {arg.arg for arg in fn.args.kwonlyargs}
            local.update({k: v for k, v in kwargs.items() if k in named})
            if fn.args.kwarg:
                local[fn.args.kwarg.arg] = {k: v for k, v in kwargs.items() if k not in named}
            return declarative_helper_body(fn.body, local)
        if expr.func.id == "cap" and env.get("__native_cap__"):
            require(len(expr.args) == 1, "invalid native cap arity")
            return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", projection_value(expr.args[0], env)) if x)
        if expr.func.id == "node" and "__native_node__" in env:
            function = env["__native_node__"]
            names = [arg.arg for arg in function.args.args]
            values = [projection_value(arg, env) for arg in expr.args]
            local = dict(env)
            for name, default in zip(names[-len(function.args.defaults):], function.args.defaults):
                local[name] = projection_value(default, env)
            local.update(zip(names, values))
            local.update({kw.arg: projection_value(kw.value, env) for kw in expr.keywords})
            if len(function.body) == 1 and isinstance(function.body[0], ast.Return):
                return projection_value(function.body[0].value, local)
            require(len(function.body) == 3 and isinstance(function.body[0], ast.Assign)
                    and isinstance(function.body[1], ast.If) and isinstance(function.body[2], ast.Return),
                    "unreviewed native node helper")
            row = projection_value(function.body[0].value, local)
            require(ast.unparse(function.body[1]) == "if features is not None:\n    row['features'] = [features]",
                    "unreviewed native optional features projection")
            if local["features"] is not None:
                row["features"] = [local["features"]]
            return row
        if expr.func.id in ("expected", "expected_evidence", "work_evidence", "evidence_link", "evidence_for") and "__work_evidence__" in env:
            require(len(expr.args) == 1 and projection_value(expr.args[0], env) == env["work"],
                    "receipt projection changed work identity")
            return env["__work_evidence__"]
        if expr.func.id == "phase" and "__phase__" in env:
            require(len(expr.args) == 1 and projection_value(expr.args[0], env) == env["work"],
                    "phase projection changed work identity")
            return env["__phase__"]
        if expr.func.id in ("work_title", "title") and "__work_title__" in env:
            require(len(expr.args) == 1 and projection_value(expr.args[0], env) == env["work"],
                    "work title projection changed identity")
            return env["__work_title__"]
        if expr.func.id == "str" and "__work_evidence__" in env:
            source = ast.unparse(expr)
            require(re.fullmatch(r"str\((?:evidence|receipts|ev)\[(?:work|w)\]\.relative_to\(ROOT\)\)", source),
                    "unsupported work evidence projection")
            return env["__work_evidence__"]
        if expr.func.id == "isinstance" and len(expr.args) == 2 and isinstance(expr.args[1], ast.Name):
            types = {"dict": dict, "list": list, "str": str, "tuple": tuple, "int": int}
            require(expr.args[1].id in types, "native literal type test outside known data types")
            return isinstance(projection_value(expr.args[0], env), types[expr.args[1].id])
        args = [projection_value(arg, env) for arg in expr.args]
        if expr.func.id == "zip" and all(kw.arg == "strict" for kw in expr.keywords):
            return list(zip(*args, **{kw.arg: projection_value(kw.value, env) for kw in expr.keywords}))
        if expr.func.id == "next" and len(args) == 1 and not expr.keywords:
            return next(iter(args[0]))
        if expr.func.id in ("range", "enumerate", "list", "len", "tuple", "set", "max", "min", "sum", "int", "bool", "sorted", "any") and not expr.keywords:
            functions = {"range": range, "enumerate": enumerate, "list": list, "len": len, "tuple": tuple, "set": set,
                         "max": max, "min": min, "sum": sum, "int": int, "bool": bool, "sorted": sorted, "any": any}
            return functions[expr.func.id](*args)
        if expr.func.id == "dict" and len(args) == 1 and not expr.keywords:
            return dict(args[0])
        if expr.func.id == "dict" and not args:
            return {kw.arg: projection_value(kw.value, env) for kw in expr.keywords if kw.arg is not None}
        if expr.func.id == "fibre" and "__fibre__" in env and not args:
            return {**env["__fibre__"], **{kw.arg: projection_value(kw.value, env) for kw in expr.keywords}}
        if expr.func.id in env.get("__fibres__", {}) and not args:
            return {**env["__fibres__"][expr.func.id], **{kw.arg: projection_value(kw.value, env) for kw in expr.keywords}}
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "get":
        obj = projection_value(expr.func.value, env)
        require(isinstance(obj, dict) and not expr.keywords, "projection get is not a dictionary access")
        return obj.get(*(projection_value(arg, env) for arg in expr.args))
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "pop":
        obj = projection_value(expr.func.value, env)
        require(isinstance(obj, dict) and not expr.keywords, "native projection pop requires a local source dictionary")
        return obj.pop(*(projection_value(arg, env) for arg in expr.args))
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "setdefault":
        obj = projection_value(expr.func.value, env)
        require(isinstance(obj, dict) and not expr.keywords, "source dictionary default required")
        return obj.setdefault(*(projection_value(arg, env) for arg in expr.args))
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and env.get("__declaration_paths__"):
        if expr.func.attr == "sub" and isinstance(expr.func.value, ast.Name) and expr.func.value.id == "re":
            require(len(expr.args) == 3 and not expr.keywords, "native regex slug projection arity")
            pattern, replacement, value = (projection_value(arg, env) for arg in expr.args)
            require(pattern in {"[^A-Za-z0-9]", "[^A-Za-z0-9]+"} and replacement == "", "unreviewed declaration slug regex")
            return re.sub(pattern, replacement, value)
        if expr.func.attr == "relative_to":
            require(len(expr.args) == 1 and isinstance(expr.args[0], ast.Name) and expr.args[0].id == "ROOT",
                    "source address must be ROOT relative")
            value = projection_value(expr.func.value, env)
            require(isinstance(value, str) and not Path(value).is_absolute(), "native relative source path required")
            return value
        if expr.func.attr == "read_text":
            require(not expr.args and not expr.keywords, "native source text read arity")
            return env["__text_source__"](projection_value(expr.func.value, env))
        if expr.func.attr == "exists":
            require(not expr.args and not expr.keywords, "native source existence arity")
            return env["__source_exists__"](projection_value(expr.func.value, env))
        if expr.func.attr == "loads" and isinstance(expr.func.value, ast.Name) and expr.func.value.id == "json":
            return json.loads(projection_value(expr.args[0], env))
    if (isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute)
            and expr.func.attr in {"items", "keys", "values"} and not expr.args and not expr.keywords):
        value = projection_value(expr.func.value, env)
        require(isinstance(value, dict), "source dictionary projection required")
        return list(getattr(value, expr.func.attr)())
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "index":
        value = projection_value(expr.func.value, env)
        require(isinstance(value, (list, tuple)) and len(expr.args) == 1 and not expr.keywords,
                "declarative index is not an exact finite source-list lookup")
        return value.index(projection_value(expr.args[0], env))
    if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr in {"upper", "lower", "title", "split", "rsplit", "splitlines", "join", "startswith", "endswith", "replace", "removeprefix", "removesuffix"}:
        value = projection_value(expr.func.value, env)
        require(isinstance(value, str) and not expr.keywords, "projection method is not a source string operation")
        return getattr(value, expr.func.attr)(*(projection_value(arg, env) for arg in expr.args))
    raise ValueError("unreviewed native projection expression: " + ast.unparse(expr))


class _DeclarationReturn(Exception):
    pass


class _DeclarationContinue(Exception):
    pass


def declarative_helper_body(statements, env):
    """Interpret only literal field-building helpers, never theorem/checker code."""
    try:
        return _declarative_helper_statements(statements, env)
    except _DeclarationReturn as result:
        return result.args[0]


def _declarative_helper_statements(statements, env):
    yielded = []
    for statement in statements:
        if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant):
            continue
        if isinstance(statement, ast.Assert):
            require(bool(projection_value(statement.test, env)), "native literal helper assertion failed")
        elif isinstance(statement, ast.Continue):
            raise _DeclarationContinue()
        elif isinstance(statement, ast.Assign):
            value = projection_value(statement.value, env)
            for target in statement.targets:
                if isinstance(target, ast.Subscript):
                    container = projection_value(target.value, env)
                    require(isinstance(container, dict), "helper mutation outside local field dictionary")
                    container[projection_value(target.slice, env)] = value
                else:
                    bind_projection(target, value, env)
        elif (isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call)
              and isinstance(statement.value.func, ast.Attribute) and statement.value.func.attr in {"update", "append", "extend", "add"}):
            call = statement.value
            target = projection_value(call.func.value, env)
            if call.func.attr in {"append", "extend", "add"}:
                require(isinstance(target, list if call.func.attr != "add" else set) and len(call.args) == 1
                        and not call.keywords, "native helper finite collection mutation required")
                getattr(target, call.func.attr)(projection_value(call.args[0], env))
                continue
            require(isinstance(target, dict), "helper update is not local field dictionary")
            for arg in call.args:
                target.update(projection_value(arg, env))
            for kw in call.keywords:
                if kw.arg is None:
                    target.update(projection_value(kw.value, env))
                else:
                    target[kw.arg] = projection_value(kw.value, env)
        elif isinstance(statement, ast.Return):
            raise _DeclarationReturn(projection_value(statement.value, env))
        elif isinstance(statement, ast.If):
            test = projection_value(statement.test, env)
            result = _declarative_helper_statements(statement.body if test else statement.orelse, env)
            if isinstance(result, list):
                yielded.extend(result)
        elif isinstance(statement, ast.For):
            values = list(projection_value(statement.iter, env))
            require(len(values) <= 2000, "helper finite loop bound")
            for value in values:
                local = dict(env); bind_projection(statement.target, value, local)
                try:
                    result = _declarative_helper_statements(statement.body, local)
                except _DeclarationContinue:
                    continue
                if isinstance(result, list):
                    yielded.extend(result)
        elif isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Yield):
            yielded.append(projection_value(statement.value.value, env))
        elif isinstance(statement, ast.AugAssign) and isinstance(statement.op, ast.Add):
            require(isinstance(statement.target, ast.Name), "helper list extension target")
            old = env[statement.target.id]; value = projection_value(statement.value, env)
            require(isinstance(old, list) and isinstance(value, (list, tuple)), "helper finite list extension")
            old.extend(value)
        else:
            raise ValueError("nondeclarative helper statement")
    return yielded or None


def declaration_projections(tree, initial):
    """Native literal constructor/open-port declarations, with exact AST sites.

    Unsupported dynamic inputs are not wildcard values. Only completely
    evaluated append/extend or literal list assignment sites are returned.
    This is a declaration interpreter: it has no theorem or runtime authority.
    """
    output = []
    def keep(value, line, function, variable):
        if isinstance(value, (list, tuple)):
            for row in value:
                keep(row, line, function, variable)
        elif isinstance(value, dict):
            for c in ("nodes", "edges", "grammar", "productions", "proof_routes"):
                if c in value and isinstance(value[c], (list, tuple)):
                    keep(value[c], line, function, c)
            collection = ("grammar" if {"name", "arity", "input_sorts", "output_sort"} <= value.keys()
                          else "edges" if {"id", "source", "target", "kind"} <= value.keys()
                          else "proof_routes" if {"id", "role", "status"} <= value.keys() and
                                               any(k in value for k in ("evidence", "route", "works", "payload"))
                          else "nodes" if ({"id", "rank", "lineage", "carrier"} <= value.keys()
                                           or {"id", "name", "lineage", "features", "fiber"} <= value.keys())
                          else None)
            if collection and variable in {"rows", "result", "canonical_rows", "nodes", "edges", "new_nodes", "new_edges", "edge_rows", "productions",
                                           "routes", "proof_routes", "new_routes", "native_routes", "work_routes",
                                           "candidates", "reflective", "hostile", "independent", "formal"}:
                output.append((collection, deepcopy(value), line, function))
    def walk(statements, env, function):
        for statement in statements:
            try:
                if isinstance(statement, ast.Assign):
                    if (len(statement.targets) == 1 and isinstance(statement.targets[0], (ast.Tuple, ast.List))
                            and isinstance(statement.value, (ast.Tuple, ast.List))
                            and len(statement.targets[0].elts) == len(statement.value.elts)):
                        # Each literal component has its own source expression.
                        # An unavailable parent reconstruction is not a wildcard
                        # and does not erase a separate literal local [] field.
                        for target, expression in zip(statement.targets[0].elts, statement.value.elts):
                            try:
                                value = projection_value(expression, env)
                                bind_projection(target, value, env)
                                if isinstance(target, ast.Name):
                                    keep(value, statement.lineno, function, target.id)
                            except (ValueError, KeyError, TypeError, IndexError):
                                continue
                        continue
                    value = projection_value(statement.value, env)
                    for target in statement.targets:
                        if isinstance(target, ast.Subscript):
                            container = projection_value(target.value, env)
                            require(isinstance(container, dict), "native declaration assignment outside local dictionary")
                            container[projection_value(target.slice, env)] = value
                        else:
                            bind_projection(target, value, env)
                        if isinstance(target, ast.Name):
                            keep(value, statement.lineno, function, target.id)
                elif isinstance(statement, ast.AugAssign) and isinstance(statement.op, ast.Add):
                    require(isinstance(statement.target, ast.Name), "native declaration append target")
                    value = projection_value(statement.value, env)
                    old = env[statement.target.id]
                    require(isinstance(old, list) and isinstance(value, (list, tuple)), "native list extension required")
                    old.extend(value)
                elif isinstance(statement, ast.For):
                    values = list(projection_value(statement.iter, env))
                    require(len(values) <= 2000, "declaration loop bound")
                    for item in values:
                        local = dict(env)
                        bind_projection(statement.target, item, local)
                        walk(statement.body, local, function)
                elif isinstance(statement, ast.If):
                    test = projection_value(statement.test, env)
                    walk(statement.body if test else statement.orelse, env, function)
                elif isinstance(statement, ast.Return):
                    keep(projection_value(statement.value, env), statement.lineno, function,
                         "rows" if "grammar" in function else "nodes")
                elif isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
                    call = statement.value
                    if isinstance(call.func, ast.Attribute) and call.func.attr in {"pop", "setdefault"}:
                        projection_value(call, env)
                    if isinstance(call.func, ast.Attribute) and call.func.attr == "update":
                        container = projection_value(call.func.value, env)
                        require(isinstance(container, dict), "declaration field update requires dictionary")
                        for arg in call.args:
                            container.update(projection_value(arg, env))
                        container.update({kw.arg: projection_value(kw.value, env) for kw in call.keywords if kw.arg})
                    if (isinstance(call.func, ast.Attribute) and call.func.attr in {"append", "extend"}
                            and len(call.args) == 1):
                        value = projection_value(call.args[0], env)
                        target = projection_value(call.func.value, env)
                        require(isinstance(target, list), "declaration append target is not a finite list")
                        variable = call.func.value.id if isinstance(call.func.value, ast.Name) else "nodes"
                        keep(value, statement.lineno, function, variable)
                        if isinstance(target, list):
                            if call.func.attr == "append":
                                target.append(value)
                            else:
                                target.extend(value)
            except (ValueError, KeyError, TypeError, IndexError, AttributeError):
                continue
    for fn in tree.body:
        if isinstance(fn, ast.FunctionDef) and fn.name in {
                "grammar_rows", "grammar_additions", "additions", "atlas_additions", "atlas_rows",
                "semantic_graph", "build_grammar", "grammar_bundle", "atlas_bundle", "semantic_rows", "write_final_delta"}:
            local = deepcopy(initial)
            local["__omit_allocated_grammar_id__"] = "grammar" in fn.name
            walk(fn.body, local, fn.name)
    latest = {}
    for entry in output:
        collection, value, _line, _function = entry
        identity = value.get("id") if collection != "grammar" else (
            value.get("name"), tuple(value.get("input_sorts", ())), value.get("output_sort"))
        latest[(collection, identity)] = entry
    return list(latest.values())


def bind_projection(target, value, env):
    if isinstance(target, ast.Name):
        env[target.id] = value
    elif isinstance(target, (ast.Tuple, ast.List)):
        starred = [i for i, t in enumerate(target.elts) if isinstance(t, ast.Starred)]
        if starred:
            require(len(starred) == 1 and len(value) >= len(target.elts) - 1, "starred projection arity")
            i = starred[0]; count = len(value) - len(target.elts) + 1
            values = list(value[:i]) + [list(value[i:i+count])] + list(value[i+count:])
            targets = [t.value if isinstance(t, ast.Starred) else t for t in target.elts]
        else:
            require(len(target.elts) == len(value), "projection tuple arity mismatch")
            targets, values = target.elts, value
        for left, right in zip(targets, values):
            bind_projection(left, right, env)
    else:
        raise ValueError("unreviewed projection binding")


def literal_environment(tree):
    env = {"ROOT": "", "__declarative_helpers__": {fn.name: fn for fn in tree.body
           if isinstance(fn, ast.FunctionDef) and fn.name in {"F", "fibre", "T", "phase", "topics"}
           and not (fn.name == "phase" and any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                                              and node.func.id == "next" for node in ast.walk(fn)))}}
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "Rule" and all(isinstance(x, ast.AnnAssign) for x in node.body):
            if any(ast.unparse(d) == "dataclass(frozen=True)" for d in node.decorator_list):
                fields = [x.target.id for x in node.body if isinstance(x.target, ast.Name)]
                defaults = {x.target.id: ast.literal_eval(x.value) for x in node.body if x.value is not None}
                env.setdefault("__record_schemas__", {})[node.name] = (fields, defaults)
        if isinstance(node, ast.Assign):
            try:
                value = ast.literal_eval(node.value)
            except (ValueError, TypeError):
                try:
                    value = projection_value(node.value, env)
                except (ValueError, TypeError, KeyError):
                    continue
            for target in node.targets:
                try:
                    bind_projection(target, value, env)
                except ValueError:
                    pass
    return env


def literal_groupings(tree):
    """Extract only native literal/combinatorial incidence declarations.

    Calls that load mathematics, witnesses or computed theorem outputs are
    unsupported. This interpreter describes publication grouping, never
    validates rank/coherence/authority claims carried by its fields.
    """
    global_env = {**literal_environment(tree), "cells": [], "phase_cells": [], "bridge_cells": []}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try:
                value = ast.literal_eval(node.value)
                for target in node.targets:
                    bind_projection(target, value, global_env)
            except (ValueError, TypeError):
                pass
        if isinstance(node, ast.FunctionDef) and node.name == "fibre":
            for statement in node.body:
                if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Dict):
                    try:
                        global_env["__fibre__"] = ast.literal_eval(statement.value)
                    except (ValueError, TypeError):
                        pass
                if isinstance(statement, ast.Return) and isinstance(statement.value, ast.Dict):
                    dictionary = statement.value
                    base = ast.Dict(keys=[key for key in dictionary.keys if key is not None],
                                    values=[value for key, value in zip(dictionary.keys, dictionary.values) if key is not None])
                    spreads = [value for key, value in zip(dictionary.keys, dictionary.values) if key is None]
                    if all(isinstance(value, ast.Name) and value.id == "updates" for value in spreads):
                        try:
                            global_env["__fibre__"] = ast.literal_eval(base)
                        except (ValueError, TypeError):
                            pass
    output = []
    def keep(value, line):
        if isinstance(value, dict) and {"id", "name", "rank", "status", "incidence"} <= value.keys():
            output.append((value, line))
        elif isinstance(value, (list, tuple)):
            for row in value:
                keep(row, line)
    def walk(statements, env):
        for statement in statements:
            try:
                if isinstance(statement, ast.Assign):
                    value = projection_value(statement.value, env)
                    for target in statement.targets:
                        bind_projection(target, value, env)
                    keep(value, statement.lineno)
                elif isinstance(statement, ast.For):
                    values = list(projection_value(statement.iter, env))
                    require(len(values) <= 2000, "grouping loop exceeds reviewed finite bound")
                    for value in values:
                        local = dict(env)
                        bind_projection(statement.target, value, local)
                        walk(statement.body, local)
                elif isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
                    call = statement.value
                    if (isinstance(call.func, ast.Attribute) and call.func.attr in ("append", "extend")
                            and isinstance(call.func.value, ast.Name) and len(call.args) == 1):
                        value = projection_value(call.args[0], env)
                        keep(value, statement.lineno)
                        name = call.func.value.id
                        if name in ("cells", "phase_cells", "bridge_cells"):
                            env.setdefault(name, [])
                            if call.func.attr == "append":
                                env[name].append(value)
                            else:
                                env[name].extend(value)
            except (ValueError, KeyError, TypeError, IndexError, AttributeError):
                # Unsupported expressions do not turn into wildcards. Their
                # dictionaries have no emitted applicability instance.
                continue
    for function in tree.body:
        if isinstance(function, ast.FunctionDef) and any(
                isinstance(n, ast.Constant) and n.value == "incidence" for n in ast.walk(function)):
            walk(function.body, deepcopy(global_env))
    result = {}
    for row, line in output:
        result.setdefault(row["id"], (row, line))
    return result


class RoleKernels:
    def __init__(self, selected_rows, root=ROOT):
        self.sources = SnapshotSources(root)
        self.selected_sources = {}
        self.selected_receipt_candidates = {}
        for row in selected_rows:
            key = (row["collection"], row["source_address"]["path"])
            expected = row["source_address"]["sha256"]
            require(self.selected_sources.get(key, expected) == expected, "conflicting selection pins")
            self.selected_sources[key] = expected
            family = re.search(r"theory(\d+)", row["source_address"]["path"])
            payload = row["payload"]
            work = payload.get("work")
            if type(work) is not int:
                match_work = re.search(r"(?:e-)?work-(\d+)$", row["record_id"])
                work = int(match_work[1]) if match_work else None
            if work is None and isinstance(payload.get("works"), list) and len(payload["works"]) == 1:
                work = payload["works"][0]
            evidence = payload.get("evidence", payload.get("carrier"))
            if family and type(work) is int and isinstance(evidence, str) and evidence.endswith(".json"):
                self.selected_receipt_candidates.setdefault((int(family[1]), work), set()).add(evidence)
        publication = {}
        self.trees = {}
        for number in PUBLICATION_THEORIES:
            path = f"apoly/theory{number}_publication.py"
            self.trees[number] = ast.parse(self.sources.text(path))
            publication[path] = self.sources.pins[path]
        require(digest(publication) == PUBLICATION_SOURCE_SET_SHA256,
                "reviewed publication source set changed")
        for path, expected in SEARCH_SOURCE_PINS.items():
            self.sources.raw(path, expected)
        self.search_trees = {
            number: ast.parse(self.sources.text(
                f"apoly/theory{number}_{'unification_search' if number == 113 else 'search'}.py"))
            for number in (110, 111, 112, 113)
        }
        self.search_specs = {
            110: literal_assignment(self.search_trees[110], "templates", "_indexed_routes"),
            111: literal_assignment(self.search_trees[111], "specs", "build2730"),
            112: literal_assignment(self.search_trees[112], "specs", "build2793"),
        }
        function = next(node for node in self.search_trees[113].body if isinstance(node, ast.FunctionDef)
                        and node.name == "search_specs")
        self.search_specs[113] = ast.literal_eval(next(node.value for node in function.body
                                                      if isinstance(node, ast.Return)))
        self.publication_pins = publication
        self.extension_trees = {}
        extension = {}
        for path in EXTENSION_PATHS:
            self.extension_trees[path] = ast.parse(self.sources.text(path))
            extension[path] = self.sources.pins[path]
        require(digest(extension) == EXTENSION_SOURCE_SET_SHA256,
                "reviewed extension source set changed")
        self.extension_pins = extension
        self.middle_trees = {number: ast.parse(self.sources.text(path)) for number, path in MIDDLE_WORK_PATHS.items()}
        self.middle_pins = {path: self.sources.pins[path] for path in MIDDLE_WORK_PATHS.values()}
        require(digest(self.middle_pins) == MIDDLE_WORK_SOURCE_SET_SHA256,
                "reviewed middle-era work sources changed")
        self.middle_catalogs = {int(re.search(r"theory(\d+)", path)[1]):
                                literal_environment(ast.parse(self.sources.text(path, pin)))
                                for path, pin in MIDDLE_CATALOG_PINS.items()}
        self.route_index = None
        self.schema_cache = {}
        self.grouping_cache = {}
        self.middle_cache = {}
        self.client_cache = {}
        self.declaration_cache = {}
        self.declaration_env_cache = {}
        self.declaration_extra_trees = {n: ast.parse(self.sources.text(path)) for n, path in DECLARATION_EXTRA_PATHS.items()}
        require(digest({path: self.sources.pins[path] for path in DECLARATION_EXTRA_PATHS.values()}) == DECLARATION_EXTRA_SOURCE_SHA256,
                "reviewed extra declaration sources changed")

    def _literal_declaration(self, payload, theory, collection, address):
        """Interpret a native declaration without validating its named theorem.

        This kernel retains every actual source field and does not set a
        mathematical or executable authority flag, even if the publisher did.
        """
        if theory == 109:
            return self._rrsj_declaration(payload, collection, address)
        if theory in MIDDLE_WORK_PATHS:
            path, tree = MIDDLE_WORK_PATHS[theory], self.middle_trees[theory]
        elif theory in PUBLICATION_THEORIES:
            path, tree = f"apoly/theory{theory}_publication.py", self.trees[theory]
        elif theory in SIDECAR_THEORIES:
            path = f"apoly/theory{theory}_integration.py"
            tree = self.extension_trees[path]
        elif theory in DECLARATION_EXTRA_PATHS:
            path, tree = DECLARATION_EXTRA_PATHS[theory], self.declaration_extra_trees[theory]
        else:
            raise ValueError("literal declaration generator era not reviewed")
        if theory == 158 and "theory158-supplement/" in address["path"]:
            path = "apoly/theory158_supplement_atlas.py"
            self.sources.raw(path, "6f697fbdc1764e5f2af313dcbd2caa5b625118e4dc34318fd5238b3f70b6568f")
            tree = ast.parse(self.sources.text(path))
        if theory in (112, 113) and collection == "grammar":
            path = f"apoly/theory{theory}_" + ("search.py" if theory == 112 else "unification_search.py")
            tree = self.search_trees[theory]
        if "/final/" in address["path"] and theory in range(110, 129):
            path = f"apoly/theory{theory}_capstone.py"
            tree = ast.parse(self.sources.text(path))
        work, evidence = payload.get("work"), payload.get("evidence")
        work_match = re.fullmatch(rf"t{theory}-(?:e-)?work-(\d+)", payload["id"])
        if work_match:
            work = int(work_match[1])
            if evidence is None:
                links = re.findall(r"\((evidence/[^)]+\.json)\)", self.sources.text(f"work-{work}.md"))
                require(bool(links), "actual Work address has no receipt")
                evidence = links[-1]
        refs = [self.sources.ref(path)]
        receipt = None
        if type(work) is int and isinstance(evidence, str) and evidence.endswith(".json"):
            candidate = self.sources.data(evidence)
            if type(candidate.get("work")) is int:
                historical = re.fullmatch(r"git:([0-9a-f]{40}):(.+)", evidence)
                if historical:
                    receipt = deepcopy(candidate)
                    origin = f"git:{historical[1]}:"
                    work_path = origin + f"work-{candidate['work']}.md"
                    work_text = self.sources.text(work_path)
                    require(f"({historical[2]})" in work_text, "historical Work does not link historical receipt")
                    receipt["actual_work_document_links"] = re.findall(r"\]\(([^)]+\.md)\)", work_text)
                    if receipt.get("document") is not None:
                        require(receipt["document"] in receipt["actual_work_document_links"],
                                "historical receipt/document identity mismatch")
                    evidence_refs = [self.sources.ref(evidence), self.sources.ref(work_path)] + [
                        self.sources.ref(origin + document) for document in receipt["actual_work_document_links"]]
                elif theory <= 138 or theory == 173:
                    receipt = deepcopy(candidate)
                    work_path = f"work-{candidate['work']}.md"
                    work_text = self.sources.text(work_path)
                    require(re.search(rf"^# Work {candidate['work']}(?:\D|$)", work_text), "native scanner work header mismatch")
                    receipt["actual_work_document_links"] = re.findall(r"\]\(([^)]+\.md)\)", work_text)
                    receipt["actual_work_evidence_links"] = re.findall(r"\((evidence/[^)]+\.json)\)", work_text)
                    evidence_refs = [self.sources.ref(evidence), self.sources.ref(work_path)]
                    if isinstance(receipt.get("document"), str):
                        evidence_refs.append(self.sources.ref(receipt["document"]))
                else:
                    receipt, evidence_refs = self._work_evidence(theory, candidate["work"], evidence, allow_document_link=True)
                    require(f"({receipt['document']})" in self.sources.text(f"work-{candidate['work']}.md"),
                            "source receipt document is not the actual Work's claim document")
                refs.extend(evidence_refs)
            else:
                refs.append(self.sources.ref(evidence))
        key = (path, "native-declarations")
        if key not in self.declaration_cache:
            if path not in self.declaration_env_cache:
                imported_env = {}; helper_sources = []
                for item in tree.body:
                    if (isinstance(item, ast.ImportFrom) and item.module and
                            re.fullmatch(rf"theory{theory}_(common|campaign|catalog|search|interactions|assurance|reflection|relation)", item.module)):
                        imported_path = f"apoly/{item.module}.py"
                        imported_tree = ast.parse(self.sources.text(imported_path))
                        literals = literal_environment(imported_tree)
                        imported_env.update({name.asname or name.name: literals[name.name] for name in item.names if name.name in literals})
                        helper_sources.append(self.sources.ref(imported_path))
                        for fn in imported_tree.body:
                            if isinstance(fn, ast.FunctionDef) and (fn.name, theory) in {("new_rule_specs", 114), ("provisional_rules", 115)}:
                                imported_env.setdefault("__imported_helpers__", {})[fn.name] = fn
                            if isinstance(fn, ast.FunctionDef) and fn.name == "chart" and theory == 142:
                                imported_env.setdefault("__imported_helpers__", {})[fn.name] = fn
                                imported_env.update({k: v for k, v in literals.items() if k.startswith("NEW_") or k == "EXTRA_OLD_CELLS"})
                            if isinstance(fn, ast.FunctionDef) and fn.name == "safe":
                                normalized = ast.unparse(fn)
                                require(normalized in {
                                    "def safe(value):\n    return re.sub('[^a-z0-9]+', '-', value.lower()).strip('-')",
                                    "def safe(value):\n    return re.sub('[^a-z0-9]+', '-', str(value).lower()).strip('-')"},
                                    "unreviewed source slug helper")
                                imported_env["__safe_pattern__"] = ("[^a-z0-9]+", "-", "-")
                self.declaration_env_cache[path] = (imported_env, helper_sources)
            imported_env, helper_sources = self.declaration_env_cache[path]
            env = {**imported_env, **self.middle_catalogs.get(theory, {}), **literal_environment(tree)}
            campaign_path = f"apoly/theory{theory}_campaign.py"
            if campaign_path in self.extension_trees:
                env = {**literal_environment(self.extension_trees[campaign_path]), **env}
            helpers = {**env.get("__imported_helpers__", {}), **{fn.name: fn for fn in tree.body if isinstance(fn, ast.FunctionDef)
                       and fn.name in {"F", "fibre", "node", "phase_fibre", "schema_specs", "phase_bounds",
                                       "reflection", "feedback", "search", "assurance", "fine_specs", "spec", "ev", "evidence_path", "client_node",
                                       "open_rows", "jsonl_rows", "interaction_name", "_edge", "_role_sort",
                                       "result_id", "open_id", "rule_status", "promoted_rows", "all_coordinates", "semantic_graph"}}}
            env["__declarative_helpers__"] = helpers
            def source_receipt(w):
                require(type(w) is int, "noninteger receipt address")
                links = re.findall(r"\((evidence/[^)]+\.json)\)", self.sources.text(f"work-{w}.md"))
                if links:
                    return links[-1]
                candidates = self.selected_receipt_candidates.get((theory, w), set())
                valid = []
                for candidate in candidates:
                    data = self.sources.data(candidate)
                    if data.get("work") == w and data.get("failures") == 0:
                        valid.append(candidate)
                require(theory <= 138 and len(valid) == 1, "native scanner receipt has no unique addressed Work identity")
                return valid[0]
            env["__receipt_resolver__"] = source_receipt
            env["__title_resolver__"] = lambda w: re.sub(r"^# Work \d+ -- ", "", self.sources.text(f"work-{w}.md").splitlines()[0])
            declaration_inputs = set()
            def read_json(relative):
                if theory == 227 and relative == "benchmark-clients/manifest.json":
                    # First publication commit fixes the historical registry;
                    # current manifest.json now intentionally names newer specs.
                    relative = "git:229fde0cd4aeed442d1b7efb0b28f9a1fdd438d6:benchmark-clients/manifest.json"
                declaration_inputs.add(relative)
                return self.sources.data(relative)
            def read_text(relative):
                declaration_inputs.add(relative)
                return self.sources.text(relative)
            def source_digest(relative):
                declaration_inputs.add(relative)
                self.sources.raw(relative)
                return self.sources.pins[relative]
            env["__json_source__"] = read_json
            env["__text_source__"] = read_text
            env["__source_digest__"] = source_digest
            env["__source_exists__"] = lambda relative: self.sources.path(relative).is_file()
            env["__declaration_paths__"] = True
            if theory in (163, 164, 165, 166) and isinstance(env.get("LEDGER"), str):
                env["ledger"] = read_json(env["LEDGER"])
            if theory == 166:
                env["ledger"] = read_json("theory166-proof-ledger.json")
            if theory in (169, 170):
                env["comparison"] = read_json(env["PANELS"]["comparison"])["object"]
            if theory == 250:
                env["library"] = read_json("theory250-techniques.json")
            if theory == 247:
                parent_nodes = []
                for identifier in ("t246-client-hodge", "t230-theory", "t243-theory"):
                    current = env["PARENT_ATLAS"]; found = None
                    for _ in range(32):
                        manifest = read_json(current)
                        segment = manifest["deltas"]["nodes"]
                        self.sources.raw(segment["path"], segment["file_sha256"])
                        entries = self.sources.by_id(segment["path"], "nodes")
                        if identifier in entries:
                            found, node_ref = entries[identifier]
                            helper_sources.append(node_ref)
                            break
                        next_manifest = manifest["parent_manifest"]
                        self.sources.raw(next_manifest, manifest["parent_manifest_sha256"])
                        current = next_manifest
                    require(found is not None, "reviewed inherited node absent from pinned parent chain")
                    parent_nodes.append(found)
                env["parent"] = {"nodes": parent_nodes}
            if 196 <= theory <= 253:
                coordinate_path = f"theory{theory}-coordinate-delta.jsonl"
                if self.sources.path(coordinate_path).is_file():
                    coordinates = read_json(coordinate_path)
                    require(all(isinstance(r, dict) and "id" in r for r in coordinates), "coordinate declaration table malformed")
                    env.update({"coordinates": coordinates, "coords": coordinates})
            if theory in (203, 204, 205):
                formal_path = f"theory{theory}-formal-kernel-manifest.json"
                formal = read_json(formal_path)
                require(formal.get("modules"), "formal manifest has no source modules")
                for module in formal["modules"]:
                    require(isinstance(module.get("declarations"), list), "formal declarations absent")
                    self.sources.raw(module["path"], module["sha256"])
                env.update({"formal": formal, "manifest": formal})
            if 206 <= theory <= 253:
                formal_path = f"theory{theory}-lean-build-receipt.json"
                if self.sources.path(formal_path).is_file():
                    formal = read_json(formal_path)
                    env["lean"] = formal
            lookup = SourceAddressLookup(source_receipt)
            env.update({"evidence": lookup, "ev": lookup, "receipts": lookup})
            env["__address_table__"] = lookup
            phases = env.get("PHASES", [])
            phase_lookup = {}
            for phase in phases if isinstance(phases, (list, tuple)) else []:
                if isinstance(phase, (list, tuple)) and len(phase) >= 3:
                    if type(phase[0]) is int and type(phase[1]) is int:
                        first, last, name = phase[:3]
                    elif type(phase[1]) is int and type(phase[2]) is int:
                        name, first, last = phase[:3]
                    else:
                        continue
                    if 0 <= last - first <= 2000:
                        phase_lookup.update({w: name for w in range(first, last + 1)})
            if phase_lookup:
                env["__phase_lookup__"] = phase_lookup
            for fn in tree.body:
                if isinstance(fn, ast.FunctionDef) and fn.name in {"safe", "_slug"}:
                    source = ast.unparse(fn)
                    if "re.sub('[^a-z0-9]+', '-'," in source and ".lower()).strip('-')" in source:
                        env["__safe_pattern__"] = ("[^a-z0-9]+", "-", "-")
                    if source == "def safe(value):\n    return re.sub('[^A-Za-z0-9]+', '-', value).strip('-')":
                        env["__safe_pattern__"] = ("[^A-Za-z0-9]+", "-", "-")
                        env["__safe_lower__"] = False
                if isinstance(fn, ast.FunctionDef) and fn.name in {"cap", "phase_name"}:
                    source = ast.unparse(fn)
                    if 're.split' in source and '.title()' in source and '.join(' in source:
                        env["__native_cap__"] = True
            self.declaration_cache[key] = declaration_projections(tree, env)
            self.declaration_env_cache[path][1].extend(self.sources.ref(p) for p in sorted(declaration_inputs)
                                                      if not p.startswith("work-"))
        actual = {k: v for k, v in payload.items() if k != "id"} if collection == "grammar" else payload
        matches = [(expected, line, function) for c, expected, line, function in self.declaration_cache[key]
                   if c == collection and digest(expected) == digest(actual)]
        require(bool(matches), "no exact native literal declaration projection")
        expected, line, function = matches[0]
        refs[0] = self.sources.ref(path, line=line)
        refs.extend(self.declaration_env_cache.get(path, ({}, []))[1])
        if isinstance(payload.get("evidence"), str) and payload["evidence"].endswith(".json"):
            self.sources.data(payload["evidence"])
            refs.append(self.sources.ref(payload["evidence"]))
        if str(payload.get("carrier", "")).endswith(".lean"):
            refs.append(self.sources.ref(payload["carrier"]))
        if collection == "grammar":
            input_count = len(payload["input_sorts"])
            route_display = (theory in (150, 151) and payload.get("rank_effect") == "route retained"
                             and payload.get("semantic_executable") is False
                             and payload["arity"] == input_count + 1)
            require(type(payload["arity"]) is int and (payload["arity"] == input_count or route_display),
                    "declared grammar arity does not count named input holes")
            require(isinstance(payload["output_sort"], str) and payload["output_sort"],
                    "declared grammar output hole absent")
            kind = ("route-history display with rejected executable grammar arity" if route_display else
                    "open research request" if payload.get("semantic_executable") is False and payload.get("status") in
                    {"open", "open-candidate-no-filler", "open-frontier", "missing-input", "guarded-open"}
                    else "named grammar declaration")
        elif collection == "edges":
            # Local endpoints must resolve, while historical parent endpoints
            # remain explicitly external addresses rather than invented maps.
            nodes = self._nodes(theory, address)
            for endpoint in (payload["source"], payload["target"]):
                require(isinstance(endpoint, str) and endpoint, "edge endpoint address absent")
                if endpoint in nodes:
                    refs.append(nodes[endpoint][1])
                else:
                    prefix = f"t{theory}s-" if "-supplement/" in address["path"] else f"t{theory}-"
                    require(not endpoint.startswith(prefix), "native local endpoint absent")
            kind = "declared atlas incidence"
        elif collection == "proof_routes":
            require(isinstance(payload.get("role"), str), "native route role absent")
            require(any(key in payload for key in ("route", "works", "evidence", "payload")), "native route content absent")
            kind = "archival source-publication route declaration, not a composed mathematical proof"
        else:
            carrier = payload.get("carrier", payload.get("fiber", {}).get("carrier"))
            require(isinstance(carrier, (str, list, dict)) and carrier, "declared carrier absent")
            kind = "named carrier declaration" if "carrier" in payload else "native search seed with carrier in its explicitly retained fiber"
        claim = {"native_declaration": deepcopy(payload), "native_function": function,
                 "declaration_kind": kind, "source_claim": receipt.get("claim") if receipt else None,
                 "source_document": receipt.get("document") if receipt else None,
                 "publication_work_declared": work,
                 "referenced_evidence_work": receipt.get("work") if receipt else None,
                 "actual_work_document_links": receipt.get("actual_work_document_links") if receipt else None,
                 "actual_work_evidence_links": receipt.get("actual_work_evidence_links") if receipt else None,
                 "scope": "exact native source declaration with named carrier/holes and retained guards; not a supplied runtime datum, map, witness, or newly verified mathematical claim"}
        if collection == "grammar":
            claim["typed_grammar_shape"] = {"declared_arity": payload["arity"], "named_input_count": input_count,
                                             "well_formed_input_arity": payload["arity"] == input_count,
                                             "executable_binding_admissible": False}
        debt = [{"native_guard": deepcopy(payload.get("guard")), "native_guards": deepcopy(payload.get("guards")),
                 "native_residual": deepcopy(payload.get("residual")), "native_fiber": deepcopy(payload.get("fiber")),
                 "authority_declared": deepcopy(payload.get("authority")), "status_declared": payload.get("status"),
                 "semantic_executable_declared": payload.get("semantic_executable"), "reflects_declared": payload.get("reflects")},
                "source declaration membership does not discharge guards or certify the cited mathematical result",
                "named input/output sorts are holes, not inhabited refined ports; exact runtime datum binding and receiver-local proof are still required",
                "absent axes and witness fields remain absent; a native rank, strength or formal/native label is not a map or proof"]
        return claim, refs, debt

    def _rrsj_declaration(self, payload, collection, address):
        path = "apoly/residual_relift_atlas.py"
        tree = ast.parse(self.sources.text(path, "4e91b69147a9e672cc3f352efe39ce72c2c6d6d0e40f79a8fb12a0ff96b8d41e"))
        env = literal_environment(tree)
        refs = [self.sources.ref(path)]
        name = payload["id"].removeprefix("rrsj-").removeprefix("e-")
        if collection == "proof_routes":
            work_match = re.fullmatch(r"RRSJ-W(\d+)", payload["id"])
            if work_match:
                name = "work-" + work_match[1]
            elif payload["id"].startswith("RRSJ-OP-"):
                name = "op-" + payload["id"].removeprefix("RRSJ-OP-")
            elif payload["id"].startswith("RRSJ-THEOREM-"):
                name = "theorem-" + payload["id"].split("-")[-1]
            elif payload["id"].startswith("RRSJ-Q-"):
                name = "outcome-" + payload["id"].split("-")[-1]
            elif payload["id"].startswith("RRSJ-DISPOSITION-"):
                name = "disposition-" + payload["id"].split("-")[-1]
            elif payload["id"] in {"RRSJ-INDEPENDENT", "RRSJ-FORMAL"}:
                name = "closure"
        if name.startswith("work-"):
            work = int(name[5:]); require(work in range(2535, 2597), "outside native Work import")
            lanes = [lane for first, last, lane in env["LANES"] if first <= work <= last]
            require(len(lanes) == 1, "native Work lane ambiguous")
            text = self.sources.text(f"work-{work}.md")
            links = re.findall(r"\((evidence/[^)]+\.json)\)", text)
            require(bool(links), "native primary evidence missing")
            self.sources.data(links[-1]); refs.extend([self.sources.ref(f"work-{work}.md"), self.sources.ref(links[-1])])
            env.update({"work": work, "__rrsj_lane__": lanes[0], "__rrsj_evidence__": links[-1]})
        elif name.startswith("op-"):
            grammar = self.sources.data(env["GRAMMAR"], env["GRAMMAR_SHA256"])
            rows = [r for r in grammar["new_productions"] if r["name"] == name[3:] and r["lane"] == "reusable-residual-relift-operation"]
            require(len(rows) == 1, "native reusable operation declaration absent")
            env["row"] = rows[0]; refs.append(self.sources.ref(env["GRAMMAR"]))
        elif name.startswith("frontier-"):
            relative = "evidence/Residual-relift-second-jet-synthesis-v1.json"
            data = self.sources.data(relative); i = int(name[9:])
            require(1 <= i <= len(data["open_frontiers"]), "native frontier index absent")
            env.update({"i": i, "frontier": data["open_frontiers"][i-1]}); refs.append(self.sources.ref(relative, json_pointer=f"/open_frontiers/{i-1}"))
        elif name.startswith("heldout-"):
            freeze_path = "evidence/Residual-relift-reflection-prospective-freeze-v1.json"
            search_path = "evidence/Residual-relift-heldout-higher-search-v1.json"
            rows = [r for r in self.sources.data(freeze_path)["heldouts"] if r["id"] == name[8:]]
            require(len(rows) == 1, "native heldout target absent")
            env.update({"row": rows[0], "search": self.sources.data(search_path)})
            refs.extend([self.sources.ref(freeze_path), self.sources.ref(search_path)])
        elif name.startswith(("theorem-", "outcome-", "disposition-")):
            i = int(name.split("-")[-1]); env["i"] = i
            source_path = ("evidence/Residual-relift-reflection-theorem-v1.json" if name.startswith("disposition-")
                           else "evidence/Residual-relift-second-jet-synthesis-v1.json")
            source = self.sources.data(source_path)
            field = "lane_theorems" if name.startswith("theorem-") else "prospective_outcomes" if name.startswith("outcome-") else "dispositions"
            require(1 <= i <= len(source[field]), "RRSJ source history index outside table")
            env["evidence" if name.startswith("theorem-") else "row"] = source[field][i-1]
            refs.append(self.sources.ref(source_path, json_pointer=f"/{field}/{i-1}"))
        elif name == "closure":
            self.sources.data(payload["evidence"]); refs.append(self.sources.ref(payload["evidence"]))
        else:
            raise ValueError("unreviewed RRSJ declaration family")
        matches = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields and "id" in fields and ((collection == "nodes" and "carrier" in fields and "rank" in fields)
                                               or (collection == "edges" and "kind" in fields)
                                               or (collection == "proof_routes" and "role" in fields)):
                try:
                    expected = projection_value(node, env)
                    if digest(expected) == digest(payload):
                        matches.append(node)
                except (ValueError, KeyError, TypeError, IndexError):
                    pass
        require(matches, "RRSJ declaration differs from full native constructor")
        refs[0] = self.sources.ref(path, line=matches[0].lineno)
        return ({"native_declaration": deepcopy(payload), "family": name.split("-", 1)[0],
                 "scope": "native scoped Work/operation/frontier/heldout address declaration, not theorem transport"}, refs,
                ["ingestion is lossy and nonreflecting as declared; operation names and search statuses do not supply compatible runtime arguments",
                 {"guards": payload.get("guards"), "status_declared": payload.get("status"), "strength_declared": payload.get("strength")},
                 "retained evidence and receiver-local mathematics must be inspected before any mathematical admission"])

    def adjudicate_history(self, row):
        """Opt-in source-history role review, separate from mathematical lanes.

        Campaign integration explicitly supplies the disjoint route allocation.
        No status value or archived evidence can make a route executable here.
        """
        result = {"record_id": row["record_id"], "collection": row["collection"],
                  "record_role_verified": False, "mathematical_claim_verified": False,
                  "automatic_promotions": 0, "disposition": "unresolved-role-schema",
                  "payload_sha256": row["payload_sha256"], "retained_claim": {},
                  "retained_debt": [], "support_sources": [],
                  "authority": "source-history role review, not mathematical proof review"}
        try:
            require(row["collection"] == "proof_routes", "history entry requires proof_routes collection")
            payload, source_ref = self.sources.selected_occurrence(row)
            result["source_ref"] = source_ref
            match = re.search(r"atlas-deltas/theory(\d+)(?:-supplement)?/", row["source_address"]["path"])
            require(match is not None, "history source is not a reviewed native era")
            theory = int(match[1])
            require(109 <= theory <= 149 or (theory == 158 and "-supplement/" in row["source_address"]["path"]),
                    "history source era outside this separately allocated review")
            if theory in (136, 137, 138) and payload["id"].startswith(f"ATLAS:T{theory}:panel:"):
                claim, refs, debt = self._panel_registration(payload, theory)
            elif theory == 149 and payload["id"].startswith(("T149-INTERACTION-", "T149-RELATION-")):
                claim, refs, debt = self._interaction_declaration(payload)
            else:
                claim, refs, debt = self._literal_declaration(payload, theory, "proof_routes", row["source_address"])
            evidence = payload.get("evidence", [])
            evidence = [evidence] if isinstance(evidence, str) else evidence
            require(isinstance(evidence, list), "native route evidence field has unsupported shape")
            for relative in evidence:
                if isinstance(relative, str) and relative.endswith((".json", ".jsonl", ".md", ".lean")):
                    refs.append(self.sources.ref(relative))
            words = (payload.get("role", "") + " " + payload.get("authority", "")).lower()
            if "receipt" in words or "campaign" in words or "evidence path" in words:
                operation = "archive and retrieve the addressed Work/claim evidence; no inference from receipt to theorem"
            elif any(word in words for word in ("skeleton", "candidate", "heuristic", "search", "reflective", "feature")):
                operation = "retrieve a named proposal or proof skeleton with its ordered labels and unresolved debts; labels are not composed native maps"
            elif any(word in words for word in ("hostile", "negative", "prospective", "independent", "formal", "lean", "warning-free")):
                operation = "retrieve the source-scoped outcome/check/export attribution; do not replay it or widen its tested mathematical scope"
            elif any(word in words for word in ("open", "frontier")):
                operation = "retrieve the named missing-construction request; no filler and no universal impossibility is supplied"
            else:
                operation = "retrieve the source-declared result, relation, or alternative route and its cited argument; no new theorem or compatible receiver binding is certified"
            claim["operative_role_interpretation"] = {
                "native_role": payload.get("role"), "permitted_operation": operation,
                "retrieval_guidance_only": True,
                "interpretation_basis": "exact pinned native constructor and its explicit operands; the lexical retrieval guidance above is not a mathematical role classifier or proof",
                "ordered_route_labels": deepcopy(payload.get("route")), "addressed_works": deepcopy(payload.get("works")),
                "native_status_declared": payload.get("status"), "native_authority_declared": payload.get("authority"),
                "executable_construction_supplied": False, "guard_discharge_supplied": False,
                "composition_witness_supplied": False,
                "evidence_vs_runtime": "cited records are source evidence, never automatically runtime data"}
            result.update({"record_role_verified": True, "disposition": "supported-role-only",
                           "kernel_id": "T257-role-native-source-history",
                           "role": "source-publication-history-not-composed-proof", "retained_claim": claim,
                           "retained_debt": debt + ["mathematical truth and input/output composability remain with the native argument and receiver-local adjudication"],
                           "support_sources": refs,
                           "reopening": "inspect the retained native argument, discharge its exact guards, and bind actual receiver data before operation admission"})
        except (ValueError, KeyError, IndexError, StopIteration, FileNotFoundError) as error:
            result.update({"reason": str(error), "retained_debt": ["native route source construction remains unreviewed"],
                           "reopening": "review the exact native route factory and retained argument"})
        return result

    def _panel_registration(self, payload, theory):
        """A native glob-addressed byte hash, not a certificate of panel claims."""
        path = f"apoly/theory{theory}_integration.py"; tree = self.extension_trees[path]
        native = payload.get("payload", {}); relative = native.get("path")
        require(isinstance(relative, str) and re.fullmatch(rf"theory{theory}-.+-panel\.json", relative),
                "panel address does not satisfy actual source glob")
        self.sources.data(relative, native.get("sha256"))
        sites = [node for node in ast.walk(tree) if dict_fields(node) and
                 ast.unparse(dict_fields(node).get("role", ast.Constant(None))) == "'native laboratory panel'"]
        require(len(sites) == 1, "native panel registration site ambiguous")
        template = deepcopy(sites[0]); fields = dict_fields(template)
        inner = fields["payload"]; field = dict_fields(inner)["sha256"]
        require(ast.unparse(field) == "hashlib.sha256(filename.read_bytes()).hexdigest()",
                "native panel registration is not the reviewed byte-hash expression")
        position = next(i for i, key in enumerate(inner.keys) if isinstance(key, ast.Constant) and key.value == "sha256")
        inner.values[position] = ast.Constant(self.sources.pins[relative])
        expected = projection_value(template, {"filename": DeclaredPath(relative)})
        require(digest(expected) == digest(payload), "native panel registration complete projection mismatch")
        return ({"native_declaration": deepcopy(payload), "native_function": "sidecars",
                 "source_panel": self.sources.ref(relative), "declaration_kind": "byte-addressed native panel registration",
                 "scope": "the native factory registers a filename and SHA256; it does not inspect or prove any panel assertion"},
                [self.sources.ref(path, line=sites[0].lineno), self.sources.ref(relative)],
                ["stored-current-state and native/source labels are archival attributions, not new mathematical authority",
                 "panel inputs, claims, guard scope, and negative bounds still require the native mathematical argument"])

    def _interaction_declaration(self, payload):
        """Exact Theory149 rule/relationship declaration, not apply() or proof."""
        source_path = "apoly/typed_interactions.py"
        tree = ast.parse(self.sources.text(source_path))
        standard = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "standard_calculus")
        rule_fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "rule")
        require(ast.unparse(rule_fn.body[0]) ==
                "return InteractionRule(name, tuple(inputs), output, tuple(preserves), tuple(guards), 'inherits witness authority', residual)",
                "native interaction declaration helper changed")
        fibre = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "FibreType")
        preserves = [n.target.id for n in fibre.body if isinstance(n, ast.AnnAssign)]
        definitions = next(n.value for n in standard.body if isinstance(n, ast.Assign) and
                           any(isinstance(t, ast.Name) and t.id == "definitions" for t in n.targets))
        rule_rows = {}
        for call in definitions.elts:
            require(isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "rule",
                    "nonliteral native interaction rule factory")
            args = [ast.literal_eval(arg) for arg in call.args]
            name, inputs, output = args[:3]
            rule_rows[name] = {"name": name, "input_sorts": list(inputs), "output_sort": output,
                               "guards": list(args[3]) if len(args) > 3 else [],
                               "residual_effect": args[4] if len(args) > 4 else "none",
                               "preserves": preserves, "authority_effect": "inherits witness authority", "arity": len(inputs)}
        panel_path = "theory149-interaction-calculus-panel.json"; panel = self.sources.data(panel_path)
        require(digest(list(rule_rows.values())) == digest(panel["rules"]), "native rule fields differ from frozen interaction panel")
        env = {}; detail = None
        if payload["id"].startswith("T149-INTERACTION-"):
            name = payload["id"].removeprefix("T149-INTERACTION-")
            require(name in rule_rows, "native interaction rule name absent")
            detail = rule_rows[name]; env["rule"] = DeclaredFields(detail)
            panel_pointer = "/rules/" + str(list(rule_rows).index(name))
        else:
            index = int(payload["id"].removeprefix("T149-RELATION-"))
            calls = [n.value.args[0] for n in standard.body if isinstance(n, ast.Expr)
                     and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute)
                     and n.value.func.attr == "relate"]
            call = calls[index]
            require(isinstance(call.func, ast.Name) and call.func.id == "RuleRelation", "native relation constructor changed")
            relation, left, right, witness = (ast.literal_eval(arg) for arg in call.args[:4])
            require(left in rule_rows and right in rule_rows, "native relation endpoint rule absent")
            residual = None
            if len(call.args) == 5:
                residual_call = call.args[4]
                require(isinstance(residual_call, ast.Call) and isinstance(residual_call.func, ast.Name)
                        and residual_call.func.id == "Residual" and len(residual_call.args) == 3,
                        "unreviewed native relation residual constructor")
                kind, carrier, residual_witness = (ast.literal_eval(a) for a in residual_call.args)
                residual = {"kind": kind, "carrier": carrier, "witness": residual_witness,
                            "obligations": [], "zero_means": "comparison is exact"}
            detail = {"relation": relation, "left": left, "right": right, "witness": witness, "residual": residual}
            require(digest(detail) == digest(panel["relations"][index]), "native relation fields differ from frozen panel")
            env.update({"number": index, "relation": DeclaredFields(detail)})
            panel_pointer = "/relations/" + str(index)
        publication = "apoly/theory149_atlas.py"; pub_tree = self.middle_trees[149]
        matched = []
        for node in ast.walk(pub_tree):
            fields = dict_fields(node)
            if fields and "id" in fields and "role" in fields:
                try:
                    if digest(projection_value(node, env)) == digest(payload):
                        matched.append(node)
                except (ValueError, KeyError, TypeError, IndexError):
                    continue
        require(len(matched) == 1, "native interaction publication projection mismatch")
        apply_fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "apply")
        return ({"native_declaration": deepcopy(payload), "native_function": "additions",
                 "declaration_kind": "typed interaction signature or named rule relationship",
                 "source_rule_or_relation": detail,
                 "native_apply_known_limits": [
                     "witness and discharged strings are accepted as supplied, not independently verified",
                     "preserved fibre axes are compared to the first input only, not every input",
                     "registered creates-residual relations do not automatically compute application residuals"],
                 "scope": "native rule registry stores exact signatures/guards; apply checks sorts and preserved fields and records witness strings plus debt, but this route is not an Application or checked mathematical witness"},
                [self.sources.ref(publication, line=matched[0].lineno), self.sources.ref(source_path, line=standard.lineno),
                 self.sources.ref(source_path, line=apply_fn.lineno), self.sources.ref(panel_path, json_pointer=panel_pointer),
                 self.sources.ref("apoly/theory149_interactions.py")],
                [{"native_rule_guards": detail.get("guards"), "native_preserved_fields": detail.get("preserves"),
                  "native_relation_witness_declared": detail.get("witness"), "native_residual": detail.get("residual")},
                 "Totalize requires an anticommuting sign; Boundary requires orientation; Descent requires pair overlaps and a triple cocycle",
                 "creates-residual names quotient distortion; its witness text alone neither computes a residual nor proves a receiver-local comparison",
                 "a second Descent input can retain incompatible carrier/coefficient data: receiver-local compatibility across ALL inputs remains a separate obligation",
                 "source fixture results remain bounded; no general descent or composability theorem is newly certified"])

    def _publication(self, theory):
        require(theory in PUBLICATION_THEORIES, "publication era/schema not reviewed")
        if theory not in self.schema_cache:
            tree = self.trees[theory]
            template = receipt_template(tree)
            guards = literal_assignment(tree, "GUARDS")
            require(isinstance(guards, (list, tuple)) and all(isinstance(x, str) for x in guards),
                    "nonliteral native guards")
            self.schema_cache[theory] = (template, list(guards))
        return self.schema_cache[theory]

    def _work_evidence(self, theory, work, evidence, require_work_link=True, allow_document_link=False):
        require(type(work) is int and isinstance(evidence, str), "missing typed work/evidence identity")
        payload = self.sources.data(evidence)
        require(isinstance(payload, dict) and payload.get("work") == work,
                "evidence work identity mismatch")
        require(payload.get("theory", theory) == theory, "evidence theory identity mismatch")
        work_path = f"work-{work}.md"
        work_text = self.sources.text(work_path)
        require(re.search(rf"^# Work {work}(?:\D|$)", work_text) is not None,
                "work header identity mismatch")
        if require_work_link:
            require(f"({evidence})" in work_text, "work does not link the claimed evidence")
        document = payload.get("document")
        if document is None and allow_document_link:
            links = re.findall(r"\]\(([^)]+\.md)\)", work_text)
            require(len(set(links)) == 1, "native Work has no unique claim-document link")
            document = links[0]
            payload = {**deepcopy(payload), "document": document,
                       "document_reference_origin": "actual Work markdown link; receipt field absent"}
            claims = re.findall(rf"\bClaim\s+({theory}\.\d+)\b", work_text)
            require(len(set(claims)) == 1, "native Work has no unique claim identity")
            payload["work_document_claim"] = claims[0]
        require(isinstance(document, str) and document.endswith(".md"),
                "claim document not explicitly addressed")
        doc_text = self.sources.text(document)
        require(doc_text.startswith("#"), "claim document has no declared heading")
        claim = payload.get("claim", payload.get("work_document_claim"))
        if claim is not None:
            claim_name = str(claim) if str(claim).startswith(f"{theory}.") else f"{theory}.{claim}"
            claim_pattern = rf"(?<![\d.]){re.escape(claim_name)}(?!\d)"
            require(re.search(claim_pattern, work_text) is not None
                    and re.search(claim_pattern, doc_text) is not None,
                    "claim identity not retained in work and native document")
        return payload, [self.sources.ref(evidence), self.sources.ref(work_path),
                         self.sources.ref(document)]

    def _nodes(self, theory, address):
        relative = str(Path(address["path"]).parent / "nodes.jsonl")
        expected = self.selected_sources.get(("nodes", relative))
        nodes = self.sources.by_id(relative, "nodes", expected)
        if "/final/" in relative:
            earlier = f"atlas-deltas/theory{theory}/atlas/nodes.jsonl"
            if self.sources.path(earlier).is_file():
                return {**self.sources.by_id(earlier, "nodes", self.selected_sources.get(("nodes", earlier))), **nodes}
        return nodes

    def _phase_for_work(self, theory, work):
        """Publication grouping, not the receipt author's finer phase label."""
        tree = self.trees[theory]
        refs = []
        if theory <= 201:
            bounds = literal_assignment(tree, "PHASES")
        elif theory == 202:
            assignment = next(n for n in tree.body if isinstance(n, ast.Assign)
                              and any(isinstance(t, ast.Name) and t.id == "PHASES" for t in n.targets))
            rows = ast.literal_eval(assignment.value.args[0].generators[0].iter)
            bounds = [(p, first, last) for p, _a, _b, first, last in rows]
        else:
            path = f"apoly/theory{theory}_campaign.py"
            campaign = ast.parse(self.sources.text(path))
            phases = literal_assignment(campaign, "PHASES")
            # Native phase_bounds() is inspected alongside the publication
            # source; block sizes are literal, not inferred from ID buckets.
            function = next(n for n in tree.body if isinstance(n, ast.FunctionDef)
                            and n.name == "phase_bounds")
            yields = [n.value for n in ast.walk(function) if isinstance(n, ast.Yield)]
            require(len(yields) == 1, "unreviewed phase generator")
            last = yields[0].elts[-1]
            expression = ast.unparse(last)
            if theory <= 210:
                require(expression in {"work_start + 4 * len(topics) - 1", "first + 4 * len(topics) - 1"},
                        "unreviewed phase-bound expression")
                bounds = [(name, row[1], row[1] + 4 * len(row[2]) - 1) for name, row in phases.items()]
            else:
                require(expression == "first + 31", "unreviewed phase-bound expression")
                bounds = [(name, row[1], row[1] + 31) for name, row in phases.items()]
            refs.append(self.sources.ref(path))
        hits = [(name, first, last) for name, first, last in bounds if first <= work <= last]
        require(len(hits) == 1, "work does not have one native publication phase")
        return hits[0], refs

    def _receipt_grammar(self, payload, theory):
        template, guards = self._publication(theory)
        work, evidence = payload.get("work"), payload.get("evidence")
        expected = expand_receipt_template(template, work, evidence, guards)
        require(digest({key: item for key, item in payload.items() if key != "id"}) == digest(expected),
                "record is not the native nonexecuting receipt declaration")
        receipt, refs = self._work_evidence(theory, work, evidence)
        return "scoped-evidence-to-claim-receipt-declaration", work, receipt, refs, [payload["residual"]]

    def _phase_grammar(self, payload, theory):
        self._publication(theory)
        require(174 <= theory <= 202, "phase declaration era not reviewed")
        work, evidence = payload.get("work"), payload.get("evidence")
        (phase, first, last), phase_refs = self._phase_for_work(theory, work)
        require(work == last, "phase declaration does not cite native terminal receipt")
        templates = []
        for node in ast.walk(self.trees[theory]):
            fields = dict_fields(node)
            if fields:
                try:
                    if ast.literal_eval(fields["input_sorts"]) == ["ClaimReceiptFamily"]:
                        templates.append(node)
                except (ValueError, KeyError):
                    pass
        require(len(templates) == 1, "native phase declaration missing or ambiguous")
        env = {"name": phase, "n": phase, "work": work, "last": work,
               "GUARDS": self._publication(theory)[1], "__work_evidence__": evidence}
        expected = projection_value(templates[0], env)
        require(digest(expected) == digest({k: v for k, v in payload.items() if k != "id"}),
                "phase summary is not its complete nonexecuting native declaration")
        require(expected["semantic_executable"] is False and expected["output_sort"] == "ScopedPhasePacket",
                "phase declaration unexpectedly executable")
        receipt, refs = self._work_evidence(theory, work, evidence)
        refs.extend(phase_refs)
        refs.append(self.sources.ref(f"apoly/theory{theory}_publication.py", line=templates[0].lineno))
        claim = {"publication_phase": phase, "work_interval": [first, last],
                 "terminal_receipt": self.sources.ref(evidence), "document": receipt["document"],
                 "scope": "nonexecuting publication phase-family declaration; no mathematical totalization inferred"}
        return claim, refs, [payload["residual"], "membership in a receipt family supplies no coherence, chain map or theorem"]

    def _work_role(self, payload, theory, collection, address):
        self._publication(theory)
        match = re.fullmatch(rf"t{theory}-(?:e-)?work-(\d+)", payload["id"])
        route_match = re.fullmatch(rf"T{theory}-ROUTE-WORK-(\d+)", payload["id"])
        require(match or (collection == "proof_routes" and route_match), "not an addressed work instance")
        work = int((match or route_match)[1])
        nodes = self._nodes(theory, address)
        require(f"t{theory}-work-{work}" in nodes, "native work endpoint absent")
        node, node_ref = nodes[f"t{theory}-work-{work}"]
        require(node.get("lineage") == f"theory{theory}-work"
                and node.get("status") == "receipt-address"
                and node.get("fiber", {}).get("receiver") in {"receipt", "claim-receipt"},
                "work node is not a native receipt address")
        evidence = payload.get("evidence")
        if collection == "nodes":
            if isinstance(node.get("carrier"), str) and node["carrier"].endswith(".json"):
                evidence = node["carrier"]
            else:
                work_text = self.sources.text(f"work-{work}.md")
                matches = re.findall(r"\((evidence/[^)]+\.json)\)", work_text)
                require(len(set(matches)) == 1, "work receipt evidence is ambiguous")
                evidence = matches[0]
        receipt, refs = self._work_evidence(theory, work, evidence)
        refs.append(node_ref)
        debt = ["underlying claim and any native realization are not certified by work-address membership"]
        if collection == "nodes":
            require(digest(payload) == digest(node), "work node source mismatch")
            require((node.get("rank") == 0 and node.get("name") == f"Work {work}"
                     and node.get("carrier") == evidence)
                    or (174 <= theory <= 179 and node.get("rank") == 1
                        and node.get("carrier") == "campaign receipt"),
                    "unsupported work-address representation")
            return "work-receipt-address", work, receipt, refs, debt
        if collection == "edges":
            kind = payload.get("kind")
            require(payload.get("lossy") is False and payload.get("open_frontier") is False,
                    "unsupported lossy/open work-registration edge")
            if 174 <= theory <= 179:
                require(kind == "evidence-ingestion" and payload.get("source") == f"t{theory}-theory"
                        and payload.get("target") == node["id"] and payload.get("reflects") is False
                        and payload.get("strength") == "scoped receipt"
                        and payload.get("guards") == ["receipt is not theorem"],
                        "not the reviewed nonreflecting evidence-ingestion arrow")
                other = payload["source"]
                role = "nonreflecting-evidence-ingestion"
            else:
                require(kind in {"belongs-to-phase", "claim-in-phase"}
                        and payload.get("source") == node["id"], "not a work-to-phase registration")
                require(payload.get("guards") == self._publication(theory)[1], "native work-edge guards differ")
                require((kind == "belongs-to-phase" and 180 <= theory <= 183
                         and payload.get("strength") == "address" and payload.get("reflects") is False)
                        or (kind == "claim-in-phase" and 184 <= theory <= 216
                            and payload.get("strength") == "receipt-backed" and payload.get("reflects") is True),
                        "unsupported phase edge authority flags")
                other = payload.get("target")
                require(isinstance(other, str) and other.startswith(f"t{theory}-phase-"),
                        "phase endpoint belongs to a different campaign")
                role = "work-in-phase-registration-not-mathematical-map"
            require(other in nodes, "native campaign/phase endpoint absent")
            endpoint, ref = nodes[other]
            if kind != "evidence-ingestion":
                require(endpoint.get("lineage") == f"theory{theory}-phase", "phase endpoint type mismatch")
                (phase, first, last), phase_refs = self._phase_for_work(theory, work)
                # Check the endpoint declared by the actual phase-loop input.
                # Its display name may include the campaign prefix.
                require(endpoint.get("name") in {phase, f"Theory{theory} {phase}"},
                        "endpoint is not the work's native publication phase")
                refs.extend(phase_refs)
                debt.append({"publication_group": phase, "work_interval": [first, last],
                             "receipt_phase": receipt.get("phase"),
                             "scope": "native publication grouping; neither phase equality nor a chain map asserted"})
            refs.append(ref)
            debt.extend(payload.get("guards", []))
            return role, work, receipt, refs, debt
        require(collection == "proof_routes", "unsupported work record collection")
        variants = {
            "receipt": ("receipt-address", [f"Work{work}", evidence], "machine receipt", "receipt is not theorem"),
            "claim-receipt-route": ("retained", [f"work-{work}.md", evidence], "phase-panel scoped", "receipt does not broaden scope"),
            "claim-receipt": ("addressed", [f"Work {work}"], "phase-panel", None),
        }
        role = payload.get("role")
        require(role in variants, "unsupported receipt-route role")
        status, route, authority, residual = variants[role]
        require(payload.get("status") == status and payload.get("route") == route
                and payload.get("authority") == authority, "receipt route is not its source projection")
        require(payload.get("residual") == residual if residual is not None else
                payload.get("residual") in {"receipt is not unscoped theorem", "receipt is not an unscoped theorem"},
                "receipt route lost its authority residual")
        debt.append(payload["residual"])
        return "addressed-claim-receipt-route", work, receipt, refs, debt

    def _parent_routes(self):
        if self.route_index is None:
            self.route_index = {}
            for (collection, path), expected in self.selected_sources.items():
                match = re.search(r"theory(\d+)", path)
                if collection == "proof_routes" and (match is None or int(match[1]) <= 112):
                    for identifier, value in self.sources.by_id(path, collection, expected).items():
                        require(identifier not in self.route_index, "duplicate parent route source")
                        self.route_index[identifier] = value
        return self.route_index

    def _search_history(self, payload, theory):
        require(theory in (110, 111, 112, 113), "candidate-history schema not reviewed")
        native_path = f"theory{theory}-search-routes.jsonl"
        native_rows = self.sources.by_id(native_path, expected=SEARCH_SOURCE_PINS[native_path])
        require(payload["id"] in native_rows, "candidate missing from exact saved search source")
        native, native_ref = native_rows[payload["id"]]
        require(native.get("authority") == "heuristic-only" and "base_route" in native,
                "special/no-base candidate needs separate role review")
        query, base_id = native["query"], native["base_route"]
        require(native["id"] == f"T{theory}:{query}:{base_id}", "candidate ancestry ID mismatch")
        if theory == 110:
            projected = {"id": native["id"], "role": f"Theory110 reflective {query}",
                         "status": "candidate-retained", "route": native["route"],
                         "guards": ["heuristic-only", "native receiver required"]}
        elif theory == 111:
            projected = {"id": native["id"], "role": f"Theory111 reflective {query}",
                         "status": "candidate-retained", "route": native["route"],
                         "guards": native["guards"] + ["heuristic-only", "native receiver required"],
                         "base_route": base_id}
        elif theory == 112:
            projected = {"id": native["id"], "role": f"Theory112 reflective {query}",
                         "status": "candidate-retained", "route": native["route"],
                         "guards": native["guards"] + ["search metadata non-proof"],
                         "target_sort": native["target_sort"], "base_route": base_id}
        else:
            projected = {**native, "role": f"Theory113 reflective {query}",
                         "guards": native["guards"] + ["search metadata non-proof"]}
        require(digest(projected) == digest(payload), "candidate atlas projection differs from native generator")
        parents = self._parent_routes()
        require(base_id in parents, "candidate parent occurrence not available in frozen source slice")
        base, base_ref = parents[base_id]
        search_code = f"apoly/theory{theory}_{'unification_search' if theory == 113 else 'search'}.py"
        if theory == 110:
            specs = self.search_specs[110]
            required, suffix = next((need, list(tail)) for name, need, tail in specs if name == query)
            require(set(required) <= set(base.get("route", [])), "candidate base lacks native query ingredients")
        elif theory == 111:
            required, suffix, guards = self.search_specs[111][query]
            suffix = list(suffix)
            require(set(required) <= set(base.get("route", [])) and native["guards"] == list(guards),
                    "candidate query ingredients/guards differ")
        elif theory == 112:
            required, start, suffix = self.search_specs[112][query]
            suffix = list(suffix)
            require(set(required) <= set(base.get("route", [])), "candidate base lacks native query ingredients")
            require(native["new_derivation"] == suffix, "candidate suffix metadata differs")
        else:
            specs = self.search_specs[113]
            prefix, start, suffix = specs[query]
            suffix = list(suffix)
            require(base_id.startswith(prefix) and native["new_derivation"] == suffix,
                    "candidate prefix/suffix differs from frozen query")
        require(native["route"] == list(base.get("route", [])) + suffix,
                "candidate is not parent route followed by declared suffix")
        closure = f"apoly/theory{theory}_closure.py"
        refs = [native_ref, base_ref, self.sources.ref(search_code), self.sources.ref(closure)]
        retained = {"query": query, "base_route": base_id, "source_route": native_ref,
                    "suffix": suffix, "target_sort": native.get("target_sort"),
                    "parent_source": base_ref}
        debt = list(payload.get("guards", [])) + [
            "template membership and suffix concatenation do not supply a native receiver map",
            "the suffix start sort is a query assumption, not a proved binding of the inherited producer",
            "independent mathematical review of each actual application remains necessary",
        ]
        return retained, refs, debt

    def _sidecar_history(self, payload, theory):
        """Exact native wrapper of a saved role-labelled JSONL occurrence."""
        require(theory in SIDECAR_THEORIES, "sidecar era not reviewed")
        path = f"apoly/theory{theory}_integration.py"
        tree = self.extension_trees[path]
        special = re.fullmatch(rf"ATLAS:T{theory}:(hostile|lean|independent):(\d{{3}})", payload["id"])
        if special:
            return self._sidecar_outcome(payload, theory, path, tree, special[1], int(special[2]))
        match = re.fullmatch(rf"ATLAS:T{theory}:([^:]+):(\d{{4}})", payload["id"])
        require(match is not None, "not a native JSONL sidecar address")
        role, index = match[1], int(match[2])
        pairs = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.Tuple, ast.List)):
                try:
                    value = ast.literal_eval(node)
                except (ValueError, TypeError):
                    continue
                if (len(value) == 2 and all(isinstance(x, str) for x in value)
                        and value[0].endswith(".jsonl") and value[1] == role):
                    pairs.append(value)
        require(len(set(tuple(pair) for pair in pairs)) == 1, "native sidecar role/source pairing absent or ambiguous")
        native_path = pairs[0][0]
        native_rows = self.sources.data(native_path)
        native = native_rows[index]
        templates = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields and set(fields) == {"id", "role", "status", "authority", "payload"}:
                if isinstance(fields["payload"], ast.Name) and fields["payload"].id == "row":
                    templates.append(node)
        require(len(templates) == 1, "native sidecar projection ambiguous")
        expected = projection_value(templates[0], {"row": native, "role": role, "i": index, "index": index})
        require(digest(expected) == digest(payload), "native sidecar full projection mismatch")
        # The wrapper is archival even when the saved row declares native or
        # formal authority. Such authority is retained as declared, not earned
        # by this archival predicate.
        native_ref = self.sources.ref(native_path, line=index + 1, json_pointer="")
        retained = {"native_record": native_ref, "native_role": role,
                    "native_authority_declared": native.get("authority"),
                    "native_payload": deepcopy(native), "projection_source_line": templates[0].lineno,
                    "scope": "exact archival projection of a saved role-labelled source occurrence"}
        debt = ["native status and authority strings are declarations, not certifications by this kernel",
                "ranking, candidate membership, heldout outcomes and historical adjudication rows cannot construct a receiver map",
                {"native_debt_pointers": [key for key in native if any(term in key.lower()
                                         for term in ("guard", "missing", "residual", "debt", "authority", "proof"))],
                 "source": native_ref}]
        return retained, [native_ref, self.sources.ref(path, line=templates[0].lineno)], debt

    def _sidecar_outcome(self, payload, theory, path, tree, role, index):
        require(theory != 124, "Theory124 outcome projection needs separate review")
        function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "sidecars")
        literals = {node.value for node in ast.walk(function) if isinstance(node, ast.Constant) and isinstance(node.value, str)}
        if role == "hostile":
            candidates = [value for value in literals if value.startswith(f"theory{theory}-hostile") and value.endswith(".json")]
        elif role == "independent":
            candidates = [value for value in literals if value == f"theory{theory}-independent-reconstruction.json"]
        else:
            candidates = [value for value in literals if value.startswith(f"evidence/Theory{theory}-formal") and value.endswith(".json")]
        require(len(candidates) == 1, "historical outcome source is not uniquely declared by its generator")
        native_path = candidates[0]; data = self.sources.data(native_path)
        env = {"i": index, "index": index}
        if role == "hostile":
            name, native = sorted(data.items())[index]
            env.update(name=name, row=native)
            pointer = "/" + name.replace("~", "~0").replace("/", "~1")
        elif role == "independent":
            name, passed = sorted(data["checks"].items())[index]
            require(type(passed) is bool, "historical independent check is not Boolean")
            env.update(name=name, passed=passed)
            native = {"name": name, "passed": passed}
            pointer = "/checks/" + name.replace("~", "~0").replace("/", "~1")
        else:
            name = data["formal_statements"][index]
            env.update(name=name)
            native = {"name": name}
            pointer = f"/formal_statements/{index}"
        templates = []
        for node in ast.walk(function):
            fields = dict_fields(node)
            if fields and "id" in fields and f":{role}:" in ast.unparse(fields["id"]):
                templates.append(node)
        require(len(templates) == 1, "historical outcome projection ambiguous")
        expected = projection_value(templates[0], env)
        require(digest(expected) == digest(payload), "historical outcome native projection mismatch")
        native_ref = self.sources.ref(native_path, json_pointer=pointer)
        retained = {"native_record": native_ref, "native_role": payload["role"],
                    "native_authority_declared": payload["authority"], "native_payload": native,
                    "scope": "historical outcome/declaration receipt, not rerun or new proof verification"}
        debt = ["the exact saved outcome and its native source occurrence are retained, but this kernel does not rerun its checks",
                "formal statement names are not a fresh Lean build receipt or proof of deeper applications",
                "negative controls retain original tested scope, not a universal impossibility theorem"]
        return retained, [native_ref, self.sources.ref(path, line=templates[0].lineno)], debt

    def _feature_candidate(self, payload, theory):
        require(theory in (146, 147), "feature-cover era not reviewed")
        atlas_path = f"apoly/theory{theory}_atlas.py"
        search_path = f"apoly/theory{theory}_reflection.py"
        tree = self.extension_trees[atlas_path]
        search = self.extension_trees[search_path]
        objects = literal_assignment(search, "OBJECTS")
        schemas = literal_assignment(search, "SCHEMAS")
        if theory == 146:
            match = re.fullmatch(r"T146-CANDIDATE-(\d{4})", payload["id"])
            require(match is not None, "not a native feature-cover candidate")
            index = int(match[1]); lane = None
            native_path = "theory146-reflective-candidates.jsonl"
            native = self.sources.data(native_path)[index]
            native_ref = self.sources.ref(native_path, line=index + 1, json_pointer="")
        else:
            match = re.fullmatch(r"T147-SEARCH-(EXACT|NEAR)-(\d{2})", payload["id"])
            require(match is not None, "not a native minimal feature-cover candidate")
            lane, index = match[1].lower(), int(match[2])
            native_path = "theory147-reflection-panel.json"
            native = self.sources.data(native_path)["search"][lane][index]
            native_ref = self.sources.ref(native_path, json_pointer=f"/search/{lane}/{index}")
        inputs = native["inputs"]
        rule = schemas[native["schema"]]
        require(isinstance(inputs, list) and len(inputs) == len(set(inputs))
                and inputs == sorted(inputs), "feature-cover inputs not a native ordered distinct combination")
        cover = set().union(*(objects[name]["features"] if theory == 146 else objects[name] for name in inputs))
        missing = sorted(rule["need"] - cover)
        require(missing == native["missing"] and native["output"] == rule["output"],
                "feature-cover hole/output does not match literal schema")
        if theory == 146:
            require(2 <= len(inputs) <= 4 and len(missing) <= 1, "feature-cover outside native arity/hole budget")
            lineages = sorted({objects[name]["lineage"] for name in inputs})
            score = 10 * (len(rule["need"]) - len(missing)) + 3 * len(lineages) - 2 * len(inputs) - 5 * len(missing)
            require(native["lineages"] == lineages and native["score"] == score
                    and native["lane"] == ("near" if missing else "strict"), "native feature score/lane mismatch")
        else:
            require(1 <= len(inputs) <= 3 and native["arity"] == len(inputs)
                    and ((lane == "exact" and not missing) or
                         (lane == "near" and len(missing) == 1 and bool(rule["need"] & cover))),
                    "native minimal feature-cover lane/arity mismatch")
            # Inclusion minimality can be checked locally by deleting each
            # input because coverage is monotone; this does not prove a map.
            for removed in inputs:
                smaller = set().union(*(objects[name] for name in inputs if name != removed))
                require(sorted(rule["need"] - smaller) != missing,
                        "saved feature witness is not inclusion-minimal")
        templates = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields and "schema" in fields and "authority" in fields:
                try:
                    if ast.literal_eval(fields["authority"]) == "heuristic-nonproof":
                        templates.append(node)
                except ValueError:
                    pass
        require(len(templates) == 1, "feature-candidate projection ambiguous")
        expected = projection_value(templates[0], {"row": native, "index": index, "lane": lane})
        require(digest(expected) == digest(payload), "native feature-candidate projection mismatch")
        retained = {"source_candidate": native_ref, "schema": native["schema"], "inputs": inputs,
                    "required_feature_tokens": sorted(rule["need"]), "output": native["output"],
                    "missing_feature_tokens": missing,
                    "scope": "finite feature-cover history, not semantic entailment or constructed output"}
        debt = ["feature-token cover does not supply a native input binding or receiver map",
                "strict/exact describe feature coverage, not mathematical authority",
                "mathematical hypotheses, composition and interpretation require separate receiver-local review"]
        return retained, [native_ref, self.sources.ref(search_path), self.sources.ref(atlas_path)], debt

    def _grouping(self, payload, theory, address):
        if theory in PUBLICATION_THEORIES:
            path, tree = f"apoly/theory{theory}_publication.py", self.trees[theory]
        elif theory in SIDECAR_THEORIES:
            path = f"apoly/theory{theory}_integration.py"
            tree = self.extension_trees[path]
        elif theory in (146, 147):
            path = f"apoly/theory{theory}_atlas.py"
            tree = self.extension_trees[path]
        else:
            raise ValueError("grouping source era not reviewed")
        if path not in self.grouping_cache:
            self.grouping_cache[path] = literal_groupings(tree)
        require(payload["id"] in self.grouping_cache[path], "no exact literal native grouping construction")
        expected, line = self.grouping_cache[path][payload["id"]]
        require(digest(expected) == digest(payload), "literal native grouping full payload mismatch")
        require(set(payload) <= {"id", "name", "rank", "status", "incidence", "fiber", "description"},
                "native grouping contains fields needing a separate mathematical review")
        require(isinstance(payload["incidence"], list), "grouping incidence is not a native list")
        refs = [self.sources.ref(path, line=line)]
        incidence = []
        for name in payload["incidence"]:
            require(isinstance(name, str), "unsupported non-string native incidence descriptor")
            matches = []
            # Literal descriptors (e.g generators/ideal/kernel) are not
            # fictional endpoint IDs; only existing native records get refs.
            for collection in ("nodes", "edges", "higher_cells"):
                relative = str(Path(address["path"]).parent / f"{collection}.jsonl")
                if self.sources.path(relative).exists():
                    index = self.sources.by_id(relative, collection,
                                               self.selected_sources.get((collection, relative)))
                    if name in index:
                        matches.append(index[name][1])
            incidence.append({"descriptor": name, "local_source_occurrences": matches,
                              "meaning": "resolved local address" if matches else "literal descriptor or nonlocal address; not a supplied mathematical datum"})
            refs.extend(matches)
        claim = {"declared_name": payload["name"], "declared_rank": payload["rank"],
                 "declared_status": payload["status"], "incidence": incidence,
                 "native_constructor_line": line,
                 "scope": "exact publication incidence grouping; not chain-map, commutativity or higher-coherence verification"}
        debt = ["the native constructor assembles labelled incidence records; it supplies no chain-map witness in this record",
                "rank/status/coherence labels retain declared authority only",
                "all mathematical maps, differentials, coefficient/orientation choices and coherence equations require separate source-mechanism review"]
        return claim, refs, debt

    def _early_work(self, payload, theory, collection, address):
        require(theory in SIDECAR_THEORIES or theory in (146, 147), "early work source era not reviewed")
        path = f"apoly/theory{theory}_{'atlas' if theory in (146, 147) else 'integration'}.py"
        tree = self.extension_trees[path]
        match = re.fullmatch(rf"(?:t{theory}-(?:e-)?work-|T{theory}-WORK-)(\d+)", payload["id"])
        require(match is not None, "not a native early work address")
        work = int(match[1])
        text = self.sources.text(f"work-{work}.md")
        links = re.findall(r"\((evidence/[^)]+\.json)\)", text)
        scanner = theory in SIDECAR_THEORIES
        if scanner:
            evidence = payload.get("evidence")
            if collection == "nodes":
                edge_path = str(Path(address["path"]).parent / "edges.jsonl")
                edge_index = self.sources.by_id(edge_path, "edges", self.selected_sources.get(("edges", edge_path)))
                edge, _edge_ref = edge_index[f"t{theory}-e-work-{work}"]
                require(edge["target"] == payload["id"] and edge["kind"] == "evidence-ingestion",
                        "early work node lacks its native evidence-ingestion reference")
                evidence = edge["evidence"]
        else:
            require(len(set(links)) == 1, "early work has no unique linked receipt")
            evidence = links[0]
        receipt, refs = self._work_evidence(theory, work, evidence, require_work_link=not scanner)
        if scanner and collection == "nodes":
            refs.append(_edge_ref)
        require(receipt.get("failures") == 0, "native early work importer required a zero-failure receipt declaration")
        # This is the receipt's declared counter, not a rerun of its checks.
        try:
            phases = literal_assignment(tree, "PHASES")
        except ValueError:
            assignment = next(node for node in tree.body if isinstance(node, ast.Assign)
                              and any(isinstance(t, ast.Name) and t.id == "PHASES" for t in node.targets))
            phases = projection_value(assignment.value, literal_environment(tree))
        phases = [(name, first, last) if isinstance(name, str) else (last, name, first)
                  for name, first, last in phases]
        hits = [name for name, first, last in phases if first <= work <= last]
        require(len(hits) == 1, "early work lacks a unique literal phase assignment")
        env = {"work": work, "receipt": evidence, "evidence": evidence,
               "lane": {work: hits[0]}, "__work_evidence__": evidence,
               "__phase__": hits[0], "GUARDS": literal_assignment(tree, "GUARDS"),
               "__work_title__": re.sub(r"^# Work \d+ -- ", "", text.splitlines()[0])}
        candidates = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields is None or "id" not in fields:
                continue
            shape = ((collection == "nodes" and {"lineage", "rank", "carrier"} <= fields.keys())
                     or (collection == "edges" and "kind" in fields)
                     or (collection == "proof_routes" and "role" in fields))
            if not shape:
                continue
            try:
                if projection_value(fields["id"], env) == payload["id"]:
                    candidates.append((projection_value(node, env), node.lineno))
            except (ValueError, KeyError, TypeError):
                continue
        require(len(candidates) == 1 and digest(candidates[0][0]) == digest(payload),
                "early work record is not its exact native declaration")
        refs.append(self.sources.ref(path, line=candidates[0][1]))
        if collection == "edges":
            require(payload["kind"] == "evidence-ingestion" and payload["reflects"] is False,
                    "early work edge is not a nonreflecting evidence ingestion")
            nodes = self._nodes(theory, address)
            for endpoint in (payload["source"], payload["target"]):
                require(endpoint in nodes, "early work ingestion endpoint missing")
                refs.append(nodes[endpoint][1])
        claim = {"work": work, "claim": receipt.get("claim"), "document": receipt["document"],
                 "receipt": self.sources.ref(evidence), "publication_phase": hits[0],
                 "declared_receipt_failures": receipt["failures"],
                 "scope": "work/evidence source address, not underlying theorem verification"}
        return claim, refs, ["passing receipt counters and native authority labels are not mathematical proofs",
                             "work ingestion and phase membership do not construct maps or runtime datums"]

    def _middle_work(self, payload, theory, collection, address):
        """Reviewed sequential-work declaration/ingestion schemas, not maps."""
        require(theory in MIDDLE_WORK_PATHS, "middle-era work schema not reviewed")
        tree, path = self.middle_trees[theory], MIDDLE_WORK_PATHS[theory]
        if collection == "grammar":
            work = payload.get("work")
            require(type(work) is int and payload.get("name") == f"T{theory}RecordWork{work}",
                    "not a native sequential-work grammar declaration")
        else:
            match = re.fullmatch(rf"t{theory}-(?:e-)?work-(\d+)", payload["id"])
            require(match is not None, "not a native middle-era work address")
            work = int(match[1])
        evidence = payload.get("evidence")
        endpoint_refs = []
        if collection == "nodes":
            edge_path = str(Path(address["path"]).parent / "edges.jsonl")
            index = self.sources.by_id(edge_path, "edges", self.selected_sources.get(("edges", edge_path)))
            edge, edge_ref = index[f"t{theory}-e-work-{work}"]
            require(edge.get("kind") == "evidence-ingestion" and edge.get("target") == payload["id"],
                    "middle-era work node has no native evidence-ingestion address")
            evidence = edge["evidence"]; endpoint_refs.append(edge_ref)
        receipt, refs = self._work_evidence(theory, work, evidence, allow_document_link=True)
        env = {**self.middle_catalogs.get(theory, {}), **literal_environment(tree), "work": work, "w": work,
               "evidence": {work: evidence}, "ev": {work: evidence},
               "__work_evidence__": evidence, "__work_title__": re.sub(r"^# Work \d+ -- ", "", self.sources.text(f"work-{work}.md").splitlines()[0])}
        for name in ("rid", "identifier", "node", "nid"):
            env[name] = f"t{theory}-work-{work}"
        phase = None
        phases = env.get("PHASES")
        if isinstance(phases, (list, tuple)) and phases and isinstance(phases[0], (list, tuple)):
            hits = [row[0] for row in phases if len(row) >= 3 and type(row[1]) is int and type(row[2]) is int and row[1] <= work <= row[2]]
            if len(hits) == 1:
                phase = hits[0]
        env["__phase__"] = phase
        if phase is not None:
            env["phase"] = phase
        # Only the native grammar's declarative local phase/guard expressions
        # may supplement the context. No receiver/theorem call is evaluated.
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "grammar_rows")
        receipt_line = min(node.lineno for node in ast.walk(function) if isinstance(node, ast.Dict)
                           and "RecordWork" in ast.unparse(node))
        for statement in ast.walk(function):
            if isinstance(statement, ast.Assign) and statement.lineno < receipt_line and any(isinstance(t, ast.Name) and t.id in ("phase", "guards") for t in statement.targets):
                try:
                    value = projection_value(statement.value, env)
                    for target in statement.targets:
                        bind_projection(target, value, env)
                except (ValueError, KeyError, TypeError):
                    pass
        if env.get("phase") is not None:
            env["__phase__"] = env["phase"]
        fibres = {}
        for fn in tree.body:
            if isinstance(fn, ast.FunctionDef) and fn.name in ("F", "fibre"):
                local = {"updates": {}, "u": {}, "kw": {}, "kwargs": {}}
                for statement in fn.body:
                    if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Dict):
                        try:
                            value = projection_value(statement.value, local)
                            for target in statement.targets:
                                bind_projection(target, value, local)
                            fibres[fn.name] = value
                        except (ValueError, KeyError):
                            pass
                    if isinstance(statement, ast.Return):
                        try:
                            fibres[fn.name] = projection_value(statement.value, local)
                        except (ValueError, KeyError):
                            pass
        env["__fibres__"] = fibres
        parents = {id(child): node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
        templates = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if not fields:
                continue
            if collection == "grammar":
                eligible = "name" in fields and f"T{theory}RecordWork" in ast.unparse(fields["name"])
            elif collection == "nodes":
                eligible = "lineage" in fields and any(isinstance(fields.get(k), ast.Call)
                    and isinstance(fields[k].func, ast.Name) and fields[k].func.id in ("work_title", "title") for k in ("name", "carrier"))
            else:
                eligible = isinstance(fields.get("kind"), ast.Constant) and fields["kind"].value == "evidence-ingestion"
            if not eligible:
                continue
            # Native work loop membership is checked, not inferred from name.
            parent = parents.get(id(node)); native_range = None
            while parent is not None:
                if isinstance(parent, ast.For) and isinstance(parent.target, ast.Name) and parent.target.id in ("work", "w"):
                    native_range = projection_value(parent.iter, env); break
                parent = parents.get(id(parent))
            if native_range is None or work not in native_range:
                continue
            try:
                expected = projection_value(node, env)
            except (ValueError, KeyError, TypeError):
                continue
            if collection == "grammar" or expected.get("id") == payload["id"]:
                templates.append((expected, node.lineno))
        require(len(templates) == 1, "middle-era native work template could not be instantiated exactly")
        expected, line = templates[0]
        actual = {k: v for k, v in payload.items() if k != "id"} if collection == "grammar" else payload
        require(digest(expected) == digest(actual), "middle-era work declaration differs from native full projection")
        if collection == "grammar":
            require(expected["semantic_executable"] is False and expected["arity"] == 1
                    and expected["output_sort"] == f"Theory{theory}Work{work}",
                    "work-state record is not a nonexecuting unary receipt declaration")
        if collection == "edges":
            require(expected["reflects"] is False, "receipt ingestion unexpectedly declares reflection")
            nodes = self._nodes(theory, address)
            for identifier in (expected["source"], expected["target"]):
                require(identifier in nodes, "native ingestion endpoint missing")
                endpoint_refs.append(nodes[identifier][1])
        refs.extend(endpoint_refs); refs.append(self.sources.ref(path, line=line))
        if theory in self.middle_catalogs:
            refs.append(self.sources.ref(f"apoly/theory{theory}_catalog.py"))
        claim = {"work": work, "claim": receipt.get("claim"), "document": receipt["document"],
                 "receipt": self.sources.ref(evidence), "native_phase": env.get("__phase__"),
                 "declared_input_sorts": deepcopy(payload.get("input_sorts")),
                 "declared_output_sort": payload.get("output_sort"),
                 "scope": "source-anchored work history declaration; sequential work-state sorts are publication addresses, not a proved mathematical transition"}
        debt = ["the native record operation records a scoped Work; receipt order does not prove dependence or construct the next mathematical object",
                "input/output state names and ingestion incidence cannot replace receiver-local maps or proofs",
                {"native_guards": deepcopy(payload.get("guards")), "native_residual": payload.get("residual")}]
        return claim, refs, debt

    def _ledger_grammar(self, payload, theory):
        """Native ledger-to-grammar projection, with declared flags separated."""
        require(159 <= theory <= 162, "ledger grammar era not reviewed")
        tree, path = self.middle_trees[theory], MIDDLE_WORK_PATHS[theory]
        match = re.match(rf"T{theory}Route(\d{{3}})", str(payload.get("name", "")))
        require(match is not None, "not a native ledger-derived grammar declaration")
        index = int(match[1]) - 1
        assignment = next(node for node in tree.body if isinstance(node, ast.Assign)
                          and any(isinstance(target, ast.Name) and target.id == "LEDGER" for target in node.targets))
        require(isinstance(assignment.value, ast.BinOp) and isinstance(assignment.value.right, ast.Constant),
                "native ledger path expression unreviewed")
        ledger_path = assignment.value.right.value
        data = self.sources.data(ledger_path)
        require(index >= 0 and isinstance(data.get("routes"), list), "native ledger route occurrence absent")
        route = data["routes"][index]
        require(isinstance(route.get("route"), list) and route["route"]
                and all(isinstance(x, str) for x in route["route"]), "native ledger route lacks named ports")
        env = {"route": route, "i": index + 1, "status": route["status"],
               "executable": route["status"] in ("finite-exact", "evidence-backed"),
               "GUARDS": literal_assignment(tree, "GUARDS"), "__native_cap__": True}
        templates = []
        for node in ast.walk(tree):
            fields = dict_fields(node)
            if fields and "name" in fields and f"T{theory}Route" in ast.unparse(fields["name"]):
                templates.append(node)
        require(len(templates) == 1, "native ledger grammar template ambiguous")
        expected = projection_value(templates[0], env)
        require(digest(expected) == digest({k: v for k, v in payload.items() if k != "id"}),
                "ledger grammar declaration differs from full native projection")
        ledger_ref = self.sources.ref(ledger_path, json_pointer=f"/routes/{index}")
        refs = [ledger_ref, self.sources.ref(path, line=templates[0].lineno)]
        evidence = route.get("evidence")
        require(isinstance(evidence, str) and evidence.endswith(".json"), "native ledger evidence pointer absent")
        receipt = self.sources.data(evidence)
        require(type(receipt.get("work")) is int, "native ledger evidence has no work identity")
        receipt, receipt_refs = self._work_evidence(theory, receipt["work"], evidence, allow_document_link=True)
        refs.extend(receipt_refs)
        claim = {"native_ledger_route": ledger_ref, "native_route_id": route["id"],
                 "native_route_kind": route["kind"], "native_authority_declared": route.get("authority"),
                 "native_status_declared": route["status"], "native_route": deepcopy(route["route"]),
                 "declared_input_sorts": deepcopy(expected["input_sorts"]), "declared_output_sort": expected["output_sort"],
                 "semantic_executable_declared": expected["semantic_executable"],
                 "flag_rule": "native status membership in {finite-exact,evidence-backed}; not an interpreter binding",
                 "publication_work": expected["work"], "referenced_claim_work": receipt["work"],
                 "document": receipt["document"],
                 "scope": "historical route declaration projected into grammar; no mathematical implication or runtime binding certified"}
        debt = [{"native_residual": route.get("residual"), "native_guards": expected["guards"]},
                "one-entry receipt routes become self-address arrows by the source projection, not mathematical endomorphisms",
                "the semantic_executable flag is derived from a declared status; it supplies neither executor code nor checked input/output bindings",
                "publication_work may differ intentionally from the referenced claim work; they are retained as separate roles",
                "negative routes and open horns retain native scope, never universal nonexistence authority"]
        return claim, refs, debt

    def _client_declaration(self, payload, theory, collection, address):
        """Literal native client table -> source-artifact address membership."""
        require(203 <= theory <= 241, "client table source era not reviewed")
        path, tree = f"apoly/theory{theory}_publication.py", self.trees[theory]
        if theory not in self.client_cache:
            env = literal_environment(tree)
            fibres = {}
            for function in tree.body:
                if not isinstance(function, ast.FunctionDef):
                    continue
                if function.name == "node":
                    env["__native_node__"] = function
                if function.name in ("F", "fibre"):
                    local = {"updates": {}, "u": {}, "kw": {}, "kwargs": {}}
                    for statement in function.body:
                        try:
                            if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Dict):
                                value = projection_value(statement.value, local)
                                for target in statement.targets:
                                    bind_projection(target, value, local)
                                fibres[function.name] = value
                            elif isinstance(statement, ast.Return):
                                fibres[function.name] = projection_value(statement.value, local)
                        except (ValueError, KeyError, TypeError):
                            continue
            env["__fibres__"] = fibres
            result = {}
            for function in tree.body:
                if not isinstance(function, ast.FunctionDef) or function.name not in ("additions", "atlas_additions"):
                    continue
                for statement in function.body:
                    if isinstance(statement, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "clients" for t in statement.targets):
                        env["clients"] = ast.literal_eval(statement.value)
                    if isinstance(statement, ast.For) and isinstance(statement.iter, ast.Name) and statement.iter.id == "clients":
                        for item in env.get("clients", []):
                            local = dict(env); bind_projection(statement.target, item, local)
                            for entry in statement.body:
                                try:
                                    if isinstance(entry, ast.Assign):
                                        value = projection_value(entry.value, local)
                                        for target in entry.targets:
                                            bind_projection(target, value, local)
                                    elif isinstance(entry, ast.Expr) and isinstance(entry.value, ast.Call):
                                        call = entry.value
                                        if isinstance(call.func, ast.Attribute) and call.func.attr == "append" and isinstance(call.func.value, ast.Name) and call.func.value.id in ("nodes", "edges"):
                                            row = projection_value(call.args[0], local)
                                            result[row["id"]] = (row, entry.lineno, call.func.value.id)
                                except (ValueError, KeyError, TypeError):
                                    continue
            self.client_cache[theory] = result
        require(payload["id"] in self.client_cache[theory], "client declaration has no exact literal-table projection")
        expected, line, expected_collection = self.client_cache[theory][payload["id"]]
        require(expected_collection == collection and digest(expected) == digest(payload),
                "client declaration differs from native full projection")
        carrier = payload.get("carrier") if collection == "nodes" else payload.get("evidence")
        require(isinstance(carrier, str) and carrier.endswith(".json"), "client address has no explicit JSON artifact carrier")
        artifact = self.sources.data(carrier)
        require(isinstance(artifact, dict), "client artifact is not a structured source record")
        refs = [self.sources.ref(path, line=line), self.sources.ref(carrier)]
        if collection == "edges":
            require("client" in payload["kind"], "native edge is not client publication membership")
            nodes = self._nodes(theory, address)
            for endpoint in (payload["source"], payload["target"]):
                require(endpoint in nodes, "client publication endpoint absent")
                refs.append(nodes[endpoint][1])
        claim = {"artifact": self.sources.ref(carrier), "artifact_schema": artifact.get("schema"),
                 "artifact_authority_declared": deepcopy(artifact.get("authority")),
                 "native_name": payload.get("name"), "native_kind": payload.get("kind"),
                 "native_status": payload.get("status", payload.get("strength")),
                 "native_reflects_declared": payload.get("reflects"),
                 "scope": "source-artifact client registration and campaign membership, not an inhabited mathematical port or proved map"}
        debt = [{"native_guards": deepcopy(payload.get("guards")),
                 "artifact_debt_pointers": [key for key in artifact if any(term in key.lower()
                                           for term in ("residual", "missing", "open", "guard", "scope", "authority"))]},
                "artifact existence and membership do not certify its checks, mathematical conclusions, or claimed formal authority",
                "native reflects/validated labels are retained declarations, not supplied reflection maps",
                "a checked source-record-to-runtime-datum binding is required before any operation can consume this address"]
        return claim, refs, debt

    def adjudicate(self, row):
        """Return a bounded role disposition; never a mathematical promotion."""
        result = {"record_id": row["record_id"], "collection": row["collection"],
                  "source_ref": {**row["source_address"], **row["source_locator"]},
                  "payload_sha256": row["payload_sha256"], "record_role_verified": False,
                  "mathematical_claim_verified": False, "automatic_promotions": 0,
                  "authority": "source-schema role review; not theorem verification",
                  "retained_claim": {}, "retained_debt": [], "support_sources": []}
        try:
            payload, ref = self.sources.selected_occurrence(row)
            result["source_ref"] = ref
            match = re.search(r"atlas-deltas/theory(\d+)(?:-supplement)?/", row["source_address"]["path"])
            require(match is not None, "canonical-base or nonpublication role requires separate kernel")
            theory = int(match[1])
            if 203 <= theory <= 241 and row["collection"] in {"nodes", "edges"} and re.fullmatch(rf"t{theory}-(?:e-)?client-.+", payload["id"]):
                claim, refs, debt = self._client_declaration(payload, theory, row["collection"], row["source_address"])
                role = "source-artifact-client-registration-not-mathematical-map"
                kernel = "T257-role-native-client-registration"
            elif row["collection"] == "grammar" and 159 <= theory <= 162 and str(payload.get("name", "")).startswith(f"T{theory}Route"):
                claim, refs, debt = self._ledger_grammar(payload, theory)
                role = "native-ledger-grammar-projection-not-bound-operation"
                kernel = "T257-role-ledger-grammar-declaration"
            elif theory in MIDDLE_WORK_PATHS and row["collection"] in {"nodes", "edges", "grammar"} and (
                    re.fullmatch(rf"t{theory}-(?:e-)?work-\d+", payload["id"])
                    or str(payload.get("name", "")).startswith(f"T{theory}RecordWork")):
                claim, refs, debt = self._middle_work(payload, theory, row["collection"], row["source_address"])
                role = "source-anchored-sequential-work-declaration-not-construction"
                kernel = "T257-role-middle-work-state"
            elif row["collection"] == "higher_cells":
                claim, refs, debt = self._grouping(payload, theory, row["source_address"])
                role = "native-publication-incidence-grouping-not-coherence-proof"
                kernel = "T257-role-publication-grouping"
            elif row["collection"] == "grammar" and payload.get("input_sorts") == ["ClaimReceiptFamily"]:
                claim, refs, debt = self._phase_grammar(payload, theory)
                role = "nonexecuting-phase-receipt-family-declaration"
                kernel = "T257-role-phase-summary-declaration"
            elif row["collection"] == "proof_routes" and theory in (110, 111, 112, 113):
                claim, refs, debt = self._search_history(payload, theory)
                role = "native-frozen-candidate-history-not-construction"
                kernel = f"T257-role-candidate-history-T{theory}"
            elif row["collection"] == "proof_routes" and theory in SIDECAR_THEORIES and payload["id"].startswith("ATLAS:"):
                claim, refs, debt = self._sidecar_history(payload, theory)
                role = "native-saved-role-history-not-recertification"
                kernel = "T257-role-native-sidecar-history"
            elif row["collection"] == "proof_routes" and theory in (146, 147) and ("CANDIDATE" in payload["id"] or "SEARCH" in payload["id"]):
                claim, refs, debt = self._feature_candidate(payload, theory)
                role = "native-feature-cover-history-not-construction"
                kernel = "T257-role-feature-cover-history"
            elif theory in (*SIDECAR_THEORIES, 146, 147) and row["collection"] in {"nodes", "edges", "proof_routes"}:
                claim, refs, debt = self._early_work(payload, theory, row["collection"], row["source_address"])
                role = "early-work-receipt-registration-not-construction"
                kernel = "T257-role-early-work-registration"
            else:
                if row["collection"] == "grammar":
                    role, work, receipt, refs, debt = self._receipt_grammar(payload, theory)
                    kernel = "T257-role-scoped-claim-receipt"
                else:
                    require(row["collection"] in {"nodes", "edges", "proof_routes"},
                            "collection has no reviewed role kernel")
                    role, work, receipt, refs, debt = self._work_role(payload, theory, row["collection"],
                                                                    row["source_address"])
                    kernel = "T257-role-work-registration"
                generator = f"apoly/theory{theory}_publication.py"
                refs.append(self.sources.ref(generator))
                claim = {"work": work, "claim": receipt.get("claim"), "theory": theory,
                         "document": receipt["document"], "phase": receipt.get("phase"),
                         "native_authority_field": deepcopy(receipt.get("authority")),
                         "scope": "identity/address of the underlying claim, not its truth"}
            result.update({"record_role_verified": True, "disposition": "supported-role-only",
                           "role": role, "kernel_id": kernel, "retained_claim": claim,
                           "retained_debt": debt, "support_sources": refs,
                           "reopening": "inspect the retained native argument and receiver before any mechanism/map admission"})
        except (ValueError, KeyError, IndexError, StopIteration, FileNotFoundError) as error:
            address_conflict = False
            if str(error) == "evidence work identity mismatch":
                addressed = re.search(r"work-(\d+)$", row["record_id"])
                evidence = row["payload"].get("evidence", row["payload"].get("carrier"))
                if addressed and isinstance(evidence, str) and evidence.endswith(".json"):
                    referenced = self.sources.data(evidence).get("work")
                    address_conflict = type(referenced) is int and referenced != int(addressed[1])
            if (row["collection"] in {"nodes", "edges", "grammar"}
                    and not address_conflict
                    and "payload" in locals() and "theory" in locals()):
                try:
                    claim, refs, debt = self._literal_declaration(payload, theory, row["collection"], row["source_address"])
                    result.update({"record_role_verified": True, "disposition": "supported-role-only",
                                   "role": "source-declared-carrier-or-named-hole-not-bound-operation",
                                   "kernel_id": "T257-role-literal-native-declaration", "retained_claim": claim,
                                   "retained_debt": debt, "support_sources": refs,
                                   "reopening": "supply the actual receiver-local witness and refined datum binding before operation admission"})
                    return result
                except (ValueError, KeyError, IndexError, StopIteration, FileNotFoundError):
                    pass
            result.update({"disposition": "unresolved-role-schema", "reason": str(error),
                           "retained_debt": ["source/role applicability or a separate native schema remains unreviewed"],
                           "reopening": "supply a source-supported schema/argument and independently check this occurrence"})
            if str(error) == "evidence work identity mismatch":
                evidence = row["payload"].get("evidence", row["payload"].get("carrier"))
                if isinstance(evidence, str) and evidence.endswith(".json"):
                    receipt = self.sources.data(evidence)
                    if type(receipt.get("work")) is not int:
                        result["reason"] = "referenced artifact has no individual work identity; shared phase-packet schema requires separate review"
                        return result
                    addressed = re.search(r"work-(\d+)$", row["record_id"])
                    work_path = f"work-{addressed[1]}.md" if addressed else None
                    work_links = (re.findall(r"\((evidence/[^)]+\.json)\)", self.sources.text(work_path))
                                  if work_path else [])
                    result.update({"disposition": "reviewed-role-rejection",
                                   "reason": "native address and referenced receipt identify different work records",
                                   "retained_claim": {"addressed_record": row["record_id"],
                                                      "referenced_work": receipt.get("work"),
                                                      "referenced_claim": receipt.get("claim"),
                                                      "referenced_document": receipt.get("document"),
                                                      "addressed_work": int(addressed[1]) if addressed else None,
                                                      "actual_work_receipt_links": work_links},
                                   "support_sources": [self.sources.ref(evidence)] +
                                                      ([self.sources.ref(work_path)] if work_path else []),
                                   "retained_debt": ["repair the exact source address before admitting this receipt binding"],
                                   "reopening": "append a corrected source address and independently verify its work/evidence/document links"})
        return result

    def coverage(self, rows):
        verdicts = [self.adjudicate(row) for row in rows]
        supported = [row for row in verdicts if row["record_role_verified"]]
        return {"selected_records": len(verdicts), "role_only_supported": len(supported),
                "mathematical_claims_verified": 0,
                "by_kernel": dict(Counter(row["kernel_id"] for row in supported)),
                "by_collection": dict(Counter(row["collection"] for row in supported)),
                "unresolved": len(verdicts) - len(supported),
                "unresolved_reasons": dict(Counter(row.get("reason") for row in verdicts
                                                    if not row["record_role_verified"])),
                "authority": "per-instance applicability computation following shared source-schema review; not manual mathematical adjudication count",
                "automatic_promotions": 0}
