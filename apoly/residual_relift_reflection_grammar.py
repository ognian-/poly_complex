"""Prospectively frozen grammar for Works 2588--2592.

This file contains types, features, and heldout questions only.  It contains
no route count, native verdict, or promotion field.
"""
from __future__ import annotations

from dataclasses import dataclass, replace


OPERATIONS = (
    "OccurrenceFold",
    "LabelSecondJet",
    "EquivariantRelift",
    "MetricResidual",
    "GradedLoss",
    "ForgetSidecars",
)


@dataclass(frozen=True)
class State:
    stage: str = "occurrence"
    folded: bool = False
    jet: bool = False
    relifted: bool = False
    metric: bool = False
    graded: bool = False
    mass_units: bool = True
    live_sidecars: tuple[str, ...] = ()
    residual_ledger: tuple[str, ...] = ()

    def add(self, *sidecars):
        return replace(
            self,
            live_sidecars=tuple(sorted(set(self.live_sidecars) | set(sidecars))),
        )


INITIAL = State()


def apply(operation: str, state: State) -> State | None:
    if operation == "OccurrenceFold":
        if state.stage != "occurrence" or state.folded:
            return None
        return replace(
            state.add("occurrence-kernel", "inverse-mass-metric"),
            stage="label", folded=True,
        )
    if operation == "LabelSecondJet":
        if state.stage != "label" or state.jet:
            return None
        return replace(
            state.add("label-Hessian", "label-metric-response"), jet=True,
        )
    if operation == "EquivariantRelift":
        if state.stage != "label" or not state.folded or state.relifted:
            return None
        if not state.mass_units:
            return None
        return replace(
            state.add("relift-choice-fibre", "metric-adjoint"),
            stage="occurrence-realization", relifted=True,
        )
    if operation == "MetricResidual":
        if state.stage != "occurrence-realization" or not state.jet or state.metric:
            return None
        return replace(
            state.add("fibre-projector", "static-metric-debt"),
            stage="analyzed", metric=True,
        )
    if operation == "GradedLoss":
        if not state.folded or state.graded:
            return None
        return replace(state.add("graded-occurrence-loss"), graded=True)
    if operation == "ForgetSidecars":
        if not state.live_sidecars:
            return None
        return replace(
            state,
            live_sidecars=(),
            residual_ledger=tuple(sorted(
                set(state.residual_ledger) | set(state.live_sidecars)
            )),
        )
    raise KeyError(operation)


HELDOUTS = (
    {
        "id": "RH1-occurrence-jet-decomposition",
        "goal": {"stage": "analyzed", "graded": True, "metric": True},
        "required": (
            "OccurrenceFold", "LabelSecondJet", "EquivariantRelift",
            "MetricResidual", "GradedLoss",
        ),
        "question": "does a five-operation route expose a native residual formula invisible to every one-step query?",
        "withheld_receiver": "an arbitrary smooth label map with inverse-mass occurrence relift",
    },
    {
        "id": "RH2-ledger-retention",
        "goal": {
            "stage": "analyzed", "graded": True, "metric": True,
            "live_sidecars": (), "ledger_contains": (
                "occurrence-kernel", "label-Hessian", "relift-choice-fibre",
                "static-metric-debt", "graded-occurrence-loss",
            ),
        },
        "required": OPERATIONS,
        "question": "can a final forget retain every cross-lane sidecar in a residual ledger?",
        "withheld_receiver": "typed ledger semantics",
    },
    {
        "id": "RH3-relift-without-fold",
        "goal": {"stage": "occurrence-realization", "relifted": True},
        "required": ("EquivariantRelift",),
        "forbidden": ("OccurrenceFold",),
        "question": "can a relift arise without a quotient and its block-mass data?",
        "withheld_receiver": "",
    },
    {
        "id": "RH4-response-without-jet",
        "goal": {"stage": "analyzed", "metric": True},
        "required": ("MetricResidual",),
        "forbidden": ("LabelSecondJet",),
        "question": "can nonlinear metric response arise without derivative data?",
        "withheld_receiver": "",
    },
)


FROZEN_CASES = (
    {
        "id": "graded-loss", "residual_order": 1, "cross_lane": 3,
        "native_receiver": 1, "known_obstruction": 0,
        "withheld_receipt": "evidence/Graded-occurrence-loss-theorem-v1.json",
    },
    {
        "id": "relift-fibre", "residual_order": 1, "cross_lane": 4,
        "native_receiver": 1, "known_obstruction": 1,
        "withheld_receipt": "evidence/Guarded-relift-fibre-theorem-v1.json",
    },
    {
        "id": "second-jet", "residual_order": 2, "cross_lane": 4,
        "native_receiver": 1, "known_obstruction": 0,
        "withheld_receipt": "evidence/Nonlinear-second-jet-descent-theorem-v1.json",
    },
    {
        "id": "root-star", "residual_order": 1, "cross_lane": 3,
        "native_receiver": 1, "known_obstruction": 0,
        "withheld_receipt": "evidence/Cone-cycle-n14-absolute-homotopy-theorem-v1.json",
    },
    {
        "id": "work2-naturality", "residual_order": 3, "cross_lane": 2,
        "native_receiver": 1, "known_obstruction": 1,
        "withheld_receipt": "evidence/Work2-native-naturality-obstruction-theorem-v1.json",
    },
    {
        "id": "solid-perfectoid", "residual_order": 2, "cross_lane": 4,
        "native_receiver": 1, "known_obstruction": 0,
        "withheld_receipt": "evidence/Completed-solid-perfectoid-measure-theorem-v1.json",
    },
    {
        "id": "kahler-redundancy", "residual_order": 2, "cross_lane": 4,
        "native_receiver": 1, "known_obstruction": 1,
        "withheld_receipt": "evidence/Kahler-balanced-redundancy-theorem-v1.json",
    },
    {
        "id": "occurrence-jet-composite", "residual_order": 2, "cross_lane": 5,
        "native_receiver": 0, "known_obstruction": 0,
        "withheld_receipt": "",
    },
)


def state_dict(state: State):
    return {
        "stage": state.stage,
        "folded": state.folded,
        "jet": state.jet,
        "relifted": state.relifted,
        "metric": state.metric,
        "graded": state.graded,
        "mass_units": state.mass_units,
        "live_sidecars": state.live_sidecars,
        "residual_ledger": state.residual_ledger,
    }


def matches(heldout, route, state):
    if not set(heldout["required"]).issubset(route):
        return False
    if set(heldout.get("forbidden", ())) & set(route):
        return False
    goal = heldout["goal"]
    for key, value in goal.items():
        if key == "ledger_contains":
            if not set(value).issubset(state.residual_ledger):
                return False
        elif getattr(state, key) != value:
            return False
    return True
