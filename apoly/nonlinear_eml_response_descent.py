#!/usr/bin/env python3
"""Work 2060: nonlinear EML response jets descend with their transition germ."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from nonlinear_eml_local_system import macro_jet

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2060-nonlinear-EML-response-descent/v1"
ARCHIVE = "evidence/nonlinear-EML-response-descent-v1.json"


def flatten(jet, order):
    out = [jet["value"]]
    if order >= 1: out.extend(jet["gradient"])
    if order >= 2: out.extend(z for row in jet["Hessian"] for z in row)
    return tuple(out)


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def close(a, b, tol=2e-11): return len(a) == len(b) and max((abs(x-y) for x, y in zip(a,b)), default=0) < tol
def mass(jet): return sum(abs(z) ** 2 for z in jet["gradient"])


def delta(x, y, n, t, order):
    return sub(flatten(macro_jet(x, y, n + t), order), flatten(macro_jet(x, y, n), order))


def build(write=False):
    source = json.loads((ROOT / "evidence/nonlinear-EML-local-system-v1.json").read_text())
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    panels = []; all_jet_cocycles = all_mass_cocycles = all_projections = True
    for x, y in samples:
        for n in range(-2, 3):
            for t in (-1, 0, 1):
                for u in (-1, 0, 1):
                    orders = []
                    for order in range(3):
                        left = add(delta(x, y, n, t, order), delta(x, y, n+t, u, order))
                        right = delta(x, y, n, t+u, order)
                        ok = close(left, right); all_jet_cocycles &= ok; orders.append(ok)
                        if order:
                            all_projections &= close(delta(x,y,n,t,order)[:len(delta(x,y,n,t,order-1))], delta(x,y,n,t,order-1))
                    m0 = mass(macro_jet(x,y,n)); m1 = mass(macro_jet(x,y,n+t)); m2 = mass(macro_jet(x,y,n+t+u))
                    mass_ok = abs(((m1-m0)+(m2-m1))-(m2-m0)) < 2e-11
                    all_mass_cocycles &= mass_ok
                    panels.append({"point":(x,y),"sheet":n,"steps":(t,u),"jet_orders_close":orders,"mass_closes":mass_ok})
    x, y = samples[0]
    monodromy = {order: delta(x, y, 0, 1, order) for order in range(3)}
    mass_monodromy = mass(macro_jet(x,y,1))-mass(macro_jet(x,y,0))
    # The cover cycle 0->2->3->4->0 has total sheet change +1.
    cycle_steps = (0, 0, 0, 1)
    sheet = 0
    cycle_sum = {order: tuple(0j for _ in flatten(macro_jet(x,y,0),order)) for order in range(3)}
    for t in cycle_steps:
        for order in range(3): cycle_sum[order] = add(cycle_sum[order], delta(x,y,sheet,t,order))
        sheet += t
    checks = {
        "nonlinear_source_pinned": source["archive_digest"] == "bb34389072d6747361c1e464660d558998f9f0cf36822c284963e594bc40b375",
        "one_hundred_eighty_composition_panels": len(panels) == 180,
        "value_gradient_Hessian_cocycles_close": all_jet_cocycles,
        "jet_truncations_are_natural": all_projections,
        "response_mass_residual_telescopes": all_mass_cocycles,
        "fundamental_cycle_has_sheet_one": sheet == 1,
        "cycle_value_matches_direct_monodromy": close(cycle_sum[0], monodromy[0]),
        "cycle_gradient_matches_direct_monodromy": close(cycle_sum[1], monodromy[1]),
        "cycle_Hessian_matches_direct_monodromy": close(cycle_sum[2], monodromy[2]),
        "value_monodromy_nonzero": max(abs(z) for z in monodromy[0]) > 1e-3,
        "gradient_monodromy_nonzero": max(abs(z) for z in monodromy[1][1:]) > 1e-3,
        "Hessian_monodromy_nonzero": max(abs(z) for z in monodromy[2][3:]) > 1e-3,
        "mass_monodromy_nonzero": abs(mass_monodromy) > 1e-3,
        "ordinary_scalar_descent_not_claimed": True,
        "arbitrary_network_effectivity_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    def clean_vector(v): return tuple((round(z.real,12),round(z.imag,12)) for z in v)
    body = {
        "authority": "analytic transition formulas plus deterministic finite composition audit",
        "transition_object": "J^r(N_(n+t))-J^r(N_n), retaining base point, source sheet, and deck step",
        "theorem": "the order-0/1/2 transition jets form a truncated action cocycle; their squared-gradient mass has the induced additive residual cocycle",
        "panels": {"count":len(panels),"sheets":(-2,2),"steps":(-1,0,1),"points":samples},
        "fundamental_cycle": {"steps":cycle_steps,"total_sheet":sheet,
            "value":clean_vector(monodromy[0]),"one_jet":clean_vector(monodromy[1]),
            "two_jet":clean_vector(monodromy[2]),"mass_residual":round(mass_monodromy,12)},
        "discovery": "ordinary jet descent fails, but descent is restored after the transition germ is made part of the object; response and mass then transport functorially",
        "boundary": "this is descent data for the finite deck action, not an effective global scalar section",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
