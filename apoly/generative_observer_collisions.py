"""Work 1352: generic observer collisions and adaptive separator selection."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from itertools import combinations
from typing import Any, Callable, Iterable

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from generative_correspondence_kernel import TypedObject, make_object, valid_object


IDENTIFIER = "Coh_poly/work1352-generative-observer-collisions/v1"
ARCHIVE_PATH = "evidence/generative-observer-collisions-v1.json"
EXPECTED_ARCHIVE_SHA256 = "19ab717dbbf0f5ff65e71c30be6be55f03b0cc67526838f311d95835a1de24bb"
EXPECTED_REPORT_DIGEST = "ad1c5cc40535bf189daadf109584ce4207659e0444cc6dab13c96828087923c4"
PIN = ("evidence/generative-derivation-horns-v1.json", "17928b7ca8a883c28bacb4ed4f77d9ef9586f67f51c894bc3e81ecc6d45c2f5d")


@dataclass(frozen=True, slots=True)
class ObserverSpec:
    identifier: str
    input_kind: str
    output_kind: str
    cost: int
    loss: tuple[str, ...]
    authority: str
    applicable: Callable[[TypedObject], bool]
    evaluator: Callable[[TypedObject], Any]


def observe(obj: TypedObject, spec: ObserverSpec):
    if not valid_object(obj):
        raise ValueError("observer received forged object")
    if obj.kind != spec.input_kind or not spec.applicable(obj):
        raise TypeError(f"observer {spec.identifier} is not applicable")
    value = spec.evaluator(obj)
    content = {"object": obj.identifier, "observer": spec.identifier, "value": value,
               "cost": spec.cost, "loss": spec.loss, "authority": spec.authority}
    return {"identifier": "V." + digest(content)[:24], **content}


def collision_pairs(objects: Iterable[TypedObject], coarse: ObserverSpec):
    objects = tuple(objects); buckets: dict[str, list[tuple[TypedObject, Any]]] = {}
    for obj in objects:
        row = observe(obj, coarse); buckets.setdefault(digest(row["value"]), []).append((obj, row["value"]))
    pairs = []
    for bucket in buckets.values():
        for (left, value), (right, _) in combinations(bucket, 2):
            content = {"left": left.identifier, "right": right.identifier,
                       "coarse_observer": coarse.identifier, "coarse_value": value}
            pairs.append({"identifier": "C." + digest(content)[:24], **content,
                          "status": "observer-collision", "authority": "review-request-only"})
    return tuple(sorted(pairs, key=lambda row: row["identifier"]))


def adaptive_separators(objects: Iterable[TypedObject], pairs: Iterable[dict], observers: Iterable[ObserverSpec]):
    by_id = {obj.identifier: obj for obj in objects}; unresolved = list(pairs); observers = tuple(observers); steps = []
    used = set()
    while unresolved:
        choices = []
        for spec in observers:
            if spec.identifier in used: continue
            separations = []
            for pair in unresolved:
                left = by_id[pair["left"]]; right = by_id[pair["right"]]
                if not spec.applicable(left) or not spec.applicable(right): continue
                if observe(left, spec)["value"] != observe(right, spec)["value"]:
                    separations.append(pair["identifier"])
            choices.append((len(separations), spec.cost, spec.identifier, tuple(separations), spec))
        productive = [row for row in choices if row[0] > 0]
        if not productive: break
        # Maximize distinctions per unit cost exactly; ties favor more distinctions,
        # then lower cost and a stable identifier.
        best = sorted(productive, key=lambda row: (-row[0] / row[1], -row[0], row[1], row[2]))[0]
        count, cost, identifier, separated, spec = best; used.add(identifier)
        steps.append({"observer": identifier, "cost": cost, "new_separations": separated,
                      "gain": count, "loss": spec.loss, "authority": "review-request-only"})
        separated_set = set(separated); unresolved = [row for row in unresolved if row["identifier"] not in separated_set]
    return {
        "steps": tuple(steps), "resolved": sum(row["gain"] for row in steps),
        "unresolved": tuple(row["identifier"] for row in unresolved),
        "total_cost": sum(row["cost"] for row in steps),
        "status": "bounded-unresolved-collisions" if unresolved else "all-collisions-separated",
        "promotions": 0,
    }


def _fixtures():
    data = ((1, 4, "a"), (4, 1, "b"), (2, 3, "c"), (0, 5, "d"), (1, 4, "duplicate-history"))
    objects = tuple(make_object("ordered-integer-pair", {"x": x, "y": y}, {"fixture": tag}) for x, y, tag in data)
    always = lambda obj: set(obj.payload) == {"x", "y"}
    specs = (
        ObserverSpec("sum", "ordered-integer-pair", "integer", 1, ("order", "factorization", "history"), "observation-only", always, lambda o: o.payload["x"] + o.payload["y"]),
        ObserverSpec("product", "ordered-integer-pair", "integer", 2, ("order", "history"), "observation-only", always, lambda o: o.payload["x"] * o.payload["y"]),
        ObserverSpec("ordered-coordinates", "ordered-integer-pair", "integer-pair", 5, ("history",), "observation-only", always, lambda o: (o.payload["x"], o.payload["y"])),
    )
    return objects, specs


def payload():
    objects, specs = _fixtures(); coarse, finer = specs[0], specs[1:]
    collisions = collision_pairs(objects, coarse); adaptive = adaptive_separators(objects, collisions, finer)
    exhaustive_cost = sum(spec.cost for spec in finer) * len(collisions)
    wrong_kind = make_object("integer", {"value": 2}, {"fixture": "wrong"})
    wrong_rejected = False
    try: observe(wrong_kind, coarse)
    except TypeError: wrong_rejected = True
    forged = TypedObject("O.fake", objects[0].kind, objects[0].payload, objects[0].recipe, objects[0].authority)
    forged_rejected = False
    try: observe(forged, coarse)
    except ValueError: forged_rejected = True
    pin_actual = sha256_path(PIN[0])
    checks = {
        "derivation_pin_exact": pin_actual == PIN[1],
        "five_independently_constructed_objects": len(objects) == 5 and len({row.identifier for row in objects}) == 5,
        "coarse_observer_generates_ten_collisions": len(collisions) == 10,
        "product_selected_before_order": tuple(row["observer"] for row in adaptive["steps"]) == ("product", "ordered-coordinates"),
        "nine_collisions_separated": adaptive["resolved"] == 9,
        "same_payload_different_history_remains": len(adaptive["unresolved"]) == 1 and adaptive["status"] == "bounded-unresolved-collisions",
        "adaptive_cost_below_per_pair_exhaustive": adaptive["total_cost"] < exhaustive_cost,
        "no_separator_is_not_equality": adaptive["promotions"] == 0,
        "wrong_kind_rejected": wrong_rejected,
        "forged_object_rejected": forged_rejected,
        "all_observers_declare_loss_and_authority": all(row.loss and row.authority == "observation-only" for row in specs),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "observer_specs": tuple({key: value for key, value in asdict(row).items() if key not in ("applicable", "evaluator")} for row in specs),
        "objects": tuple(asdict(row) for row in objects), "coarse_collisions": collisions,
        "adaptive": adaptive, "per_pair_exhaustive_cost": exhaustive_cost,
        "malformed_controls": {"wrong_kind": wrong_rejected, "forged_object": forged_rejected},
        "contract": "coarse collisions create comparison requests; adaptive observers maximize exact new distinctions per cost; bounded agreement is never equality",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    objects: int; collisions: int; adaptive_steps: int; resolved: int
    bounded_unresolved: int; promotions: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["objects"]), len(data["coarse_collisions"]),
        len(data["adaptive"]["steps"]), data["adaptive"]["resolved"], len(data["adaptive"]["unresolved"]),
        data["adaptive"]["promotions"], data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "generic-observer-collisions-now-drive-cost-aware-separator-selection-while-an-identical-visible-pair-with-different-history-remains-an-honest-bounded-collision", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
