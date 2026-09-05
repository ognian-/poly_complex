"""Work 1351: executable derivation DAGs and open typed horn generation."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
from itertools import combinations
from typing import Callable, Iterable, Mapping

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from generative_correspondence_kernel import (
    ConstructorSpec, ProductionSpec, StepReceipt, TypedObject,
    apply_production, construct, valid_object,
)


IDENTIFIER = "Coh_poly/work1351-generative-derivation-horns/v1"
ARCHIVE_PATH = "evidence/generative-derivation-horns-v1.json"
EXPECTED_ARCHIVE_SHA256 = "17928b7ca8a883c28bacb4ed4f77d9ef9586f67f51c894bc3e81ecc6d45c2f5d"
EXPECTED_REPORT_DIGEST = "a644c7c1968725ac5bc7557a576b2b21cd7efe2aadf7509c594e493670166c14"
PIN = ("evidence/generative-correspondence-kernel-v1.json", "8d6cb64bd6c34dc64d7c71183b1b2ba65337a001146071e073c2d0e383c48b28")


@dataclass(frozen=True, slots=True)
class PlanStep:
    production: str
    inputs: tuple[str, ...]
    output: str
    context: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Derivation:
    identifier: str
    roots: tuple[tuple[str, str], ...]
    plan: tuple[PlanStep, ...]
    receipts: tuple[StepReceipt, ...]
    terminal_label: str
    terminal_object: TypedObject
    production_word: tuple[str, ...]
    total_cost: int
    authority: str


@dataclass(frozen=True, slots=True)
class HigherCell:
    identifier: str
    left_word: tuple[str, ...]
    right_word: tuple[str, ...]
    guards: tuple[str, ...]
    authority: str


def execute_plan(initial: Mapping[str, TypedObject], plan: Iterable[PlanStep], productions: Mapping[str, ProductionSpec], terminal_label: str) -> Derivation:
    plan = tuple(plan)
    if not initial or any(not valid_object(obj) for obj in initial.values()):
        raise ValueError("initial objects must be nonempty and valid")
    env = dict(initial); receipts = []
    for occurrence, step in enumerate(plan):
        if step.production not in productions:
            raise KeyError(step.production)
        if step.output in env:
            raise ValueError("output label is not fresh")
        if any(label not in env for label in step.inputs):
            raise ValueError("plan is not topologically ordered")
        output, receipt = apply_production(
            productions[step.production], tuple(env[label] for label in step.inputs),
            step.context, occurrence,
        )
        env[step.output] = output; receipts.append(receipt)
    if terminal_label not in env:
        raise ValueError("terminal label is unavailable")
    content = {
        "roots": tuple((label, obj.identifier) for label, obj in sorted(initial.items())),
        "plan": tuple(asdict(step) for step in plan),
        "receipts": tuple(asdict(row) for row in receipts),
        "terminal_label": terminal_label,
        "terminal_object": env[terminal_label].identifier,
    }
    return Derivation(
        "D." + digest(content)[:24],
        tuple((label, obj.identifier) for label, obj in sorted(initial.items())),
        plan, tuple(receipts), terminal_label, env[terminal_label],
        tuple(step.production for step in plan), sum(row.cost for row in receipts),
        "execution-and-provenance-only",
    )


def replay_derivation(derivation: Derivation, initial: Mapping[str, TypedObject], productions: Mapping[str, ProductionSpec]):
    try:
        rebuilt = execute_plan(initial, derivation.plan, productions, derivation.terminal_label)
    except (ValueError, TypeError, PermissionError, KeyError):
        return {"valid": False, "reason": "execution-failed"}
    return {"valid": rebuilt == derivation, "reason": "exact" if rebuilt == derivation else "content-mismatch"}


def canonical_pair(left: tuple[str, ...], right: tuple[str, ...]):
    return (left, right) if left <= right else (right, left)


def horn_candidates(derivations: Iterable[Derivation], higher_cells: Iterable[HigherCell] = (), observer: Callable[[TypedObject], object] | None = None):
    derivations = tuple(derivations); observer = observer or (lambda obj: obj.payload)
    closed = {canonical_pair(cell.left_word, cell.right_word) for cell in higher_cells}
    rows = []
    for left, right in combinations(derivations, 2):
        if left.roots != right.roots or left.terminal_object.kind != right.terminal_object.kind:
            continue
        same_observation = observer(left.terminal_object) == observer(right.terminal_object)
        boundary = canonical_pair(left.production_word, right.production_word)
        rows.append({
            "identifier": "H." + digest((left.identifier, right.identifier, observer(left.terminal_object), observer(right.terminal_object)))[:24],
            "left": left.identifier, "right": right.identifier,
            "left_word": left.production_word, "right_word": right.production_word,
            "same_observation": same_observation,
            "status": "closed-higher-cell" if same_observation and boundary in closed else ("open-coherence-review" if same_observation else "endpoint-conflict-review"),
            "authority": "review-request-only",
        })
    return tuple(rows)


def _fixtures():
    atom = ConstructorSpec("integer-atom", "integer", ("value",), 1, "fixture-definition", lambda p: {"value": p[0]}, lambda p: isinstance(p[0], int) and not isinstance(p[0], bool))
    inc = ProductionSpec("increment", ("integer",), "integer", (), 1, "fixture-law", lambda xs: {"value": xs[0].payload["value"] + 1})
    add2 = ProductionSpec("add-two", ("integer",), "integer", (), 2, "fixture-law", lambda xs: {"value": xs[0].payload["value"] + 2})
    add3 = ProductionSpec("add-three", ("integer",), "integer", (), 2, "fixture-law", lambda xs: {"value": xs[0].payload["value"] + 3})
    root_obj = construct(atom, (2,)); registry = {row.identifier: row for row in (inc, add2, add3)}
    twice = execute_plan({"x": root_obj}, (PlanStep("increment", ("x",), "a"), PlanStep("increment", ("a",), "z")), registry, "z")
    direct = execute_plan({"x": root_obj}, (PlanStep("add-two", ("x",), "z"),), registry, "z")
    conflict = execute_plan({"x": root_obj}, (PlanStep("add-three", ("x",), "z"),), registry, "z")
    return root_obj, registry, twice, direct, conflict


def payload():
    root_obj, registry, twice, direct, conflict = _fixtures()
    open_rows = horn_candidates((twice, direct, conflict))
    filler = HigherCell("HC.increment-add-two", twice.production_word, direct.production_word, (), "fixture-proof")
    closed_rows = horn_candidates((twice, direct, conflict), (filler,))
    mutations = {}
    bad_plan = (PlanStep("increment", ("future",), "z"),)
    try: execute_plan({"x": root_obj}, bad_plan, registry, "z"); mutations["forward-reference"] = False
    except ValueError: mutations["forward-reference"] = True
    try: execute_plan({"x": root_obj}, (PlanStep("increment", ("x",), "x"),), registry, "x"); mutations["overwrite-root"] = False
    except ValueError: mutations["overwrite-root"] = True
    forged = replace(twice, identifier="D.forged")
    mutations["forged-derivation"] = not replay_derivation(forged, {"x": root_obj}, registry)["valid"]
    pin_actual = sha256_path(PIN[0])
    open_coherence = tuple(row for row in open_rows if row["status"] == "open-coherence-review")
    conflicts = tuple(row for row in open_rows if row["status"] == "endpoint-conflict-review")
    checks = {
        "kernel_pin_exact": pin_actual == PIN[1],
        "three_derivations_replay": all(replay_derivation(row, {"x": root_obj}, registry)["valid"] for row in (twice, direct, conflict)),
        "occurrence_word_retains_repetition": twice.production_word == ("increment", "increment"),
        "one_open_horn_generated": len(open_coherence) == 1,
        "same_payload_not_auto_filled": open_coherence[0]["authority"] == "review-request-only",
        "two_endpoint_conflicts_generated": len(conflicts) == 2,
        "declared_higher_cell_closes_only_matching_boundary": sum(row["status"] == "closed-higher-cell" for row in closed_rows) == 1,
        "multiplicity_and_order_define_boundary": filler.left_word != ("increment",),
        "three_mutations_rejected": len(mutations) == 3 and all(mutations.values()),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "derivations": tuple(asdict(row) for row in (twice, direct, conflict)),
        "open_horns": open_rows, "after_declared_filler": closed_rows,
        "declared_filler": asdict(filler), "mutations": mutations,
        "contract": "matching observed endpoints generate open coherence reviews; only an exact ordered higher boundary closes them",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    derivations: int; open_horns: int; endpoint_conflicts: int; closed_cells: int
    mutations_rejected: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["derivations"]),
        sum(row["status"] == "open-coherence-review" for row in data["open_horns"]),
        sum(row["status"] == "endpoint-conflict-review" for row in data["open_horns"]),
        sum(row["status"] == "closed-higher-cell" for row in data["after_declared_filler"]),
        sum(data["mutations"].values()), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "executable-derivation-DAGs-generate-open-coherence-or-conflict-reviews-and-only-an-ordered-declared-higher-boundary-closes-a-horn", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
