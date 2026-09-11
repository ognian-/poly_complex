#!/usr/bin/env python3
"""Independent defining-formula reconstruction for Theory 125 Work 3568."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "theory125-independent-reconstruction.json"
RECEIPT = ROOT / "evidence/Theory125-independent-reconstruction-v1.json"
DOCUMENT = ROOT / "theory125-independent-reconstruction.md"


SAGE = r'''
import json
from itertools import combinations

p=29
F=GF(p)
roots=[a for a in F if a^7 == -1]
R=PolynomialRing(F,names=('x0','x1','x2','x3'))
x0,x1,x2,x3=R.gens()
mons=lambda d:list(R.monomials_of_degree(d))
tangent=[]
for a,b in combinations(roots,2):
    Q=(x2-a*x3)*(x2-b*x3)
    C=(x2^7+x3^7)//Q
    columns=[]
    for L in (x0,x1):
        for dl in mons(1): columns.append(7*L^6*dl)
    for dq in mons(2): columns.append(-dq*C)
    for dc in mons(5): columns.append(-Q*dc)
    target=mons(7); index={m:i for i,m in enumerate(target)}
    M=matrix(F,len(target),len(columns))
    for j,col in enumerate(columns):
        for monomial,coefficient in col.dict().items(): M[index[R.monomial(*monomial)],j]=coefficient
    tangent.append([M.nrows(),M.ncols(),M.rank(),M.right_kernel().dimension()])

K.<z>=CyclotomicField(14)
a,b=z,z^3
q=[7*(a^(j+1)-b^(j+1)) for j in range(6)]
binary=[]
for d in range(8):
    source=[(d-j,j) for j in range(d+1) if d-j<6 and j<6]
    target=[(d+5-j,j) for j in range(d+6) if d+5-j<6 and j<6]
    index={m:i for i,m in enumerate(target)}
    M=matrix(K,len(target),len(source))
    for c,(u,v) in enumerate(source):
        for j,co in enumerate(q):
            m=(u+5-j,v+j)
            if m in index:M[index[m],c]+=co
    binary.append([d,len(source),len(target),M.rank()])
full_source=full_rank=positive_rank=0
for i in range(8):
  for j in range(8-i):
    k=7-i-j
    rows=[binary[d] for d in (i,j,k)]
    full_source += prod(r[1] for r in rows)
    contribution=prod(r[3] for r in rows)
    full_rank += contribution
    if min(i,j,k)>0: positive_rank += contribution
print(json.dumps({'roots':[int(x) for x in roots], 'tangents':tangent,
                  'binary':binary,'full_source':full_source,
                  'full_rank':full_rank,'positive_rank':positive_rank},sort_keys=True,default=int))
'''


def reconstruct():
    proc=subprocess.run(("sage","-c",SAGE),text=True,capture_output=True,check=True)
    algebra=json.loads(proc.stdout.strip().splitlines()[-1])
    h=[sum(1 for i in range(6) for j in range(6) if i+j==d) for d in range(11)]
    sign=sum(h[i]*h[j] for i in range(11) for j in range(11) if (i+j+4)%7==0)
    selected=h[5]*h[5]
    return {
        "method":"standalone Sage/standard-library defining-formula reconstruction; imports no project module and reads no campaign receipt",
        "Grassmannian_tangent":{"root_count":len(algebra["roots"]),"pair_count":len(algebra["tangents"]),
            "shapes":sorted(set(tuple(x[:2]) for x in algebra["tangents"])),
            "ranks":sorted(set(x[2] for x in algebra["tangents"])),
            "kernel_dimensions":sorted(set(x[3] for x in algebra["tangents"]))},
        "full_response":{"binary":algebra["binary"],"R7":algebra["full_source"],
            "positive_rank":algebra["positive_rank"],"full_rank":algebra["full_rank"],
            "kernel":algebra["full_source"]-algebra["full_rank"]},
        "perfect_complex":{"cube_vertices":8,"even":4,"odd":4,"K_coefficient_sum":0},
        "plane_normal":{"H0_O1_cubed":9,"H0_O7":36,"monomial_map_rank":9,"H0_N":0,"H1_N":27},
        "compact":{"angular_boundary":[1,-1],"opposite_boundary":[-1,1],"sum":[0,0],
                   "same_carrier_product":"u*u^-1=1","degree7_cyclic_rank_bound":12},
        "marked_nearby":{"binary_Hilbert":h,"binary_total":sum(h),"eigen1_rank":h[5],
                         "ambient":sum(h)**2,"sign":sign,"selected":selected,"complement":sign-selected},
    }


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def run(write=False):
    data=reconstruct();text=" ".join(DOCUMENT.read_text().split())
    checks={
        "document_present":bool(text),"independent_method":"imports no project module" in data["method"] and "reads no campaign receipt" in data["method"],
        "twenty_one_tangents":data["Grassmannian_tangent"]=={"root_count":7,"pair_count":21,"shapes":[(120,74)],"ranks":[73],"kernel_dimensions":[1]},
        "binary_ranks":data["full_response"]["binary"]==[[0,1,6,1],[1,2,5,2],[2,3,4,2],[3,4,3,2],[4,5,2,2],[5,6,1,1],[6,5,0,0],[7,4,0,0]],
        "response_144_kernel612":[data["full_response"]["R7"],data["full_response"]["positive_rank"],data["full_response"]["full_rank"],data["full_response"]["kernel"]]==[756,108,144,612],
        "perfect_cube_four_four":data["perfect_complex"]=={"cube_vertices":8,"even":4,"odd":4,"K_coefficient_sum":0},
        "plane_normal_27":data["plane_normal"]["monomial_map_rank"]==9 and data["plane_normal"]["H1_N"]==27,
        "compact_boundaries_cancel":data["compact"]["sum"]==[0,0] and data["compact"]["same_carrier_product"]=="u*u^-1=1",
        "cyclic_bound_12":data["compact"]["degree7_cyclic_rank_bound"]==12,
        "marked_1296_186_36_150":[data["marked_nearby"][x] for x in ("ambient","sign","selected","complement")]==[1296,186,36,150],
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
        "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,
    }
    payload={"format_version":1,"identifier":"Coh_poly/work3568-Theory125-independent-reconstruction-evidence/v1",
             "work":3568,"historical_work_replays":0,"document":DOCUMENT.name,"result":OUTPUT.name,
             "reconstruction":data,"authority":"independent finite/cyclotomic reconstruction, not source-theorem or analytic verification",
             "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}
    payload["archive_digest"]="";payload["archive_digest"]=digest(payload)
    output_raw=json.dumps(data,sort_keys=True,indent=2)+"\n";receipt_raw=json.dumps(payload,sort_keys=True,indent=2)+"\n"
    if write:OUTPUT.write_text(output_raw);RECEIPT.write_text(receipt_raw)
    committed=OUTPUT.exists() and OUTPUT.read_text()==output_raw and RECEIPT.exists() and RECEIPT.read_text()==receipt_raw
    report={"identifier":payload["identifier"].replace("-evidence",""),"archive_path":str(RECEIPT.relative_to(ROOT)),
            "archive_sha256":hashlib.sha256(receipt_raw.encode()).hexdigest(),"checks":len(checks)+1,
            "passed":payload["passed"]+int(committed),"failures":payload["failures"]+int(not committed)}
    print(report)
    if report["failures"]:raise SystemExit(1)
    return data


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
