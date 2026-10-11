"""Finite independent comparisons and public examples for integer p-adic systems."""
from pathlib import Path
import importlib.util
import itertools
import json
import random
import subprocess
from fractions import Fraction

D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("padic",D/"padic_linear_v1.py")
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
def payload(p,A,b,n=0,x=None,w=None):
    return dict(schema=M.SCHEMA,prime=p,matrix=A,right_side=b,
        minimum_valuations=w if w is not None else [0]*len(A[0]),
        retained_exponent=n,retained_solution=x)
def verify_positive(d,out):
    if not out["solution_exists"]:return
    x=[Fraction(v["numerator"],v["denominator"]) for v in out["solution"]]
    assert all(sum(a*v for a,v in zip(row,x))==b for row,b in zip(d["matrix"],d["right_side"]))
    p=d["prime"]
    assert all(v.denominator%p for v in x)
    assert all((v/p**w).denominator%p for v,w in zip(x,d["minimum_valuations"]))
    if d["retained_exponent"]:
        assert all(((v-a)/p**d["retained_exponent"]).denominator%p for v,a in zip(x,d["retained_solution"]))

scalar_cases=0
for p,a,b,n,w in itertools.product([2,3,5],range(-4,5),range(-4,5),[0,1],[0,1]):
    residues=[None] if not n else range(p)
    for r in residues:
        if n and (a*r-b)%p:continue
        d=payload(p,[[a]],[b],n,None if r is None else [r],[w])
        out=M.check(d)
        modulus=p**4
        found=any((a*x-b)%modulus==0 and x%(p**w)==0 and
                  (not n or x%p==r) for x in range(modulus))
        assert found==out["solution_exists"],(d,out)
        verify_positive(d,out);scalar_cases+=1

rng=random.Random(380)
rank2_cases=0
for trial in range(40):
    while True:
        A=[[rng.randrange(-3,4) for _ in range(2)] for _ in range(2)]
        if A[0][0]*A[1][1]-A[0][1]*A[1][0]:break
    b=[rng.randrange(-3,4) for _ in range(2)]
    d=payload(2,A,b)
    out=M.check(d)
    found=any(all((sum(row[j]*x[j] for j in range(2))-b[i])%32==0
                  for i,row in enumerate(A)) for x in itertools.product(range(32),repeat=2))
    assert found==out["solution_exists"],(d,out)
    verify_positive(d,out);rank2_cases+=1

public=[]
examples=["padic-positive-input-v1","padic-changed-positive-input-v2",
          "padic-retained-obstruction-input-v1","padic-higher-filtration-input-v1",
          "padic-zero-row-obstruction-input-v1","padic-hostile-composite-input-v1",
          "cm11-p23-nonlift-input-v1","cm11-p67-nonlift-input-v1"]
for name in examples:
    path=D/(name+".json")
    proc=subprocess.run([str(D.parents[3]/"campaign-code/theory361/run-python.sh"),
         str(D/"padic_linear_v1.py"),"--input",str(path)],capture_output=True,text=True)
    expected=2 if "hostile" in name else 0
    assert proc.returncode==expected,(name,proc.stderr,proc.stdout)
    out=json.loads(proc.stdout)
    (D/(name.replace("-input","-cli-output")+".json")).write_text(proc.stdout)
    if expected==0:verify_positive(json.loads(path.read_text()),out)
    public.append(dict(name=name,exit_code=proc.returncode,solution_exists=out.get("solution_exists"),
                       obstruction=out.get("obstruction",{}).get("kind")))

# The geometric integer presentation yields five compatible ordinary Z_2
# directions. Keep a chosen nonzero residue; no integral cycle is inferred.
geometric=[]
for prime in [23,67]:
    d=json.loads((D/("cm11-p"+str(prime)+"-nonlift-input-v1.json")).read_bytes())
    d.update(retained_exponent=0,retained_solution=None)
    base=M.check(d);assert base["affine_Zp_rank"]==5
    lower=[x%2 for x in base["kernel_basis"][0]];assert any(lower)
    d.update(retained_exponent=1,retained_solution=lower)
    path=D/("cm11-p"+str(prime)+"-compatible-input-v1.json")
    path.write_text(json.dumps(d,separators=(",",":"))+"\n")
    proc=subprocess.run([str(D.parents[3]/"campaign-code/theory361/run-python.sh"),
        str(D/"padic_linear_v1.py"),"--input",str(path)],capture_output=True,text=True)
    assert proc.returncode==0
    out=json.loads(proc.stdout);assert out["solution_exists"] and out["affine_Zp_rank"]==5
    verify_positive(d,out)
    (D/("cm11-p"+str(prime)+"-compatible-output-v1.json")).write_text(proc.stdout)
    geometric.append(dict(prime=prime,compatible_rank=5,nonzero_retained_vector=lower))
receipt=dict(status="PASS",scalar_cases=scalar_cases,invertible_rank2_cases=rank2_cases,
    finite_oracle_bound="p^4 for scalar inputs bounded4, mod32 for nonzero two-by-two determinant bounded18",
    public_examples=public,geometric_compatible=geometric,
    authority="Independent bounded enumeration and exact Fraction verification; theorem separately proved",
    automatic_promotions=0)
(D/"padic-independent-checks-v1.json").write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")
print(json.dumps({k:v for k,v in receipt.items() if k!="geometric_compatible"}))
