#!/usr/bin/env python3
"""Work 2286: finite-stage Cech relative fibres and compatible bonding maps."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import rank_q

IDENTIFIER = "Coh_poly/work2286-pro-cech-relative-fibre/v1"
ARCHIVE = "evidence/Pro-Cech-relative-fibre-v1.json"


def matrices(n):
    m=2**n; U=tuple((x,s) for x in range(m) for s in range(2)); pairs=tuple((x,a,b) for x in range(m) for a in range(2) for b in range(2))
    aug=[[1 if u[0]==x else 0 for u in U] for x in range(m)]
    d1=[]
    for u in U:
        row=[]
        for x,a,b in pairs:
            row.append((1 if u==(x,b) else 0)-(1 if u==(x,a) else 0))
        d1.append(row)
    return U,pairs,aug,d1


def mm(a,b): return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def build(write: bool = False):
    rows=[]
    for n in range(1,5):
        U,pairs,aug,d1=matrices(n)
        zero=mm(aug,d1)
        rows.append((n,len(U),len(pairs),rank_q(aug),rank_q(d1),all(not x for row in zero for x in row)))
    checks = {
        "four_finite_Cech_relative_fibres": len(rows)==4,
        "augmentation_surjective_every_stage": all(rank_aug==2**n for n,_,_,rank_aug,_,_ in rows),
        "boundary_image_equals_augmentation_kernel_dimension": all(rank_d1==lenU-rank_aug for _n,lenU,_p,rank_aug,rank_d1,_ in rows),
        "augmentation_boundary_zero": all(zero for *_,zero in rows),
        "finite_relative_H0_vanishes": all(lenU-rank_aug-rank_d1==0 for _n,lenU,_p,rank_aug,rank_d1,_ in rows),
        "dimensions_double_with_stage": all(rows[i+1][1]==2*rows[i][1] for i in range(3)),
        "infinite_derived_limit_not_computed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTowerCechRelativeFibreAcyclicity",
        "rows": rows,
        "complex": "Q[U x_X U] -> Q[U] -> Q[X]",
        "result": "image(d1)=kernel(augmentation) at every tested finite stage",
        "boundary": "stagewise finite acyclicity is not completed-solid v-hyperdescent and no infinite derived limit is computed",
        "next_comparison": "derive a bonding-compatible totalization/fibre map in the sourced coefficient category",
        "historical_work_replays": 0,
        "authority": "exact rational matrix ranks at four finite stages",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

