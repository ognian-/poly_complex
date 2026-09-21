#!/usr/bin/env python3
"""Independent exact checks for the two triggered Theory224 halo attacks."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_boundary import carrier_payload, transition_payload
from theory224_common import ROOT, finalize_panel, seal, write_json


def sage_check():
    carriers = [carrier_payload(n) for n in (3, 4)]
    transition = transition_payload(3)
    source = f'''import json
from sage.all import QQ, ZZ, matrix, identity_matrix, block_matrix, vector, gcd

carriers={carriers!r}
transition={transition!r}
x=QQ(4)

def gram(packet):
    return matrix(QQ,[[x**e for e in row] for row in packet["gram_exponents"]])

G3,G4=map(gram,carriers)
ns,nt=len(transition["source"]),len(transition["target"])
slot_rows=[]; delta_left=[]; delta_right=[]
for item in transition["slots"]:
    U=matrix(QQ,nt,ns,sparse=True); N=matrix(QQ,ns,nt,sparse=True)
    for row,column in item["cup"]: U[row,column]=1
    for row,column,loops in item["cap"]: N[row,column]=x**loops
    A=G3.inverse()*U.transpose()*G4
    D=A-N
    Ndag=G4.inverse()*N.transpose()*G3
    left=A*U-N*Ndag
    right=-U*A+Ndag*N
    delta_left.append(left); delta_right.append(right)
    slot_rows.append({{
      "slot":int(item["slot"]), "D_rank":int(D.rank()),
      "block_ranks":[int(left.rank()),int(right.rank())],
      "block_traces":[str(left.trace()),str(right.trace())],
      "left_scalar":bool(left.is_scalar()), "right_scalar":bool(right.is_scalar()),
      "adjoint_identity":bool(G3*A==U.transpose()*G4),
    }})
sum_left=sum(delta_left[1:],delta_left[0]); sum_right=sum(delta_right[1:],delta_right[0])

# B2/I2(4) source order complex.
I4=identity_matrix(ZZ,4); one=matrix(ZZ,1,4,[1,1,1,1]); zero44=matrix(ZZ,4,4,0)
R=matrix(ZZ,4,4,[[0,0,0,1],[1,0,0,0],[0,1,0,0],[0,0,1,0]])
D1N=matrix(ZZ,6,9,0)
for i in range(4):
    D1N[0,i]=-1; D1N[1+i,i]=1
    D1N[1+i,4+i]=-1; D1N[5,4+i]=1
D1N[0,8]=-1; D1N[5,8]=1
D2N=matrix(ZZ,9,4,0)
for i in range(4): D2N[i,i]=1; D2N[4+i,i]=1; D2N[8,i]=-1
P0=block_matrix(ZZ,[[matrix(ZZ,1,1,[1]),None,None],[None,R**2,None],[None,None,matrix(ZZ,1,1,[1])]])
P1=block_matrix(ZZ,[[R**2,None,None],[None,R**2,None],[None,None,matrix(ZZ,1,1,[1])]])
P2=R**2

# Eight-cycle apartment: columns E_i,F_i; rows A_i,B_i.
D1S=matrix(ZZ,8,8,0)
for i in range(4):
    D1S[i,i]=-1; D1S[4+i,i]=1
    D1S[i,4+i]=-1; D1S[4+((i+1)%4),4+i]=1
Q0=block_matrix(ZZ,[[R,None],[None,R]]); Q1=Q0

F0=matrix(ZZ,[[1,2,0,0,0,0],[1,0,0,2,0,0],[1,2,0,0,0,0],
 [1,0,0,2,0,0],[0,0,2,0,0,1],[0,0,0,0,2,1],[0,0,2,0,0,1],[0,0,0,0,2,1]])
def edge(E=None,F=None):
    v=vector(ZZ,8)
    for i,c in (E or {{}}).items(): v[i]=c
    for i,c in (F or {{}}).items(): v[4+i]=c
    return v
pz=edge(E={{0:1,1:1,2:1,3:1}})
ps=[edge(E={{1:1,3:1}},F={{0:-1,2:-1}}),
    edge(E={{0:1,2:1}},F={{1:1,3:1}}),
    edge(E={{2:1,0:1}},F={{1:-1,3:-1}}),
    edge(E={{1:1,3:1}},F={{2:1,0:1}})]
F1=matrix(ZZ,8,9,0)
for i,p in enumerate(ps): F1.set_column(i,p); F1.set_column(4+i,pz-p)
F1.set_column(8,pz); F2=matrix(ZZ,0,4)
fixed=(Q0-identity_matrix(ZZ,8)).right_kernel().basis_matrix()
augmentations=[sum(row) for row in fixed.rows()]
augmentation_gcd=abs(gcd(augmentations))

print(json.dumps({{
 "kahler":{{"slots":slot_rows,
   "sum_block_ranks":[int(sum_left.rank()),int(sum_right.rank())],
   "sum_block_traces":[str(sum_left.trace()),str(sum_right.trace())],
   "sum_blocks_scalar":[bool(sum_left.is_scalar()),bool(sum_right.is_scalar())]}},
 "lie":{{"source_cells":[6,9,4],"target_cells":[8,8],
   "source_chain":bool(D1N*D2N==0),
   "source_action_chain":[bool(D1N*P1==P0*D1N),bool(D2N*P2==P1*D2N)],
   "target_action_chain":bool(D1S*Q1==Q0*D1S),
   "invariant_augmentation_gcd":int(augmentation_gcd),
   "transfer_column_augmentations":[int(sum(F0.column(i))) for i in range(F0.ncols())],
   "transfer_chain":[bool(D1S*F1==F0*D1N),bool(F1*D2N==0)],
   "transfer_equivariant":[bool(Q0*F0==F0*P0),bool(Q1*F1==F1*P1)]}}
}},sort_keys=True))
'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                            input=source, text=True, capture_output=True, check=False,
                            timeout=1800)
    if answer.returncode:
        raise RuntimeError(answer.stderr[-4000:] + answer.stdout[-1000:])
    return json.loads(answer.stdout.strip().splitlines()[-1])


def build(write=False):
    exact = sage_check()
    kahler, lie = exact["kahler"], exact["lie"]
    result = seal({
        "schema": "Theory224-triggered-deep-lane-independent-check-v1",
        "exact": exact,
        "interpretation": {
            "kahler": "the native/dagger moment residual is nonzero and noncentral on the bounded x=4 carrier",
            "lie": "integral augmentation-one equivariance fails although a multiplicity-four chain transfer exists",
        },
        "scope": "two bounded hostile clients; neither is a universal nonexistence theorem",
        "automatic_promotions": 0,
    })
    checks = {
        "seven_rank_one_corrections": len(kahler["slots"]) == 7
            and all(row["D_rank"] == 1 for row in kahler["slots"]),
        "slot_moment_profile": all(row["block_ranks"] == [1, 2]
            and row["block_traces"] == ["-2", "2"] for row in kahler["slots"]),
        "aggregate_moment_profile": kahler["sum_block_ranks"] == [6, 8]
            and kahler["sum_block_traces"] == ["-14", "14"],
        "aggregate_not_central": kahler["sum_blocks_scalar"] == [False, False],
        "all_Gram_adjoint_identities": all(row["adjoint_identity"] for row in kahler["slots"]),
        "B2_chain_complex": lie["source_chain"],
        "B2_actions_are_chain_actions": all(lie["source_action_chain"])
            and lie["target_action_chain"],
        "integral_augmentation_obstruction": lie["invariant_augmentation_gcd"] == 4,
        "transfer_has_multiplicity_four": lie["transfer_column_augmentations"] == [4] * 6,
        "transfer_is_chain_and_equivariant": all(lie["transfer_chain"])
            and all(lie["transfer_equivariant"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-deep-check-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-deep-checks.json", result)
        write_json(ROOT / "theory224-deep-checks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "exact": result["exact"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
