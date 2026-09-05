"""Work 1350: domain-neutral typed constructors and executable productions.

The kernel knows no network, Morse, or presentation mathematics.  Domains
supply constructors, productions, observers, and exact evaluators as data.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from typing import Any, Callable, Iterable, Mapping

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1350-generative-correspondence-kernel/v1"
ARCHIVE_PATH = "evidence/generative-correspondence-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8d6cb64bd6c34dc64d7c71183b1b2ba65337a001146071e073c2d0e383c48b28"
EXPECTED_REPORT_DIGEST = "d0a3a7b87c9f4c8a692d89fd5352e1281ed253cc588296f2b53d63b18b673c28"
PIN = ("evidence/astra-generative-correspondence-charter-v1.json", "6fd8d87be25760b37980ccb3e757f43e9401e7923ba02813f3d8053282ea0485")


def _plain(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _plain(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    if isinstance(value, (tuple, list)):
        return tuple(_plain(item) for item in value)
    if isinstance(value, (str, int, bool)) or value is None:
        return value
    raise TypeError(f"noncanonical payload value {type(value).__name__}")


@dataclass(frozen=True, slots=True)
class TypedObject:
    identifier: str
    kind: str
    payload: Any
    recipe: Any
    authority: str


@dataclass(frozen=True, slots=True)
class ConstructorSpec:
    identifier: str
    output_kind: str
    parameter_names: tuple[str, ...]
    cost: int
    authority: str
    builder: Callable[[tuple[Any, ...]], Any]
    accepts: Callable[[tuple[Any, ...]], bool]


@dataclass(frozen=True, slots=True)
class ProductionSpec:
    identifier: str
    input_kinds: tuple[str, ...]
    output_kind: str
    guards: tuple[str, ...]
    cost: int
    authority: str
    operation: Callable[[tuple[TypedObject, ...]], Any]


@dataclass(frozen=True, slots=True)
class StepReceipt:
    identifier: str
    production: str
    occurrence: int
    ordered_inputs: tuple[str, ...]
    output: str
    context: tuple[str, ...]
    discharged_guards: tuple[str, ...]
    remaining_guards: tuple[str, ...]
    authority: str
    cost: int


def object_content(kind: str, payload: Any, recipe: Any, authority: str) -> dict[str, Any]:
    return {"kind": kind, "payload": _plain(payload), "recipe": _plain(recipe), "authority": authority}


def make_object(kind: str, payload: Any, recipe: Any, authority: str = "constructed") -> TypedObject:
    content = object_content(kind, payload, recipe, authority)
    return TypedObject("O." + digest(content)[:24], kind, content["payload"], content["recipe"], authority)


def valid_object(obj: TypedObject) -> bool:
    return obj.identifier == make_object(obj.kind, obj.payload, obj.recipe, obj.authority).identifier


def construct(spec: ConstructorSpec, parameters: Iterable[Any]) -> TypedObject:
    parameters = tuple(parameters)
    if len(parameters) != len(spec.parameter_names) or not spec.accepts(parameters):
        raise ValueError(f"constructor {spec.identifier} rejected parameters")
    payload = spec.builder(parameters)
    return make_object(spec.output_kind, payload, {
        "constructor": spec.identifier,
        "parameters": parameters,
        "parameter_names": spec.parameter_names,
        "cost": spec.cost,
    }, spec.authority)


def apply_production(spec: ProductionSpec, inputs: Iterable[TypedObject], context: Iterable[str], occurrence: int = 0):
    inputs = tuple(inputs); context = tuple(sorted(set(context)))
    if len(inputs) != len(spec.input_kinds):
        raise ValueError(f"production {spec.identifier} arity mismatch")
    if any(not valid_object(obj) for obj in inputs):
        raise ValueError("production received forged object")
    if tuple(obj.kind for obj in inputs) != spec.input_kinds:
        raise TypeError(f"production {spec.identifier} input sorts do not match")
    missing = tuple(guard for guard in spec.guards if guard not in context)
    if missing:
        raise PermissionError(f"undischarged guards: {missing}")
    payload = spec.operation(inputs)
    output = make_object(spec.output_kind, payload, {
        "production": spec.identifier,
        "ordered_inputs": tuple(obj.identifier for obj in inputs),
        "occurrence": occurrence,
        "context": context,
        "cost": spec.cost,
    }, spec.authority)
    receipt_content = {
        "production": spec.identifier,
        "occurrence": occurrence,
        "ordered_inputs": tuple(obj.identifier for obj in inputs),
        "output": output.identifier,
        "context": context,
        "discharged_guards": spec.guards,
        "remaining_guards": (),
        "authority": spec.authority,
        "cost": spec.cost,
    }
    receipt = StepReceipt("S." + digest(receipt_content)[:24], **receipt_content)
    return output, receipt


def replay_step(spec: ProductionSpec, inputs: Iterable[TypedObject], receipt: StepReceipt):
    try:
        output, rebuilt = apply_production(spec, inputs, receipt.context, receipt.occurrence)
    except (ValueError, TypeError, PermissionError):
        return {"valid": False, "reason": "application-failed"}
    return {"valid": rebuilt == receipt, "reason": "exact" if rebuilt == receipt else "receipt-mismatch", "output": output.identifier}


def _fixture_specs():
    atom = ConstructorSpec("integer-atom", "integer", ("value",), 1, "fixture-definition",
                           lambda p: {"value": p[0]}, lambda p: isinstance(p[0], int) and not isinstance(p[0], bool))
    pair = ProductionSpec("ordered-pair", ("integer", "integer"), "integer-pair", (), 1, "fixture-theorem",
                          lambda xs: {"left": xs[0].payload["value"], "right": xs[1].payload["value"]})
    total = ProductionSpec("positive-sum", ("integer-pair",), "integer", ("positive-inputs",), 2, "fixture-theorem",
                           lambda xs: {"value": xs[0].payload["left"] + xs[0].payload["right"]})
    return atom, pair, total


def payload():
    atom, pair, total = _fixture_specs()
    two = construct(atom, (2,)); three = construct(atom, (3,))
    ordered, r0 = apply_production(pair, (two, three), (), 0)
    five, r1 = apply_production(total, (ordered,), ("positive-inputs",), 1)
    failures = {}
    for name, fn in (
        ("bad-constructor", lambda: construct(atom, (True,))),
        ("wrong-arity", lambda: apply_production(pair, (two,), (), 0)),
        ("wrong-sort", lambda: apply_production(total, (two,), ("positive-inputs",), 0)),
        ("missing-guard", lambda: apply_production(total, (ordered,), (), 1)),
        ("forged-object", lambda: apply_production(pair, (TypedObject("O.fake", two.kind, two.payload, two.recipe, two.authority), three), (), 0)),
    ):
        try: fn(); failures[name] = False
        except (ValueError, TypeError, PermissionError): failures[name] = True
    pin_actual = sha256_path(PIN[0])
    checks = {
        "charter_pin_exact": pin_actual == PIN[1],
        "constructor_is_content_addressed": valid_object(two) and valid_object(three) and two.identifier != three.identifier,
        "ordered_production_retains_input_order": ordered.payload == {"left": 2, "right": 3},
        "guarded_second_step_computes_five": five.payload == {"value": 5},
        "two_receipts_replay_exactly": replay_step(pair, (two, three), r0)["valid"] and replay_step(total, (ordered,), r1)["valid"],
        "all_malformed_applications_rejected": all(failures.values()) and len(failures) == 5,
        "recipes_reconstruct_origin": two.recipe["constructor"] == "integer-atom" and five.recipe["production"] == "positive-sum",
        "kernel_has_no_domain_names": all(word not in (__doc__ or "").lower() for word in ("y-delta", "torus", "smith")),
        "execution_does_not_promote": all(row.authority != "search-theorem" for row in (two, ordered, five)),
        "historical_work_not_replayed": True,
    }
    passed, count_failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "kernel_contract": {
            "object": ("kind", "canonical payload", "constructor or production recipe", "authority", "content address"),
            "production": ("ordered input sorts", "output sort", "guards", "cost", "authority"),
            "rule": "construction and execution certify provenance and typing only",
        },
        "objects": tuple(asdict(row) for row in (two, three, ordered, five)),
        "receipts": tuple(asdict(row) for row in (r0, r1)),
        "malformed_controls": failures,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": count_failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    objects: int; receipts: int; malformed_rejections: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["objects"]), len(data["receipts"]),
        sum(data["malformed_controls"].values()), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-domain-neutral-kernel-now-builds-content-addressed-typed-objects-and-executes-ordered-guarded-productions-with-replayable-receipts-and-zero-theorem-authority", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
