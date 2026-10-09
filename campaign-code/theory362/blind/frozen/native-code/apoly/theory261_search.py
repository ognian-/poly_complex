"""Bounded, object-addressed construction interfaces over Theory260 receivers.

The search space is a reviewed set of exact expression alternatives, not all
same-sort expressions. Raw objects are supplied, never invented from prose.
Extension callbacks are trusted receiver code, not uploaded executable data.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
import hashlib
import inspect
import json
import math
from pathlib import Path
import re

from theory258_constructors import GuardError, require
from theory260_equipment import GuardError as CategoryGuard
from theory260_planner import RULES as PARENT_RULES


BASELINE = "0892c7c5d55f4c2e04677e3a7822fe7ebecee14d"
ROOT = Path(__file__).resolve().parents[1]
RAW_TYPES = frozenset({"FilteredMap", "GradedRHS", "LinearEquation", "PolynomialRootInput",
                       "MultiplicativeGraph", "PosetPartition", "FiniteAction", "FiniteCategory",
                       "FiniteFunctor", "FiniteProfunctor", "RationalChain", "CochainArrow",
                       "ModularGraph"})
STATUSES = frozenset({"constructed", "obstructed", "rejected", "budget-stop"})
SOURCE_FILES = ("theory261_search.py", "theory260_planner.py", "theory260_equipment.py",
                "theory260_receivers.py", "theory260_reflection.py", "theory259_receivers.py",
                "theory259_incidence.py", "theory258_constructors.py")


def digest(value):
    """Canonical finite JSON digest; NaN and unserializable payloads are rejected."""
    try:
        encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    except (ValueError, TypeError, RecursionError) as exc:
        raise GuardError("finite JSON data required") from exc
    return hashlib.sha256(encoded.encode()).hexdigest()


def ref(object_id):
    return {"object": object_id}


def step(rule, *arguments):
    return {"rule": rule, "inputs": deepcopy(list(arguments))}


def slot(index):
    return {"slot": index}


def _text(value, what):
    require(type(value) is str and bool(value.strip()), what + " must be nonempty text")
    return value


def _raw_json(value, depth=0):
    """Exclude Python-only encodings whose JSON hash would alias another input."""
    require(depth <= 64, "raw JSON nesting budget")
    if type(value) is dict:
        require(all(type(k) is str for k in value), "raw JSON object keys must be strings")
        for child in value.values():
            _raw_json(child, depth + 1)
    elif type(value) is list:
        for child in value:
            _raw_json(child, depth + 1)
    else:
        require(value is None or type(value) in (str, int, bool)
                or (type(value) is float and math.isfinite(value)), "raw payload must be finite JSON data")


def _callable_id(fn):
    require(hasattr(fn, "__code__") and hasattr(fn, "__qualname__"), "receiver must be a Python function")
    def code_data(code):
        def constant(value):
            if inspect.iscode(value):
                return code_data(value)
            if type(value) in (tuple, frozenset):
                items = [constant(v) for v in value]
                return {type(value).__name__: sorted(items, key=lambda v: json.dumps(v, sort_keys=True))
                        if type(value) is frozenset else items}
            return {"type": type(value).__name__, "repr": repr(value)}
        return {"bytecode": code.co_code.hex(), "constants": [constant(c) for c in code.co_consts],
                "names": list(code.co_names), "vars": list(code.co_varnames),
                "freevars": list(code.co_freevars), "cellvars": list(code.co_cellvars),
                "args": [code.co_argcount, code.co_posonlyargcount, code.co_kwonlyargcount]}
    return {"name": fn.__module__ + ":" + fn.__qualname__,
            "bytecode": digest(code_data(fn.__code__))}


class ResolutionError(GuardError):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


class ObjectRegistry:
    """Detached raw occurrences; sorts remain claims until the receiver checks."""

    def __init__(self, given, *, extra_raw_types=()):
        require(type(given) is list and len(given) <= 64, "at most 64 explicit raw objects required")
        self.raw_types = RAW_TYPES | frozenset(_text(t, "raw sort") for t in extra_raw_types)
        records = {}
        names = {}
        for supplied in given:
            require(type(supplied) is dict and {"id", "type", "value"} <= supplied.keys()
                    and supplied.keys() <= {"id", "type", "value", "names", "digest"},
                    "objects need id/type/value and optional names/digest")
            oid, sort_name = _text(supplied["id"], "object ID"), _text(supplied["type"], "object sort")
            require(oid not in records and not oid.startswith("step-"), "duplicate or reserved object ID")
            require(sort_name in self.raw_types, "raw input sort not registered; no unverified intermediate certificate")
            aliases = supplied.get("names", [])
            require(type(aliases) is list and len(aliases) <= 32, "bounded object name list required")
            aliases = [_text(a, "object name") for a in aliases]
            _raw_json(supplied["value"])
            value = deepcopy(supplied["value"])
            value_digest = digest(value)
            require(supplied.get("digest", value_digest) == value_digest, "stale supplied payload digest")
            require(len(json.dumps(value)) <= 1_000_000, "raw object serialization budget")
            records[oid] = {"id": oid, "type": sort_name, "value": value,
                            "names": list(aliases), "digest": value_digest}
            for name in [oid, *aliases]:
                names.setdefault(name.strip().casefold(), set()).add(oid)
        require(len(json.dumps(records)) <= 4_000_000, "registry serialization budget")
        self._records, self._names = records, names
        self._digest = digest(self.snapshot())

    @property
    def digest(self):
        require(digest(self.snapshot()) == self._digest, "registry state changed")
        return self._digest

    def snapshot(self):
        return deepcopy({"raw_types": sorted(self.raw_types), "objects": self._records})

    def get(self, object_id):
        require(object_id in self._records, "unregistered occurrence: " + str(object_id))
        return deepcopy(self._records[object_id])

    def resolve(self, name):
        _text(name, "input name")
        normalized = name.strip()
        if len(normalized) >= 2 and normalized[0] == normalized[-1] and normalized[0] in "'\"`":
            normalized = normalized[1:-1].strip()
        matches = self._names.get(normalized.casefold(), set())
        if not matches:
            raise ResolutionError("unresolved-input", "no registered object named " + normalized)
        if len(matches) != 1:
            raise ResolutionError("ambiguous-input", "name has multiple registered occurrences: " + normalized)
        return next(iter(matches))


@dataclass(frozen=True)
class GoalBinding:
    output_type: str
    alternatives: tuple
    accepted_statuses: tuple = ("constructed", "obstructed")
    label: str = ""

    def to_dict(self):
        return {"output_type": self.output_type, "alternatives": deepcopy(list(self.alternatives)),
                "accepted_statuses": list(self.accepted_statuses), "label": self.label}


@dataclass(frozen=True)
class Rule:
    name: str
    inputs: tuple
    output: str
    fn: object
    contract_id: str


@dataclass(frozen=True)
class InterfaceSpec:
    name: str
    input_types: tuple
    output_type: str
    templates: tuple
    question_patterns: tuple = ()


def _interfaces():
    one = slot(0)
    specs = [
        InterfaceSpec("representability", ("FiniteProfunctor",), "Representability",
                      (step("representability", one),), (r"Is (.+?) representable\??",)),
        InterfaceSpec("composite-representability", ("FiniteProfunctor", "FiniteProfunctor"),
                      "Representability", (step("representability", step("coend-composition", one, slot(1))),),
                      (r"Is the composite of (.+?) and (.+?) representable\??",)),
        InterfaceSpec("functor-companion-representability", ("FiniteFunctor",), "Representability",
                      (step("representability", step("companion", one)),)),
        InterfaceSpec("formal-derivative", ("PolynomialRootInput",), "FormalDerivative",
                      (step("formal-derivative", step("implicit-polynomial-jet", one)),),
                      (r"Differentiate (.+?)\.?",)),
        InterfaceSpec("rational-homology", ("RationalChain",), "RationalHomology",
                      (step("rational-chain-contraction", one),),
                      (r"Compute rational homology of (.+?)\.?",)),
        InterfaceSpec("action-low-homology", ("FiniteAction",), "NerveLowHomology",
                      (step("nerve-low-homology", step("nerve-two-skeleton", step("action-category", one))),),
                      (r"Compute low rational homology of (.+?)\.?",)),
        InterfaceSpec("category-low-homology", ("FiniteCategory",), "NerveLowHomology",
                      (step("nerve-low-homology", step("nerve-two-skeleton", one)),)),
        InterfaceSpec("reflected-cohomology", ("CochainArrow",), "RationalHomology",
                      (step("reindexed-homology", step("reflected-target-chain", step("arrow-reflection", one))),)),
        InterfaceSpec("filtered-fibre", ("FilteredMap", "GradedRHS"), "AffineFibre",
                      (step("rational-affine-fibre", step("graded-equation", step("filtered-associated-graded", one), slot(1))),)),
        InterfaceSpec("preservation-profile", ("PosetPartition",), "PreservationProfile",
                      (step("preservation-profile", step("incidence-restriction", one),
                            step("finality", step("poset-quotient-functor", one))),)),
    ]
    # Every parent primitive has a structured, exact interface, but no invented
    # natural-language synonym. Registry admission still excludes raw certificates.
    existing = {spec.name for spec in specs}
    for rule in PARENT_RULES:
        name = "primitive:" + rule.name
        if name not in existing:
            specs.append(InterfaceSpec(name, rule.inputs, rule.output,
                                      (step(rule.name, *(slot(i) for i in range(len(rule.inputs)))),)))
    return tuple(specs)


def _goal(value):
    if isinstance(value, GoalBinding):
        value = value.to_dict()
    require(type(value) is dict and set(value) == {"output_type", "alternatives", "accepted_statuses", "label"},
            "explicit object-bound goal required")
    _text(value["output_type"], "goal output sort")
    require(type(value["label"]) is str, "goal label must be text")
    require(type(value["alternatives"]) is list and 1 <= len(value["alternatives"]) <= 32,
            "goal needs 1..32 exact target expressions, not an output sort alone")
    require(type(value["accepted_statuses"]) is list and value["accepted_statuses"]
            and all(type(s) is str for s in value["accepted_statuses"])
            and set(value["accepted_statuses"]) <= {"constructed", "obstructed"},
            "only target-local constructions/obstructions can be adequate")
    digest(value)
    require(len(json.dumps(value)) <= 1_000_000, "goal serialization budget")
    return deepcopy(value)


class SearchEngine:
    """Reviewed template alternatives plus exact, prefix-sharing execution."""

    def __init__(self, registry, *, extra_rules=(), extra_interfaces=(), pins=None):
        require(isinstance(registry, ObjectRegistry), "explicit object registry required")
        self.registry = registry
        rules = [Rule(r.name, r.inputs, r.output, r.fn, "Theory260:" + r.name) for r in PARENT_RULES]
        rules.extend(extra_rules)
        require(len(rules) <= 256 and all(isinstance(r, Rule) for r in rules), "bounded Rule extensions required")
        require(len({r.name for r in rules}) == len(rules), "extensions cannot shadow receiver rules")
        for rule in rules:
            _text(rule.name, "rule name")
            _text(rule.output, "rule output")
            _text(rule.contract_id, "rule contract")
            require(type(rule.inputs) is tuple and 1 <= len(rule.inputs) <= 8
                    and all(type(t) is str and t for t in rule.inputs) and callable(rule.fn),
                    "bounded typed receiver signature required")
        self._rules = {r.name: r for r in rules}
        interfaces = list(_interfaces()) + list(extra_interfaces)
        require(len(interfaces) <= 256 and all(isinstance(s, InterfaceSpec) for s in interfaces),
                "bounded InterfaceSpec extensions required")
        for interface in interfaces:
            _text(interface.name, "interface name")
            _text(interface.output_type, "interface output sort")
            require(type(interface.input_types) is tuple and 1 <= len(interface.input_types) <= 8
                    and all(type(t) is str and t for t in interface.input_types), "bounded interface input signature")
            require(type(interface.templates) is tuple and 1 <= len(interface.templates) <= 32,
                    "bounded interface template alternatives")
            require(type(interface.question_patterns) is tuple
                    and all(type(p) is str and len(p) <= 4096 for p in interface.question_patterns),
                    "bounded reviewed question patterns")
        require(len({s.name for s in interfaces}) == len(interfaces), "extensions cannot shadow interfaces")
        self._interfaces = {s.name: s for s in interfaces}
        paths = {ROOT / "apoly" / name for name in SOURCE_FILES}
        for rule in rules:
            source = inspect.getsourcefile(rule.fn)
            if source and Path(source).is_file():
                paths.add(Path(source).resolve())
        self._pins = {str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p):
                      hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
        for path, expected in (pins or {}).items():
            require(type(path) is str and type(expected) is str, "source pin path/digest strings required")
            require(path not in self._pins or self._pins[path] == expected, "conflicting source pin")
            self._pins[path] = expected
        self._rules_digest = self._contract_digest()
        self._verify()

    def _contract_digest(self):
        return digest({"rules": [{"name": r.name, "inputs": list(r.inputs), "output": r.output,
                                   "contract_id": r.contract_id, "callable": _callable_id(r.fn)}
                                  for r in self._rules.values()],
                       "interfaces": [{"name": s.name, "input_types": list(s.input_types),
                                        "output_type": s.output_type, "templates": list(s.templates),
                                        "question_patterns": list(s.question_patterns)}
                                       for s in self._interfaces.values()]})

    def _verify(self):
        self.registry.digest
        require(self._contract_digest() == self._rules_digest, "receiver/interface contract changed")
        for path, expected in self._pins.items():
            p = Path(path)
            p = p if p.is_absolute() else ROOT / p
            require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == expected,
                    "pinned receiver source changed: " + path)

    def bind(self, interface_name, input_names):
        self._verify()
        require(type(interface_name) is str and interface_name in self._interfaces, "unknown reviewed interface")
        interface = self._interfaces[interface_name]
        require(type(input_names) in (list, tuple) and len(input_names) == len(interface.input_types),
                "interface arity mismatch")
        ids = [self.registry.resolve(n) for n in input_names]
        if tuple(self.registry.get(i)["type"] for i in ids) != interface.input_types:
            raise ResolutionError("type-mismatch", "named occurrences have incompatible interface sorts")
        def replace(expression, depth=0):
            require(depth <= 32 and type(expression) is dict, "bounded interface expression required")
            if set(expression) == {"slot"}:
                i = expression["slot"]
                require(type(i) is int and 0 <= i < len(ids), "interface slot outside inputs")
                return ref(ids[i])
            require(set(expression) == {"rule", "inputs"} and type(expression["inputs"]) is list,
                    "interfaces can contain only typed rules and input slots")
            return step(expression["rule"], *(replace(a, depth + 1) for a in expression["inputs"]))
        return GoalBinding(interface.output_type, tuple(replace(t) for t in interface.templates), label=interface.name)

    def translate(self, question):
        """Conservative question -> existing named interface; never makes payloads."""
        self._verify()
        requests = []
        if type(question) is dict:
            if set(question) != {"interface", "inputs"}:
                return {"status": "unsupported-question", "reason": "structured interface/inputs required", "checker_calls": 0}
            requests = [(question["interface"], question["inputs"])]
        elif type(question) is str:
            for interface in self._interfaces.values():
                for pattern in interface.question_patterns:
                    match = re.fullmatch(pattern, question.strip(), flags=re.IGNORECASE)
                    if match:
                        requests.append((interface.name, list(match.groups())))
        if not requests:
            return {"status": "unsupported-question", "reason": "no reviewed anchored question template", "checker_calls": 0}
        answers, failures = [], []
        for interface_name, names in requests:
            try:
                answers.append(self.bind(interface_name, names).to_dict())
            except ResolutionError as exc:
                failures.append({"status": exc.status, "reason": str(exc), "checker_calls": 0})
            except GuardError as exc:
                failures.append({"status": "unsupported-question", "reason": str(exc), "checker_calls": 0})
        if len(answers) == 1:
            return {"status": "bound", "goal": answers[0], "registry_digest": self.registry.digest,
                    "checker_calls": 0, "payloads_inferred_from_prose": 0}
        if len(answers) > 1:
            return {"status": "ambiguous-interface", "reason": "multiple reviewed interfaces fit", "checker_calls": 0}
        return failures[0]

    def _expression(self, expression, *, depth=0, count=None):
        count = [0] if count is None else count
        count[0] += 1
        require(count[0] <= 4096, "expression occurrence budget")
        require(depth <= 32 and type(expression) is dict, "bounded target expression required")
        if set(expression) == {"object"}:
            oid = _text(expression["object"], "occurrence ID")
            return self.registry.get(oid)["type"], [oid], []
        require(set(expression) == {"rule", "inputs"} and type(expression["inputs"]) is list,
                "target expressions contain only registered occurrences and receiver rules")
        name = expression["rule"]
        require(type(name) is str and name in self._rules, "unknown expression receiver")
        rule = self._rules[name]
        require(len(expression["inputs"]) == len(rule.inputs), "receiver arity mismatch")
        children = [self._expression(a, depth=depth + 1, count=count) for a in expression["inputs"]]
        require(tuple(c[0] for c in children) == rule.inputs, "typed receiver substitution mismatch")
        if name == "preservation-profile":
            require(set(children[0][1]) == set(children[1][1]),
                    "preservation profile requires identical supplied origins")
        steps = {}
        for _, _, child_steps in children:
            steps.update({s["id"]: s for s in child_steps})
        node_id = "step-" + digest(expression)
        inputs = [a["object"] if "object" in a else "step-" + digest(a) for a in expression["inputs"]]
        steps[node_id] = {"id": node_id, "rule": name, "inputs": inputs,
                          "output_type": rule.output, "expression": deepcopy(expression)}
        return rule.output, [oid for c in children for oid in c[1]], list(steps.values())

    def plan(self, goal, *, max_steps=6, max_nodes=128, max_candidates=16):
        self._verify()
        bound = _goal(goal)
        require(type(max_steps) is int and 1 <= max_steps <= 32
                and type(max_nodes) is int and 1 <= max_nodes <= 512
                and type(max_candidates) is int and 1 <= max_candidates <= 32, "planning budget")
        candidates, residuals, visible, bindings = [], [], set(), {}
        for index, expression in enumerate(bound["alternatives"]):
            sort_name, occurrences, steps = self._expression(expression)
            require(steps and sort_name == bound["output_type"], "goal target must be a receiver of the requested sort")
            for oid in occurrences:
                obj = self.registry.get(oid)
                bindings[oid] = {"type": obj["type"], "digest": obj["digest"]}
            new_nodes = {s["id"] for s in steps} - visible
            reason = ("step-budget" if len(steps) > max_steps else
                      "candidate-budget" if len(candidates) >= max_candidates else
                      "node-budget" if len(visible | new_nodes) > max_nodes else None)
            if reason:
                residuals.append({"alternative": index, "reason": reason, "expression": deepcopy(expression),
                                  "required_steps": len(steps)})
                continue
            visible.update(new_nodes)
            candidates.append({"id": steps[-1]["id"], "alternative": index, "expression": deepcopy(expression),
                               "occurrences": occurrences, "steps": steps})
        packet = {"schema": "Theory261ObjectBoundPlan-v1", "baseline": BASELINE, "goal": bound,
                  "registry_digest": self.registry.digest, "object_registry": self.registry.snapshot(),
                  "input_bindings": bindings,
                  "rules_digest": self._rules_digest, "source_pins": deepcopy(self._pins),
                  "budgets": {"max_steps": max_steps, "max_nodes": max_nodes, "max_candidates": max_candidates},
                  "candidates": candidates, "planning_residuals": residuals, "nodes_considered": len(visible),
                  "automatic_promotions": 0, "authority": "unexecuted reviewed-interface alternatives"}
        packet["digest"] = digest(packet)
        return packet

    def execute(self, packet, *, goal, reviewer, evidence, checker_budget=6):
        """An external expected goal is mandatory: a packet hash is not authority."""
        self._verify()
        _text(reviewer, "manual reviewer")
        _text(evidence, "manual input evidence")
        require(type(checker_budget) is int and 0 <= checker_budget <= 128, "primitive checker budget")
        require(type(packet) is dict and digest({k: v for k, v in packet.items() if k != "digest"}) == packet.get("digest"),
                "plan packet digest changed")
        require(packet.get("goal") == _goal(goal), "packet does not bind the separately requested goal")
        budgets = packet.get("budgets")
        require(type(budgets) is dict and set(budgets) == {"max_steps", "max_nodes", "max_candidates"}, "plan budgets required")
        require(self.plan(goal, **budgets) == packet, "packet is not the current object-bound derivation")
        results, events, attempts = {}, [], []
        certificate, status, used = None, "no-certificate", set()
        for candidate in packet["candidates"]:
            used.add(candidate["alternative"])
            outcome, failed_at = "constructed", None
            for node in candidate["steps"]:
                nid = node["id"]
                if nid not in results:
                    if len(events) >= checker_budget:
                        outcome, failed_at = "budget-stop", nid
                        break
                    rule = self._rules[node["rule"]]
                    values = [deepcopy(results[i]["value"]) if i.startswith("step-") else self.registry.get(i)["value"]
                              for i in node["inputs"]]
                    # Catch declared mathematical input guards only. AssertionError,
                    # TypeError, etc. remain implementation failures, not obstructions.
                    try:
                        result = rule.fn(deepcopy(values))
                    except (GuardError, CategoryGuard) as exc:
                        result = {"status": "rejected", "value": {"reason": str(exc)}}
                    require(type(result) is dict and result.get("status") in STATUSES and "value" in result,
                            "receiver returned an invalid result envelope")
                    digest(result)
                    results[nid] = deepcopy(result)
                    events.append({"step": deepcopy(node), "input_hashes": [digest(v) for v in values],
                                   "result": deepcopy(result), "result_hash": digest(result)})
                outcome = results[nid]["status"]
                if outcome != "constructed":
                    failed_at = nid
                    break
            attempts.append({"candidate": candidate["id"], "alternative": candidate["alternative"],
                             "status": outcome, "stopped_at": failed_at})
            terminal = results.get(candidate["id"])
            if terminal and terminal["status"] in packet["goal"]["accepted_statuses"]:
                certificate = {"candidate": candidate["id"], "alternative": candidate["alternative"],
                               "expression": deepcopy(candidate["expression"]), "result": deepcopy(terminal),
                               "input_bindings": deepcopy(packet["input_bindings"])}
                status = terminal["status"]
                break
            if outcome == "budget-stop":
                status = "budget-stop"
                # A receiver-local stop does not exhaust the global checker budget;
                # another explicitly reviewed alternative may still succeed.
                if len(events) >= checker_budget:
                    break
        if certificate is None and packet["planning_residuals"]:
            status = "budget-stop"
        return {"schema": "Theory261ObjectBoundExecution-v1", "packet_digest": packet["digest"],
                "goal": deepcopy(packet["goal"]), "status": status, "certificate": certificate,
                "result": deepcopy(certificate["result"]["value"]) if certificate else None,
                "reviewer": reviewer, "evidence": evidence, "checker_calls": len(events),
                "checker_budget": checker_budget, "events": events, "attempts": attempts,
                "partial_constructions": {i: deepcopy(r) for i, r in results.items() if r["status"] == "constructed"},
                "unexecuted_alternatives": [deepcopy(c) for c in packet["candidates"] if c["alternative"] not in used],
                "planning_residuals": deepcopy(packet["planning_residuals"]),
                "automatic_promotions": 0, "authority": "exact bounded supplied-input receiver computation",
                "scope": "frozen named occurrences and reviewed target programs; no arbitrary prose mathematics",
                "reopening_conditions": ["increase the displayed construction/checker budget",
                                         "supply corrected or missing named raw inputs",
                                         "review a new interface, derivation, or receiver contract"]}

    def search(self, goal, *, reviewer, evidence, checker_budget=6, **planning_budgets):
        packet = self.plan(goal, **planning_budgets)
        result = self.execute(packet, goal=goal, reviewer=reviewer, evidence=evidence, checker_budget=checker_budget)
        result["plan"] = packet
        return result
