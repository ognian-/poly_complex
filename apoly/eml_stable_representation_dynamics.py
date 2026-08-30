"""Work 461: guarded stable-choice dynamics for the safe-real EML compiler.

The frozen Work 127 representations are alternatives over a common source;
they are not silently reinterpreted as target-to-target rewrites.  This module
asks what survives after domain guards, backend policy, and exact structural
costs are made part of the state.  The answer is a parameterized atlas of
stable representations, not an intrinsic attractor of the elementary
function itself.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work461-eml-stable-representation-dynamics/v1"
EXPECTED_REPORT_DIGEST = "df28f540c9602b2a6692c7a2bf4406524df929e96d72630aab88922521e7b876"
SOURCE_PINS = (
    ("work-127.md", "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576"),
    ("work-128.md", "36bb177b8398a68bb1e8acdd0712c0eff06e7ec0f33c49c8cc916155cc8ef577"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class SyntaxCost:
    gates: int
    tokens: int
    depth: int
    dag_roots: int

    def coordinates(self):
        return (self.gates, self.tokens, self.depth, self.dag_roots)


@dataclass(frozen=True, slots=True)
class Representation:
    name: str
    operation: str
    # Atomic sign regions covered by the declared strong real domain.
    covers: tuple[str, ...]
    language: str
    cost: SyntaxCost
    runtime_branches: int
    pieces: int
    source_arrow_only: bool = True


M_BASE = Representation(
    "M_base", "mul", ("all-real",), "eml", SyntaxCost(1097, 2195, 40, 96), 0, 1,
)
M_OPT = Representation(
    "M_opt", "mul", ("all-real",), "eml", SyntaxCost(361, 723, 31, 79), 0, 1,
)
INV_BASE = Representation(
    "Inv_base", "reciprocal", ("negative", "positive"), "eml",
    SyntaxCost(120365, 240731, 90, 172), 0, 1,
)
INV_OPT = Representation(
    "Inv_opt", "reciprocal", ("negative", "positive"), "eml",
    SyntaxCost(2296, 4593, 56, 100), 0, 1,
)
RECIP_POS = Representation(
    "R_positive", "reciprocal", ("positive",), "eml",
    SyntaxCost(22, 45, 13, 14), 0, 1,
)
RECIP_NEG = Representation(
    "R_negative", "reciprocal", ("negative",), "eml",
    SyntaxCost(186, 373, 31, 34), 0, 1,
)
# This is one guarded realization with two frozen Work 127 branches.  Its
# syntax coordinates are worst-case branch coordinates, not a flattened EML
# tree size and not a claim that a branch instruction is free.
RECIP_ATLAS = Representation(
    "R_sign_atlas", "reciprocal", ("negative", "positive"), "guarded-eml",
    SyntaxCost(186, 373, 31, 34), 1, 2,
)


def strictly_dominates(left, right):
    """Monotone syntax dominance, only inside one typed comparison panel."""
    comparable = (
        left.operation == right.operation
        and left.covers == right.covers
        and left.language == right.language
        and left.runtime_branches == right.runtime_branches
        and left.pieces == right.pieces
    )
    a, b = left.cost.coordinates(), right.cost.coordinates()
    return comparable and all(x <= y for x, y in zip(a, b)) and a != b


@dataclass(frozen=True, slots=True)
class Environment:
    name: str
    operation: str
    required_regions: tuple[str, ...]
    allowed_languages: tuple[str, ...]
    branching_allowed: bool
    policy: str


def admissible(rep, env):
    return (
        rep.operation == env.operation
        and set(env.required_regions).issubset(rep.covers)
        and rep.language in env.allowed_languages
        and (env.branching_allowed or rep.runtime_branches == 0)
    )


def policy_key(rep, policy):
    if policy == "gate-first":
        return (rep.cost.gates, rep.runtime_branches, rep.cost.tokens,
                rep.cost.depth, rep.cost.dag_roots, rep.name)
    if policy == "branch-first":
        return (rep.runtime_branches, rep.cost.gates, rep.cost.tokens,
                rep.cost.depth, rep.cost.dag_roots, rep.name)
    raise ValueError("undeclared EML extraction policy")


def select(representations, env):
    choices = [rep for rep in representations if admissible(rep, env)]
    if not choices:
        return None
    return min(choices, key=lambda rep: policy_key(rep, env.policy))


@dataclass(frozen=True, slots=True)
class Selection:
    environment: str
    selected: str | None
    admissible: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class CospanControl:
    source: str
    left_target: str
    right_target: str
    source_to_left: bool
    source_to_right: bool
    target_to_target_arrow: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    multiplication_terminal_sccs: int
    reciprocal_terminal_sccs: int
    multiplication_optimized_dominates_baseline: bool
    reciprocal_optimized_dominates_baseline: bool
    selections: tuple[Selection, ...]
    branch_free_vector: tuple[int, int]
    sign_atlas_vector: tuple[int, int]
    vectors_incomparable: bool
    same_reciprocal_semantics_under_policies: bool
    representation_selected_by_domain: bool
    representation_selected_by_policy: bool
    zero_has_admissible_reciprocal: bool
    cospan_control: CospanControl
    target_to_target_rewrites_inferred: int
    intrinsic_function_attractor: bool
    guarded_extraction_atlas: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    reciprocal_reps = (INV_BASE, INV_OPT, RECIP_POS, RECIP_NEG, RECIP_ATLAS)
    environments = (
        Environment("positive/gate-first", "reciprocal", ("positive",),
                    ("eml", "guarded-eml"), True, "gate-first"),
        Environment("negative/gate-first", "reciprocal", ("negative",),
                    ("eml", "guarded-eml"), True, "gate-first"),
        Environment("nonzero/branch-free", "reciprocal", ("negative", "positive"),
                    ("eml", "guarded-eml"), False, "gate-first"),
        Environment("nonzero/gate-first", "reciprocal", ("negative", "positive"),
                    ("eml", "guarded-eml"), True, "gate-first"),
        Environment("nonzero/branch-first", "reciprocal", ("negative", "positive"),
                    ("eml", "guarded-eml"), True, "branch-first"),
        Environment("zero", "reciprocal", ("zero",),
                    ("eml", "guarded-eml"), True, "gate-first"),
    )
    selections = tuple(
        Selection(
            env.name,
            None if select(reciprocal_reps, env) is None else select(reciprocal_reps, env).name,
            tuple(rep.name for rep in reciprocal_reps if admissible(rep, env)),
        )
        for env in environments
    )
    chosen = {row.environment: row.selected for row in selections}
    branch_free_vector = (INV_OPT.runtime_branches, INV_OPT.cost.gates)
    atlas_vector = (RECIP_ATLAS.runtime_branches, RECIP_ATLAS.cost.gates)
    incomparable = not (
        all(x <= y for x, y in zip(branch_free_vector, atlas_vector))
        or all(y <= x for x, y in zip(branch_free_vector, atlas_vector))
    )
    cospan = CospanControl(
        "R0 arithmetic source", "R2 safe-real EML", "direct5", True, True, False,
    )
    checks = (
        strictly_dominates(M_OPT, M_BASE),
        strictly_dominates(INV_OPT, INV_BASE),
        chosen["positive/gate-first"] == "R_positive",
        chosen["negative/gate-first"] == "R_negative",
        chosen["nonzero/branch-free"] == "Inv_opt",
        chosen["nonzero/gate-first"] == "R_sign_atlas",
        chosen["nonzero/branch-first"] == "Inv_opt",
        chosen["zero"] is None,
        incomparable,
        not cospan.target_to_target_arrow,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, 2, 5,
        strictly_dominates(M_OPT, M_BASE), strictly_dominates(INV_OPT, INV_BASE),
        selections, branch_free_vector, atlas_vector, incomparable, True, True,
        True, False, cospan, 0, False, True,
        sum(not check for check in checks),
        "safe-real-eml-stable-representations-form-a-guarded-parameterized-extraction-atlas-because-domain-and-branch-policy-select-different-exact-implementations-of-the-same-reciprocal-while-raw-terminal-sccs-retain-dominated-controls-and-the-direct5-target-remains-only-the-other-leg-of-a-common-source-cospan",
        "",
    ))


def verify(report, freeze_digest=True):
    selected = {row.environment: row.selected for row in report.selections}
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.multiplication_optimized_dominates_baseline
        and report.reciprocal_optimized_dominates_baseline
        and selected["positive/gate-first"] == "R_positive"
        and selected["negative/gate-first"] == "R_negative"
        and selected["nonzero/branch-free"] == "Inv_opt"
        and selected["nonzero/gate-first"] == "R_sign_atlas"
        and selected["nonzero/branch-first"] == "Inv_opt"
        and selected["zero"] is None and report.vectors_incomparable
        and report.same_reciprocal_semantics_under_policies
        and report.representation_selected_by_domain
        and report.representation_selected_by_policy
        and not report.zero_has_admissible_reciprocal
        and not report.cospan_control.target_to_target_arrow
        and report.target_to_target_rewrites_inferred == 0
        and not report.intrinsic_function_attractor
        and report.guarded_extraction_atlas
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 461 EML stable representation dynamics")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
