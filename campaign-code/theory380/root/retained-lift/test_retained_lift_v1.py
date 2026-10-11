"""Independent finite enumeration for the retained-lift receiver."""
import importlib.util
import itertools
import json
import random
import subprocess
from pathlib import Path
from sage.all import ZZ, matrix

D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("retained_lift",D/"retained_homotopy_lift_v1.py")
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)


def base(p=2,n=1,ds=0,dt=0,f0=0,f1=0,h=0):
    return dict(schema=M.SCHEMA,prime=p,lower_exponent=n,
        source_dimensions=[1,1],target_dimensions=[1,1],
        source_differentials=[[[ds]]],target_differentials=[[[dt]]],
        map=[[[f0]],[[f1]]],lower_homotopy=[[[h]]],
        source_filtration_weights=None,target_filtration_weights=None,
        source_operator=None,target_operator=None)


def scalar_oracle(d):
    p,n=d["prime"],d["lower_exponent"];q=p**n;m=q*p
    s=d["source_differentials"][0][0][0];t=d["target_differentials"][0][0][0]
    f0=d["map"][0][0][0];f1=d["map"][1][0][0];h0=d["lower_homotopy"][0][0][0]%q
    result=[]
    for h in range(m):
        if h%q!=h0 or (h*s-f0)%m or (t*h-f1)%m:continue
        if d["source_operator"] is not None:
            ps=d["source_operator"][1][0][0];qt=d["target_operator"][0][0][0]
            if h*(ps-qt)%m:continue
        if d["source_filtration_weights"] is not None:
            ws=d["source_filtration_weights"][1][0];wt=d["target_filtration_weights"][0][0]
            # Literal submodule membership, independent of the valuation formula.
            source={p**ws*a%m for a in range(m)}
            target={p**wt*a%m for a in range(m)}
            if any(h*a%m not in target for a in source):continue
        result.append(h)
    return result


def compare(d,solutions):
    out=M.check(d)
    assert out["lift_exists"]==bool(solutions)
    if solutions:assert out["number_of_retained_lifts"]==len(solutions)
    return out


scalar_count=0
for s,t,f0,f1,h in itertools.product(range(4),range(4),range(4),range(4),range(2)):
    if (t*f0-f1*s)%4 or (h*s-f0)%2 or (t*h-f1)%2:continue
    compare(base(ds=s,dt=t,f0=f0,f1=f1,h=h),scalar_oracle(base(ds=s,dt=t,f0=f0,f1=f1,h=h)))
    scalar_count+=1

filtered_count=0
for ws,wt,h in itertools.product(range(3),range(3),range(2)):
    d=base(h=h);d.update(source_filtration_weights=[[0],[ws]],target_filtration_weights=[[wt],[0]])
    lower_source={2**ws*a%2 for a in range(2)};lower_target={2**wt*a%2 for a in range(2)}
    if any(h*a%2 not in lower_target for a in lower_source):continue
    compare(d,scalar_oracle(d));filtered_count+=1

operator_count=0
for ps,qt,h in itertools.product(range(4),range(4),range(2)):
    if h*(ps-qt)%2:continue
    d=base(h=h);d.update(source_operator=[[[0]],[[ps]]],target_operator=[[[qt]],[[0]]])
    compare(d,scalar_oracle(d));operator_count+=1

rng=random.Random(380)
mixed_count=0
for trial in range(64):
    S=matrix(ZZ,2,1,[rng.randrange(4) for _ in range(2)])
    T=matrix(ZZ,1,2,[rng.randrange(4) for _ in range(2)])
    H=matrix(ZZ,2,2,[rng.randrange(4) for _ in range(4)])
    h0=matrix(ZZ,2,2,[int(a)%2 for a in H.list()])
    f0=H*S;f1=T*H
    d=base();d.update(source_dimensions=[1,2],target_dimensions=[2,1],
        source_differentials=[M.lists(S)],target_differentials=[M.lists(T)],
        map=[M.lists(f0),M.lists(f1)],lower_homotopy=[M.lists(h0)])
    solutions=[]
    for bits in itertools.product(range(2),repeat=4):
        h=h0+2*matrix(ZZ,2,2,bits)
        if all(int(a)%4==0 for a in (h*S-f0).list()+(T*h-f1).list()):solutions.append(h)
    compare(d,solutions);mixed_count+=1

public=[]
for name in ["positive","changed-positive","retained-choice-obstruction",
             "filtration-collapse-obstruction","operator-obstruction","hostile-lower-witness"]:
    proc=subprocess.run([str(D.parents[3]/"campaign-code/theory361/run-python.sh"),str(D/"retained_homotopy_lift_v1.py"),
        "--input",str(D/(name+"-input-v1.json"))],capture_output=True,text=True)
    out=json.loads(proc.stdout)
    expected=2 if name.startswith("hostile") else 0
    assert proc.returncode==expected,(name,proc.stderr,out)
    (D/(name+"-cli-output-v1.json")).write_text(proc.stdout)
    public.append(dict(name=name,exit_code=proc.returncode,status=out["status"],
                       lift_exists=out.get("lift_exists")))

hostiles=[]
for key,value in [("prime",True),("prime",4),("lower_exponent",0),
                  ("source_dimensions","11"),("source_filtration_weights","bad"),
                  ("lower_homotopy","0"),("source_operator",{})]:
    d=base();d[key]=value
    try:M.check(d)
    except (ValueError,TypeError,KeyError,OverflowError):hostiles.append(key)
    else:raise AssertionError(("hostile admitted",key))
receipt=dict(status="PASS",authority="finite exhaustive or direct enumeration, not asymptotic proof",
    scalar_cases=scalar_count,filtered_cases=filtered_count,operator_cases=operator_count,
    mixed_rank_cases=mixed_count,public_invocations=public,hostile_guards=hostiles,
    automatic_promotions=0)
(D/"independent-enumeration-v1.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
print(json.dumps(receipt))
