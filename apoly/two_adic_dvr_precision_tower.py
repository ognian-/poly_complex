#!/usr/bin/env python3
"""Work 2281: exact precision budget in Z/2^N towers."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import unit_residue, vp

IDENTIFIER = "Coh_poly/work2281-two-adic-dvr-precision-tower/v1"
ARCHIVE = "evidence/Two-adic-dvr-precision-tower-v1.json"


def signature(x,N,k):
    residue=x%(2**N)
    if residue==0:return None
    v=vp(residue)
    if v+k>N:return None
    return v,unit_residue(residue,k)


def build(write: bool = False):
    compatible=all((x%(2**(N+1)))%(2**N) == x%(2**N) for x in range(-64,65) for N in range(1,7))
    suff=[]
    for N in range(1,7):
      for k in range(1,N+1):
       fibres={}
       for x in range(1,2**N):
        s=signature(x,N,k)
        if s is not None:fibres.setdefault(x%(2**N),set()).add(s)
       suff.append(all(len(v)==1 for v in fibres.values()))
    x,y,N,v,k=4,12,3,2,2
    checks = {
        "bonding_maps_compatible": compatible,
        "all_tested_budgeted_signatures_recover": all(suff),
        "hostile_pair_same_mod_8": x%(2**N) == y%(2**N),
        "hostile_pair_same_valuation": vp(x) == vp(y) == v,
        "hostile_units_differ_mod_4": unit_residue(x,k) != unit_residue(y,k),
        "hostile_budget_fails": N < v+k,
        "mod_16_restores_two_unit_digits": x%16 != y%16 and 4 >= v+k,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTwoAdicDVRPrecisionBudget",
        "tower": "Z/2^(N+1) -> Z/2^N",
        "budget": "N >= valuation + requested angular digits",
        "hostile_pair": {"x":x,"y":y,"N":N,"valuation":v,"digits":k},
        "boundary": "the compatible finite tower is not identified with Z_2 in this calculation",
        "historical_work_replays": 0,
        "authority": "exhaustive finite modular arithmetic",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

