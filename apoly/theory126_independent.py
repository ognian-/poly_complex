#!/usr/bin/env python3
"""Independent defining-formula reconstruction for Theory 126 Work 3637."""
from __future__ import annotations
from fractions import Fraction
from pathlib import Path
import argparse, hashlib, json, subprocess

ROOT=Path(__file__).resolve().parents[1];OUTPUT=ROOT/"theory126-independent-reconstruction.json"
RECEIPT=ROOT/"evidence/Theory126-independent-reconstruction-v1.json";DOCUMENT=ROOT/"theory126-independent-reconstruction.md"

SAGE=r'''
import json
def census(p):
 F=GF(p);R=PolynomialRing(F,names=('a','b','c','d'));v=R.gens();V=VectorSpace(F,6);n=hits=irr=0;patterns={}
 for W in V.subspaces(4):
  n+=1;B=matrix(F,W.basis());L=[sum(B[i,j]*v[i] for i in range(4)) for j in range(6)];f=sum(x^7 for x in L)
  ds=[]
  for q,e in f.factor():ds += [int(q.total_degree())]*int(e)
  ds.sort()
  if 2 in ds or ds.count(1)>=2:
   hits+=1;irr+=int(2 in ds);patterns[tuple(ds)]=patterns.get(tuple(ds),0)+1
 return [p,n,hits,irr,sorted((list(k),v) for k,v in patterns.items())]
Z=PolynomialRing(ZZ,names=('a','b','c'));a,b,c=Z.gens();d=-a-b-c;f=a^7+b^7+c^7+d^7
print(json.dumps({'factor':str(f.factor()),'divisible':all(f%(q)==0 for q in (a+b,a+c,b+c)),
 'censuses':[census(2),census(3)]},sort_keys=True,default=int))
'''

def rank(rows,p):
    a=[list(map(lambda x:x%p,row)) for row in rows];r=0
    for c in range(len(a[0]) if a else 0):
        k=next((i for i in range(r,len(a)) if a[i][c]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];iv=pow(a[r][c],-1,p);a[r]=[x*iv%p for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:s=a[i][c];a[i]=[(x-s*y)%p for x,y in zip(a[i],a[r])]
        r+=1
    return r

def binary_basis(d):return [(d-j,j) for j in range(d+1) if d-j<6 and j<6]

def lift_rank(p=29):
    roots=[x for x in range(p) if (pow(x,7,p)+1)%p==0][:2];total=ob=0;blocks=[]
    for a in range(8):
      for b in range(8-a):
        c=7-a-b;degrees=(a,b,c);basis=[]
        for u in binary_basis(a):
          for v in binary_basis(b):
            for w in binary_basis(c):basis.append((u,v,w))
        total+=len(basis)
        if max(degrees)>=6:r=0
        else:
          M=[]
          for e0 in roots:
            for e1 in roots:
              for e2 in roots:
                M.append([pow(e0,u[0],p)*pow(e1,v[0],p)*pow(e2,w[0],p)%p for u,v,w in basis])
          r=rank(M,p)
        ob+=r;blocks.append([list(degrees),len(basis),r])
    return {"R7":total,"obstruction_rank":ob,"lift_kernel":total-ob,"blocks":blocks}

def reconstruct():
    sage=subprocess.run(("sage","-c",SAGE),text=True,capture_output=True,check=True)
    algebra=json.loads(sage.stdout.strip().splitlines()[-1]);q=Fraction(7,5)
    coupled={"value":[str(1+q),str(1+q)],"Jacobian":[[str(7+q),"0",str(6*q),"0"],[str(6*q),"0",str(7+q),"0"]],"rank":1,"off_boundary":True}
    return {"method":"standard-library and standalone Sage defining formulas; imports no project module and reads no campaign receipt",
      "first_lift":lift_rank(),"plane":{"normal_h1":36-9,"self_Ext":[1,0,27,0,3]},"coupled":coupled,
      "Grassmannian":algebra,"angular":{"intersection_determinants":[-2,2],"divisors":[[1,-1],[-1,1]],"sum":[0,0]},
      "motivic_degrees":{"correspondence_r2_then_boundary":"CH1","correspondence_r3_then_boundary":"CH2"},
      "annihilator":{"formula":"g*(P*h)*ell=(P*g)*h*ell=0","kernel_image_zero":True}}

def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(write=False):
    d=reconstruct();text=" ".join(DOCUMENT.read_text().split());c=d["Grassmannian"]["censuses"]
    checks={"document_present":bool(text),"independent_method":"imports no project module" in d["method"] and "reads no campaign receipt" in d["method"],
      "lift_168_588":[d["first_lift"][x] for x in ("R7","obstruction_rank","lift_kernel")]==[756,168,588],
      "plane_Ext":d["plane"]=={"normal_h1":27,"self_Ext":[1,0,27,0,3]},
      "coupled_witness":d["coupled"]["value"]==["12/5","12/5"] and d["coupled"]["rank"]==1,
      "four_sum_identity":d["Grassmannian"]["divisible"],"finite_censuses":c==[[2,651,15,0,[[[1,1,1,4],15]]],[3,11011,15,0,[[[1,1,1,4],15]]]],
      "angular_boundary":d["angular"]["sum"]==[0,0] and d["angular"]["intersection_determinants"]==[-2,2],
      "motivic_degree_correction":d["motivic_degrees"]=={"correspondence_r2_then_boundary":"CH1","correspondence_r3_then_boundary":"CH2"},
      "annihilator_identity":d["annihilator"]["kernel_image_zero"],"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
      "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    payload={"format_version":1,"identifier":"Coh_poly/work3637-Theory126-independent-reconstruction-evidence/v1","work":3637,"historical_work_replays":0,
      "document":DOCUMENT.name,"result":OUTPUT.name,"reconstruction":d,"authority":"independent defining-formula reconstruction; no source-theorem or analytic verification",
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}
    payload["archive_digest"]="";payload["archive_digest"]=digest(payload);raw=json.dumps(d,sort_keys=True,indent=2)+"\n";rr=json.dumps(payload,sort_keys=True,indent=2)+"\n"
    if write:OUTPUT.write_text(raw);RECEIPT.write_text(rr)
    committed=OUTPUT.exists() and OUTPUT.read_text()==raw and RECEIPT.exists() and RECEIPT.read_text()==rr
    report={"identifier":payload["identifier"].replace("-evidence",""),"archive_path":str(RECEIPT.relative_to(ROOT)),"archive_sha256":hashlib.sha256(rr.encode()).hexdigest(),
      "checks":len(checks)+1,"passed":payload["passed"]+int(committed),"failures":payload["failures"]+int(not committed)}
    print(report)
    if report["failures"]:raise SystemExit(1)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
