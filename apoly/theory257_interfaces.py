"""Theory257 reviewed interfaces over source-pinned atlas records.

This is an admission and proposal layer, not a mathematical adjudicator. A
reviewer's disposition remains separate from a TechniqueContract, and neither
an evidence address nor a grammar sort is automatically a native constructor.
Only the existing mechanism runtime's explicitly bounded checkers execute.

JSON input shapes (all paths are relative to the supplied repository root):

* SourceRef: path, sha256, optional one-based JSONL line, optional RFC6901
  json_pointer, optional record_id (checked against the selected object's id).
* ReviewedRecord: id, source_ref, payload_sha256, relation_role, disposition,
  operative_claim, authority, reviewed_by, evidence, relation_kinds and optional
  contract_ids. Roles are open vocabulary; no role enables execution.
* TechniqueContract: the native mechanism_discovery schema, plus source.sha256
  and optional output_holes (named, typed obligations, never inferred outputs).
* SeedBinding: id, record_id, native_source, native_payload_sha256,
  refined_sort, category, axes, required_fields (JSON-pointer -> primitive JSON
  type), required_guards, dependency_bindings (role -> existing state object),
  reviewed_by and evidence. This admits an exact source payload as object.data,
  not a map or theorem. Required guards need current native guard certificates.

Manufactured fixture coverage lives in test_theory257_interfaces.py. Real
contracts, decisions, guard judgments and probe events are supplied separately
by the main mathematical integrator. The blind evaluation key is never read.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import re
from time import perf_counter_ns
from typing import Any

from federated_atlas import sha_bytes
from mechanism_discovery import (
    certificate_applies, digest, validate_contract, validate_state,
)
from mechanism_runtime import (
    callback_adapter, contract_adapter, feedback_round, run_round,
)


SCHEMA = "Theory257-reviewed-interfaces-v1"
GENERIC_SORTS = {"TypedPacket", "Any", "object", "unknown", "unspecified", "*"}
JSON_TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}


def _required(row: dict, fields: set[str], kind: str) -> None:
    missing = fields - row.keys()
    if missing:
        raise ValueError(f"{kind}: missing {sorted(missing)}")
    if row.get("automatic_promotions", 0) != 0:
        raise ValueError(f"{kind}: automatic promotion forbidden")


def _nonempty(row: dict, fields: tuple[str, ...], kind: str) -> None:
    if any(not isinstance(row.get(key), str) or not row[key].strip() for key in fields):
        raise ValueError(f"{kind}: nonempty text required for {fields}")


def _digest_string(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def _source_path(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError("source path must be repository-relative")
    if Path(relative).name == "theory257-blind-key.json":
        raise ValueError("blind evaluation key is not an interface source")
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("source path escapes the pinned root")
    if path.name == "theory257-blind-key.json":
        raise ValueError("blind evaluation key is not an interface source")
    return path


def _verified_bytes(root: Path, ref: dict) -> bytes:
    _required(ref, {"path", "sha256"}, "SourceRef")
    if not _digest_string(ref["sha256"]):
        raise ValueError("SourceRef: invalid sha256")
    raw = _source_path(root, ref["path"]).read_bytes()
    if sha_bytes(raw) != ref["sha256"]:
        raise ValueError(f"source hash mismatch: {ref['path']}")
    return raw


def json_pointer(value: Any, pointer: str) -> Any:
    """Resolve an RFC6901 occurrence; malformed escapes/indices are rejected."""
    if pointer == "":
        return value
    if not isinstance(pointer, str) or not pointer.startswith("/"):
        raise ValueError("invalid JSON pointer")
    current = value
    for raw in pointer[1:].split("/"):
        if re.search(r"~(?![01])", raw):
            raise ValueError("invalid JSON pointer escape")
        key = raw.replace("~1", "/").replace("~0", "~")
        try:
            if isinstance(current, list):
                if not re.fullmatch(r"0|[1-9][0-9]*", key):
                    raise ValueError("invalid JSON array index")
                current = current[int(key)]
            elif isinstance(current, dict):
                current = current[key]
            else:
                raise ValueError("JSON pointer descends into scalar")
        except (KeyError, IndexError) as error:
            raise ValueError(f"JSON pointer absent: {pointer}") from error
    return current


def read_source(root: Path, ref: dict) -> Any:
    """Hydrate a pinned JSON/JSONL occurrence without executing any source code."""
    raw = _verified_bytes(Path(root), ref)
    if "line" in ref:
        line = ref["line"]
        if type(line) is not int or line < 1:
            raise ValueError("SourceRef line must be a positive one-based integer")
        lines = raw.splitlines()
        if line > len(lines):
            raise ValueError("SourceRef line absent")
        raw = lines[line - 1]
    try:
        def reject_constant(value):
            raise ValueError(f"non-JSON numeric constant: {value}")
        payload = json.loads(raw, parse_constant=reject_constant)
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError("SourceRef does not select JSON") from error
    payload = json_pointer(payload, ref.get("json_pointer", ""))
    if "record_id" in ref and (
        not isinstance(payload, dict) or payload.get("id") != ref["record_id"]
    ):
        raise ValueError("source record ID mismatch")
    return payload


def _check_schema(payload: Any, required_fields: dict) -> None:
    if not isinstance(required_fields, dict) or not required_fields:
        raise ValueError("binding must declare nonempty required_fields")
    for pointer, typename in required_fields.items():
        if not isinstance(typename, str) or typename not in JSON_TYPES:
            raise ValueError(f"unsupported JSON type: {typename}")
        value = json_pointer(payload, pointer)
        valid = {
            "object": isinstance(value, dict),
            "array": isinstance(value, list),
            "string": isinstance(value, str),
            "integer": type(value) is int,
            "number": type(value) in (int, float),
            "boolean": type(value) is bool,
            "null": value is None,
        }[typename]
        if not valid:
            raise ValueError(f"binding schema mismatch at {pointer}: expected {typename}")


class ReviewedInterfaces:
    """An explicit reviewed registry; constructing it grants no proof authority."""

    def __init__(self, root: Path, records: list[dict], contracts: list[dict],
                 bindings: list[dict] = ()):
        self.root = Path(root).resolve()
        self.records = self._unique(records, "record")
        self.contracts = self._unique(contracts, "contract")
        self.bindings = self._unique(bindings, "binding")
        self.pins: dict[str, str] = {}
        # A 28k-record tranche shares a few hundred native source files. Read
        # and parse each once during admission; the cache is discarded before
        # use. Every run still verifies current source bytes in _check_pins.
        self._admission_sources: dict[tuple[str, str, bool], Any] = {}
        for record in self.records.values():
            self._validate_record(record)
        for contract in self.contracts.values():
            self._validate_contract(contract)
        for record in self.records.values():
            unknown = set(record.get("contract_ids", ())) - self.contracts.keys()
            if unknown:
                raise ValueError(f"unknown explicitly associated contracts: {sorted(unknown)}")
        for binding in self.bindings.values():
            self._validate_binding(binding)
        self.registry_digest = digest({
            "schema": SCHEMA, "records": self.records,
            "contracts": self.contracts, "bindings": self.bindings,
        })
        del self._admission_sources

    @staticmethod
    def _unique(rows, kind: str) -> dict[str, dict]:
        result = {}
        for row in rows:
            _nonempty(row, ("id",), kind)
            if row["id"] in result:
                raise ValueError(f"duplicate {kind} ID: {row['id']}")
            result[row["id"]] = deepcopy(row)
        return result

    def _pin(self, ref: dict) -> None:
        prior = self.pins.get(ref["path"])
        if prior is not None and prior != ref["sha256"]:
            raise ValueError("conflicting source versions in one registry")
        self.pins[ref["path"]] = ref["sha256"]

    def _read_admission(self, ref: dict) -> Any:
        key = (ref["path"], ref["sha256"], "line" in ref)
        if key not in self._admission_sources:
            raw = _verified_bytes(self.root, ref)
            def reject_constant(value):
                raise ValueError(f"non-JSON numeric constant: {value}")
            if "line" in ref:
                self._admission_sources[key] = [json.loads(line, parse_constant=reject_constant)
                                                for line in raw.splitlines()]
            else:
                self._admission_sources[key] = json.loads(raw, parse_constant=reject_constant)
        value = self._admission_sources[key]
        if "line" in ref:
            line = ref["line"]
            if type(line) is not int or line < 1 or not isinstance(value, list) or line > len(value):
                raise ValueError("SourceRef line absent or invalid")
            value = value[line - 1]
        value = json_pointer(value, ref.get("json_pointer", ""))
        if ref.get("record_id") is not None and (
            not isinstance(value, dict) or value.get("id") != ref["record_id"]
        ):
            raise ValueError("source record ID mismatch")
        return value

    def _validate_record(self, record: dict) -> None:
        _required(record, {"id", "source_ref", "payload_sha256", "relation_role",
                           "disposition", "operative_claim", "authority", "reviewed_by",
                           "evidence", "relation_kinds"}, "ReviewedRecord")
        _nonempty(record, ("relation_role", "disposition", "operative_claim", "authority",
                           "reviewed_by"), "ReviewedRecord")
        if not record["evidence"] or not isinstance(record["relation_kinds"], list) or any(
            not isinstance(kind, str) or not kind for kind in record["relation_kinds"]
        ):
            raise ValueError("record evidence and explicit relation_kinds required")
        payload = self._read_admission(record["source_ref"])
        if digest(payload) != record["payload_sha256"]:
            raise ValueError("record payload hash mismatch")
        if record["source_ref"].get("record_id") != record["id"]:
            raise ValueError("record disposition must pin the exact source record ID")
        self._pin(record["source_ref"])

    def _validate_contract(self, contract: dict) -> None:
        # Native validation retains capability, exact role and bounded-checker
        # restrictions. The additional file pin does not establish source truth.
        _required(contract, {"source"}, "TechniqueContract")
        source = contract["source"]
        _verified_bytes(self.root, source)
        validate_contract(contract, self.root)
        _nonempty(contract, ("reviewed_by", "authority"), "TechniqueContract")
        if "output_holes" in contract:
            if not isinstance(contract["output_holes"], list):
                raise ValueError("output_holes must be explicitly named obligations")
            names = []
            for hole in contract["output_holes"]:
                _nonempty(hole, ("name", "sort", "category"), "output hole")
                names.append(hole["name"])
            if len(names) != len(set(names)):
                raise ValueError("duplicate output hole name")
        self._pin(source)

    def _validate_binding(self, binding: dict) -> None:
        _required(binding, {"id", "record_id", "native_source", "native_payload_sha256",
                            "refined_sort", "category", "axes", "required_fields",
                            "required_guards", "dependency_bindings", "reviewed_by",
                            "evidence"}, "SeedBinding")
        _nonempty(binding, ("refined_sort", "category", "reviewed_by"), "SeedBinding")
        if binding["record_id"] not in self.records:
            raise ValueError("binding needs a separately reviewed source record")
        if binding["refined_sort"] in GENERIC_SORTS:
            raise ValueError("binding needs a refined sort, not a generic placeholder")
        if not isinstance(binding["axes"], dict) or not binding["axes"]:
            raise ValueError("binding must declare receiver axes")
        if not isinstance(binding["required_guards"], list) or any(
            not isinstance(guard, str) or not guard for guard in binding["required_guards"]
        ):
            raise ValueError("binding required_guards must be explicit names")
        if not isinstance(binding["dependency_bindings"], dict) or any(
            not isinstance(role, str) or not role or not isinstance(oid, str) or not oid
            for role, oid in binding["dependency_bindings"].items()
        ):
            raise ValueError("binding dependency_bindings must name state occurrences")
        if binding["required_guards"] and not binding["dependency_bindings"]:
            raise ValueError("guarded binding needs dependency occurrences")
        if not binding["evidence"]:
            raise ValueError("binding needs receiver-local review evidence")
        payload = self._read_admission(binding["native_source"])
        if digest(payload) != binding["native_payload_sha256"]:
            raise ValueError("native payload hash mismatch")
        _check_schema(payload, binding["required_fields"])
        self._pin(binding["native_source"])

    def source_versions(self) -> dict[str, str]:
        return deepcopy(self.pins)

    def _check_registry(self) -> None:
        if digest({"schema": SCHEMA, "records": self.records,
                   "contracts": self.contracts, "bindings": self.bindings}) != self.registry_digest:
            raise ValueError("reviewed registry mutated; construct a newly pinned registry")

    def _check_pins(self, state: dict) -> None:
        self._check_registry()
        validate_state(state)
        for path, expected in self.pins.items():
            if state.get("source_versions", {}).get(path) != expected:
                raise ValueError(f"state does not pin reviewed source: {path}")
            _verified_bytes(self.root, {"path": path, "sha256": expected})

    def bind_seed(self, state: dict, binding_id: str, object_id: str) -> dict:
        """Explicit pre-investigation representation admission, not a probe.

        After services/probes have run, new objects must instead arrive through
        an independently adjudicated ProbeOutcome in the native feedback API.
        No relation, guard status, map or theorem is inferred by this method.
        """
        self._check_pins(state)
        if state.get("events") or state.get("service_reports"):
            raise ValueError("seed binding is initialization-only; use a ProbeOutcome")
        if not isinstance(object_id, str) or not object_id or object_id in state["objects"]:
            raise ValueError("seed object must have a fresh occurrence ID")
        if binding_id not in self.bindings:
            raise ValueError("unreviewed record-to-port binding")
        binding = self.bindings[binding_id]
        dependencies = binding["dependency_bindings"]
        if any(oid not in state["objects"] for oid in dependencies.values()):
            raise ValueError("binding dependency object absent")
        required_pins = {binding["native_source"]["path"]: binding["native_source"]["sha256"]}
        record_ref = self.records[binding["record_id"]]["source_ref"]
        required_pins[record_ref["path"]] = record_ref["sha256"]
        certificates = []
        for guard in binding["required_guards"]:
            applicable = [cert for cert in state.get("guard_certificates", ())
                          if cert["guard"] == guard
                          and cert["bindings"] == dependencies
                          and all(cert["source_versions"].get(path) == version
                                  for path, version in required_pins.items())
                          and certificate_applies(state, cert, dependencies)]
            if not applicable:
                raise ValueError(f"binding guard lacks a current dependency certificate: {guard}")
            certificates.append(sorted(applicable, key=lambda cert: cert["id"])[0]["id"])
        payload = read_source(self.root, binding["native_source"])
        if digest(payload) != binding["native_payload_sha256"]:
            raise ValueError("native payload changed before binding")
        _check_schema(payload, binding["required_fields"])
        result = deepcopy(state)
        result["objects"][object_id] = {
            "sort": binding["refined_sort"], "category": binding["category"],
            "axes": deepcopy(binding["axes"]), "data": payload,
            "authority": "source-scoped representation admission; not theorem transport",
            "source_binding": {"binding_id": binding_id, "record_id": binding["record_id"],
                               "source_ref": deepcopy(binding["native_source"]),
                               "payload_sha256": binding["native_payload_sha256"]},
        }
        receipt = {
            "binding_id": binding_id, "binding_digest": digest(binding),
            "object_id": object_id, "source_record_id": binding["record_id"],
            "native_payload_sha256": binding["native_payload_sha256"],
            "guard_certificate_ids": certificates,
            "dependency_bindings": deepcopy(dependencies), "source_versions": required_pins,
            "evidence": deepcopy(binding["evidence"]), "reviewed_by": binding["reviewed_by"],
            "authority": "checked schema/source admission only; no native map inferred",
            "automatic_promotions": 0,
        }
        receipt["id"] = digest(receipt)
        result.setdefault("seed_binding_receipts", []).append(receipt)
        validate_state(result)
        return result

    def search_records(self, *, text: str = "", relation_kinds=(), record_ids=(),
                       limit: int = 8) -> dict:
        """Search provenance separately; matching here cannot enable an action.

        Text searches require every supplied token in the operative claim or
        exact ID (not generic guard prose). Semantic retrieval uses explicitly
        reviewed relation kinds. No fallback pads an unrelated query's results.
        """
        if type(limit) is not int or limit < 1:
            raise ValueError("positive record-search limit required")
        self._check_registry()
        terms = set(re.findall(r"[a-z0-9]+", text.lower()))
        kinds, ids = set(relation_kinds), set(record_ids)
        hits = []
        for record in self.records.values():
            tokens = set(re.findall(r"[a-z0-9]+", (
                record["id"] + " " + record["operative_claim"]).lower()))
            channels = []
            if record["id"] in ids:
                channels.append("exact-record")
            if kinds & set(record["relation_kinds"]):
                channels.append("reviewed-relation")
            if terms and terms <= tokens:
                channels.append("operative-text-only")
            if channels:
                hits.append({"record": deepcopy(record), "channels": channels,
                             "executable": False, "automatic_promotions": 0,
                             "semantic_entailment": False,
                             "authority": "searchable reviewed disposition; not an operation"})
        hits.sort(key=lambda row: ("exact-record" not in row["channels"], row["record"]["id"]))
        return {"hits": hits[:limit], "abstained": not hits,
                "visibility": {"reviewed_records": len(self.records), "matched": len(hits),
                               "lost_to_cap": max(0, len(hits) - limit)},
                "automatic_promotions": 0}

    def _adapters(self, *, allow_missing: bool, limit: int, index_limit: int):
        contracts = contract_adapter(list(self.contracts.values()), abductive=allow_missing,
                                     limit=limit, index_limit=index_limit)

        def expose_questions(state):
            output = contracts.run(state)
            facts = {tuple(rel) for rel in state["relations"]}
            for candidate in output["candidates"]:
                contract = self.contracts[candidate["contract_id"]]
                bindings = candidate["bindings"]
                bound_relations = [[kind, bindings[left], bindings[right]]
                                   for kind, left, right in contract["relations"]]
                candidate["operative_trigger"] = {
                    "source": deepcopy(contract["source"]),
                    "declared_role_relations": deepcopy(contract["relations"]),
                    "matched_state_relations": [rel for rel in bound_relations if tuple(rel) in facts],
                    "authority": "supplied relational facts matched; no source-to-target entailment inferred",
                }
                candidate["input_holes"] = [
                    {"name": role, **deepcopy(contract["roles"][role])}
                    for role in candidate["missing_roles"]]
                candidate["relation_holes"] = [
                    {"name": f"relation-{number}", "predicate": declared[0],
                     "roles": declared[1:], "bound_arguments": bound[1:],
                     "authority": "required fact not supplied"}
                    for number, (declared, bound) in enumerate(zip(contract["relations"], bound_relations))
                    if tuple(bound) not in facts]
                candidate["output_holes"] = deepcopy(contract.get("output_holes", []))
                candidate["output_declaration"] = (
                    "explicit unconstructed obligations" if "output_holes" in contract
                    else "not-supplied-by-contract; no output inferred")
            return output

        questions = callback_adapter(contracts.name, contracts.service_class,
                                     contracts.source_digest, contracts.dependencies,
                                     expose_questions)

        def evidence(state):
            # A reviewed recipe names its source records explicitly. Those
            # associations are provenance, not new predicates or bindings.
            # Do not require historical role labels to equal current question
            # predicates, and do not retrieve an anchor for a rejected recipe.
            matched = contracts.run(state)["candidates"]
            matched_contracts = {row["contract_id"] for row in matched}
            anchor_ids = {
                rid for cid in matched_contracts
                for rid in self.contracts[cid].get("atlas_ids", ())
            }
            anchor_ids.update(record["id"] for record in self.records.values()
                              if matched_contracts & set(record.get("contract_ids", ())))
            found = self.search_records(relation_kinds=[rel[0] for rel in state["relations"]],
                                        record_ids=anchor_ids,
                                        limit=limit)
            for hit in found["hits"]:
                hit["matched_recipe_sources"] = sorted(
                    cid for cid in matched_contracts
                    if hit["record"]["id"] in self.contracts[cid].get("atlas_ids", ())
                    or cid in hit["record"].get("contract_ids", ()))
            return {"candidates": [], "partials": found["hits"], "rejections": [],
                    "spent": {"reviewed_dispositions": len(self.records), "exact_checker_calls": 0},
                    "visibility": found["visibility"], "authority": "retrieval-only"}

        return [questions, callback_adapter(
            "reviewed-record-provenance", "atlas-retrieval", self.registry_digest,
            {"relations", "source_versions"}, evidence)]

    def run(self, state: dict, *, round_id: str, limit: int = 8,
            index_limit: int = 64, allow_missing: bool = False) -> dict:
        """Run the existing typed proposal service with nonexecuting provenance."""
        started = perf_counter_ns()
        self._check_pins(state)
        result = run_round(state, self._adapters(allow_missing=allow_missing, limit=limit,
                                               index_limit=index_limit),
                           round_id=round_id, portfolio_limit=limit, protected_slots=0)
        result["interface_registry_digest"] = self.registry_digest
        result["interface_parameters"] = {"limit": limit, "index_limit": index_limit,
                                          "allow_missing": allow_missing}
        result["interface_freeze_digest"] = self._round_digest(result)
        result["interface_wall_ms"] = (perf_counter_ns() - started) / 1_000_000
        return result

    @staticmethod
    def _round_digest(result: dict) -> str:
        return digest({"state": result["state"], "portfolio": result["portfolio"],
                       "registry": result["interface_registry_digest"],
                       "parameters": result["interface_parameters"]})

    def feedback(self, first: dict, event: dict, *, round_id: str) -> dict:
        """Consume a reviewed native ProbeOutcome, retaining full event chronology."""
        started = perf_counter_ns()
        if first.get("interface_registry_digest") != self.registry_digest:
            raise ValueError("feedback registry changed from the frozen first round")
        if first.get("interface_freeze_digest") != self._round_digest(first):
            raise ValueError("frozen question/proposal state changed before feedback")
        self._check_pins(first["state"])
        if event.get("source_version_updates") and any(
            path in self.pins and version != self.pins[path]
            for path, version in event["source_version_updates"].items()
        ):
            raise ValueError("feedback cannot silently change a reviewed source pin")
        params = first["interface_parameters"]
        result = feedback_round(first, event, self._adapters(**params), round_id=round_id,
                                portfolio_limit=params["limit"], protected_slots=0)
        result["interface_registry_digest"] = self.registry_digest
        result["interface_parameters"] = deepcopy(params)
        result["interface_freeze_digest"] = self._round_digest(result)
        result["probe_authority"] = "caller-supplied receiver-local judgment; not certified by this interface"
        result["interface_wall_ms"] = (perf_counter_ns() - started) / 1_000_000
        return result
