"""Frozen typed composition grammar for Works 2522--2525.

The five operations are deliberately small state transitions.  Search may
compose them, but only native evidence can interpret a resulting route.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

OPERATIONS = (
    "RelativeTrim",
    "FittingSupport",
    "CoefficientBaseChange",
    "OccurrenceFold",
    "SidecarForgetResidual",
)


@dataclass(frozen=True)
class State:
    scope: str = "absolute"
    ring: str = "R"
    address: str = "occurrence"
    observer: str = "presentation"
    live_sidecars: tuple[str, ...] = ()
    residual_ledger: tuple[str, ...] = ()

    def with_sidecars(self, *names):
        return replace(self, live_sidecars=tuple(sorted(set(self.live_sidecars) | set(names))))

    def core(self):
        return self.scope, self.ring, self.address, self.observer


INITIAL = State()


def apply(operation: str, state: State) -> State | None:
    if operation == "RelativeTrim":
        if state.scope != "absolute" or state.observer != "presentation":
            return None
        return replace(state.with_sidecars("attachment-map"), scope="relative")
    if operation == "OccurrenceFold":
        if state.address != "occurrence" or state.observer != "presentation":
            return None
        return replace(state.with_sidecars("occurrence-kernel", "metric-variance"), address="label")
    if operation == "CoefficientBaseChange":
        if state.ring != "R":
            return None
        if state.observer == "presentation":
            return replace(state.with_sidecars("Tor-amplitude"), ring="S")
        return replace(state.with_sidecars("support-only-base-change"), ring="S")
    if operation == "FittingSupport":
        if state.observer != "presentation":
            return None
        return replace(state.with_sidecars("Fitting-nonclassifier"), observer="support")
    if operation == "SidecarForgetResidual":
        if not state.live_sidecars:
            return None
        return replace(state, live_sidecars=(), residual_ledger=tuple(sorted(
            set(state.residual_ledger) | set(state.live_sidecars))))
    raise KeyError(operation)


HELDOUTS = (
    {
        "id": "H1-composite-core",
        "goal_core": ("relative", "S", "label", "support"),
        "required_operations": ("RelativeTrim", "OccurrenceFold", "CoefficientBaseChange", "FittingSupport"),
        "question": "can the target be reached only after genuine higher composition?",
        "native_receivers_withheld": ("derived Fitting base change", "ETP occurrence fold"),
    },
    {
        "id": "H2-derived-before-support",
        "goal_core": ("relative", "S", "label", "support"),
        "required_operations": ("RelativeTrim", "OccurrenceFold", "CoefficientBaseChange", "FittingSupport"),
        "required_anywhere": ("Tor-amplitude",),
        "question": "which routes preserve derived information before taking support?",
        "native_receivers_withheld": ("derived presentation theorem",),
    },
    {
        "id": "H3-support-before-base",
        "goal_core": ("relative", "S", "label", "support"),
        "required_operations": ("RelativeTrim", "OccurrenceFold", "FittingSupport", "CoefficientBaseChange"),
        "required_anywhere": ("support-only-base-change",),
        "question": "does the commuting Fitting square retain a residual for discarded derived data?",
        "native_receivers_withheld": ("Fitting base-change law",),
    },
    {
        "id": "H4-forget-last",
        "goal_core": ("relative", "S", "label", "support"),
        "required_operations": OPERATIONS,
        "required_forgotten": ("attachment-map", "occurrence-kernel", "metric-variance", "Tor-amplitude", "Fitting-nonclassifier"),
        "required_live": (),
        "question": "can forgetting be represented without deleting the residual ledger?",
        "native_receivers_withheld": ("all current campaign lanes",),
    },
    {
        "id": "H5-absolute-recovery-hostile",
        "goal_core": ("absolute", "S", "label", "support"),
        "required_operations": ("RelativeTrim", "OccurrenceFold", "CoefficientBaseChange", "FittingSupport"),
        "question": "can relative trim recover an attaching map without a relift adapter?",
        "native_receivers_withheld": (),
    },
    {
        "id": "H6-occurrence-recovery-hostile",
        "goal_core": ("relative", "S", "occurrence", "support"),
        "required_operations": ("RelativeTrim", "OccurrenceFold", "CoefficientBaseChange", "FittingSupport"),
        "question": "can a label fold recover occurrence addresses without a relift adapter?",
        "native_receivers_withheld": (),
    },
)


def state_dict(state: State):
    return {
        "scope": state.scope, "ring": state.ring, "address": state.address,
        "observer": state.observer, "live_sidecars": state.live_sidecars,
        "residual_ledger": state.residual_ledger,
    }


def matches(heldout, route, state):
    if state.core() != tuple(heldout["goal_core"]):
        return False
    if not set(heldout["required_operations"]).issubset(route):
        return False
    anywhere = set(state.live_sidecars) | set(state.residual_ledger)
    if not set(heldout.get("required_anywhere", ())).issubset(anywhere):
        return False
    if not set(heldout.get("required_forgotten", ())).issubset(state.residual_ledger):
        return False
    if "required_live" in heldout and tuple(heldout["required_live"]) != state.live_sidecars:
        return False
    return True
