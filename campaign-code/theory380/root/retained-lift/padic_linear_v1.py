"""Exact finite integer-presented p-adic linear systems with retained residues."""
import argparse
import json
import sys
from pathlib import Path
from sage.all import ZZ, QQ, matrix, vector

SCHEMA="IntegralPresentedPadicLinearInput-v1"
def need(ok,msg):
    if not ok:raise ValueError(msg)
def integer(x,name,low=None,high=None):
    need(type(x) is int and x.bit_length()<=256,name+": integer required")
    need((low is None or x>=low) and (high is None or x<=high),name+": outside bounds")
    return x
def valuation(a,p):
    if a==0:return None
    a=abs(int(a));v=0
    while a%p==0:a//=p;v+=1
    return v
def rational(x):
    x=QQ(x);return dict(numerator=int(x.numerator()),denominator=int(x.denominator()))
def check(d):
    need(type(d) is dict and set(d)=={"schema","prime","matrix","right_side",
        "minimum_valuations","retained_exponent","retained_solution"},"exact fields required")
    need(d["schema"]==SCHEMA,"wrong schema")
    p=integer(d["prime"],"prime",2,65521);need(ZZ(p).is_prime(proof=True),"prime required")
    rows=d["matrix"];braw=d["right_side"];weights=d["minimum_valuations"]
    need(type(rows) is list and type(braw) is list and 1<=len(rows)==len(braw)<=128,"row arrays required")
    need(type(weights) is list and 1<=len(weights)<=64,"valuation array required")
    columns=len(weights)
    need(all(type(row) is list and len(row)==columns for row in rows),"matrix shape mismatch")
    A=matrix(ZZ,[[integer(a,"matrix entry") for a in row] for row in rows])
    b=vector(ZZ,[integer(a,"right side") for a in braw])
    weights=[integer(w,"valuation",0,12) for w in weights]
    n=integer(d["retained_exponent"],"retained exponent",0,12)
    if n:
        need(type(d["retained_solution"]) is list and len(d["retained_solution"])==columns,
             "retained solution array required")
        x0=vector(ZZ,[integer(a,"retained coefficient")%(p**n) for a in d["retained_solution"]])
        need(all(int(a)%(p**n)==0 for a in A*x0-b),"supplied retained residue not a solution")
    else:
        need(d["retained_solution"] is None,"zero exponent requires null retained solution")
        x0=vector(ZZ,columns)
    fixed=[]
    for j,w in enumerate(weights):
        if int(x0[j])%(p**min(w,n)):
            fixed.append(dict(variable=j,required_valuation=w,retained_coefficient=int(x0[j])))
    out=dict(schema="IntegralPresentedPadicLinearResult-v1",status="checked",
        prime=p,retained_exponent=n,finite_integer_presentation=True,
        arbitrary_padic_input_supported=False,geometric_Frobenius_inferred=False,
        solid_limit_exchange_inferred=False,automatic_promotions=0,native_ports=0)
    if fixed:
        out.update(solution_exists=False,obstruction=dict(kind="retained-residue-lattice-mismatch",entries=fixed))
        return out
    scales=[p**max(n,w) for w in weights]
    B=A*matrix.diagonal(ZZ,scales)
    rhs=b-A*x0
    D,U,V=B.smith_form();need(U*B*V==D,"Smith reconstruction failed")
    c=U*rhs;y=vector(QQ,columns);rank=0
    for i in range(B.nrows()):
        diagonal=D[i,i] if i<min(D.nrows(),D.ncols()) else ZZ(0)
        vc=valuation(c[i],p);vd=valuation(diagonal,p)
        impossible=c[i]!=0 and (diagonal==0 or vd>vc)
        if impossible:
            exponent=vc+1;modulus=p**exponent;lam=U.row(i)
            need(all(int(a)%modulus==0 for a in lam*B) and int(lam*rhs)%modulus!=0,
                 "finite obstruction reconstruction failed")
            out.update(solution_exists=False,obstruction=dict(kind="finite-congruence-obstruction",
                exponent=exponent,modulus=modulus,linear_combination=[int(a) for a in lam],
                right_side_residue=int(lam*rhs)%modulus),
                affine_parameter_system=dict(matrix=[[int(a) for a in row] for row in B.rows()],
                                             right_side=[int(a) for a in rhs],scales=scales,
                                             retained_base=[int(a) for a in x0]))
            return out
        if diagonal:
            y[i]=QQ(c[i])/diagonal;rank+=1
    z=V*y;x=vector(QQ,x0)+matrix.diagonal(QQ,scales)*z
    need(A*x==b,"rational witness does not solve original equations")
    need(all(ZZ(a.denominator())%p for a in x),"witness not p-integral")
    need(all((x[j]/p**weights[j]).denominator()%p for j in range(columns)),
         "witness loses minimum valuations")
    if n:
        need(all(((x[j]-x0[j])/p**n).denominator()%p for j in range(columns)),
             "witness loses retained residue")
    # Smith diagonal has nonzero entries first. Every omitted variable is free
    # over Z_p; unimodular V preserves its integral parameterization.
    kernel=[matrix.diagonal(ZZ,scales)*V.column(j) for j in range(rank,columns)]
    need(all(A*v==0 for v in kernel),"kernel witness failed")
    out.update(solution_exists=True,solution=[rational(a) for a in x],
        affine_Zp_rank=len(kernel),kernel_basis=[[int(a) for a in v] for v in kernel],
        all_power_compatible_reductions_proved=True,
        authority="Exact rational witness in Z_(p) and Z_p-linear affine parameterization; no finite search extrapolation.")
    return out
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--input",required=True)
    args=parser.parse_args()
    try:
        path=Path(args.input);need(path.stat().st_size<=1_000_000,"input byte budget exceeded")
        out=check(json.loads(path.read_text()));code=0
    except (ValueError,TypeError,KeyError,OverflowError) as error:
        out=dict(status="guard-rejected",reason=str(error),automatic_promotions=0);code=2
    print(json.dumps(out,sort_keys=True,indent=2));return code
if __name__=="__main__":sys.exit(main())
