"""Exact marked rank-two finite Nygaard cones; geometric imports remain written."""
import argparse
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys

INPUT = "SupersingularEllipticNygaardInput-v1"
OUTPUT = "SupersingularEllipticNygaardOutput-v1"
CURVE = "E3:y^2=x^3-x"
I = [[1, 0], [0, 1]]
F0 = [[0, -3], [1, 0]]

def require(q, message):
    if not q:
        raise ValueError(message)

def integer(x, low, high, name):
    require(type(x) is int and low <= x <= high, name + " outside integer bounds")
    return x

def scale(a, m):
    return [[a*x for x in row] for row in m]

def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def power(a, n):
    y = I
    for _ in range(n):
        y = mul(y, a)
    return y

def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]

def inverse(a):
    d = det(a)
    require(d != 0, "singular matrix")
    return [[Fraction(a[1][1],d),Fraction(-a[0][1],d)],
            [Fraction(-a[1][0],d),Fraction(a[0][0],d)]]

def integral(a):
    require(all(Fraction(x).denominator == 1 for row in a for x in row), "nonintegral marked matrix")
    return [[int(x) for x in row] for row in a]

def smith(a):
    d = reduce(gcd, [abs(x) for row in a for x in row])
    require(d > 0 and det(a) != 0, "full-rank cone required")
    return [d, abs(det(a))//d]

def valuation(x):
    require(x > 0, "positive invariant required")
    n=0
    while x%3 == 0:
        x//=3
        n+=1
    require(x==1, "non-3-primary invariant")
    return n

def solve(data):
    require(type(data) is dict, "object required")
    require(set(data)=={"schema","curve","coefficient_model","cut","iteration","basis"}, "missing or unknown input field")
    require(data["schema"]==INPUT, "input schema")
    require(data["curve"]==CURVE, "only the verified E/F3 receiver is admitted")
    require(data["coefficient_model"]=="Z3-descended-marking", "arithmetic port uses the descended Z3 marking; semilinear extension is written separately")
    r=integer(data["cut"],1,8,"cut")
    s=integer(data["iteration"],1,12,"iteration")
    b=data["basis"]
    require(type(b) is list and len(b)==2 and all(type(row) is list and len(row)==2 for row in b), "two by two basis required")
    for row in b:
        for x in row: integer(x,-16,16,"basis entry")
    require(abs(det(b))==1, "retained change of integral basis must be unimodular")
    f=integral(mul(mul(inverse(b),F0),b))
    v=scale(-1,f)
    t=scale(3**(r-1),v)
    bs=power(t,s)
    later=power(t,s+1)
    require(mul(f,v)==scale(3,I) and mul(v,f)==scale(3,I), "Dieudonne identity")
    require(mul(f,f)==scale(-3,I), "companion square")
    require(mul(bs,t)==later and mul(t,bs)==later, "tower chain square")
    invs=smith(bs)
    exponents=list(map(valuation,invs))
    expected=[s*(r-1)+s//2,s*(r-1)+(s+1)//2]
    require(exponents==expected, "Smith parity formula")
    e=max(expected)
    h=integral(mul(scale(3**e,I),inverse(bs)))
    require(mul(bs,h)==scale(3**e,I) and mul(h,bs)==scale(3**e,I), "scalar nullhomotopy")
    require(mul(h,f)==mul(f,h), "operator-compatible homotopy")
    flags=[v,power(v,2)]
    for stage in flags:
        integral(mul(mul(inverse(stage),h),stage))
        integral(mul(mul(inverse(stage),f),stage))
    hodge=integral(mul(inverse(b),[[0,0],[1,0]]))
    hodge_vector=[hodge[0][0]%3,hodge[1][0]%3]
    require(any(hodge_vector), "Hodge generator lost")
    require(all(sum(f[i][j]*hodge_vector[j] for j in range(2))%3==0 for i in range(2)), "Hodge kernel")
    points=[[x,y] for x in range(3) for y in range(3) if (y*y-x*x*x+x)%3==0]
    require(len(points)+1==4, "curve trace")
    return dict(schema=OUTPUT,status="checked",automatic_promotions=0,
        semantic_executable=False,native_ports=0,curve=CURVE,coefficient_model=data["coefficient_model"],
        cut=r,iteration=s,retained_basis=b,F=f,V=v,transition_source=t,transition_target=I,
        cone_degrees=[0,1],cone_differential=bs,next_cone_differential=later,
        cohomology=dict(degree0_kernel_rank=0,degree1_smith_orders=invs,
                        degree1_3adic_exponents=exponents,length=sum(exponents)),
        hodge_line_mod3_generator=hodge_vector,actual_elliptic_trace=0,
        scalar_nullhomotopy=dict(scalar=3**e,homotopy=h,operator=f,
             full_rank_lattice_flags=flags,all_iteration_flags_preserved_by_commutation=True),
        guards=["Geometric cochain identification and odd projector are written source-dependent imports, not proved by these matrices.",
                "The port uses sigma=id over Z3. Over actual W(k), retain F=A sigma, V=-A sigma^-1 and the source scalar twists.",
                "Finite quotient arithmetic does not interchange Ainf specialization with an infinite limit.",
                "No Frobenius-stable rank-one splitting of this slope-half carrier is constructed."])

def unique(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,"duplicate object key")
        d[k]=v
    return d

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True)
    a=p.parse_args()
    try:
        raw=Path(a.input).read_bytes()
        require(len(raw)<=100_000,"input byte budget")
        data=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
        result=solve(data)
    except (ValueError,OSError,UnicodeError,TypeError) as e:
        print(json.dumps(dict(schema=OUTPUT,status="guard-rejected",reason=str(e),automatic_promotions=0),sort_keys=True))
        return 2
    print(json.dumps(result,sort_keys=True))
    return 0

if __name__=="__main__":
    sys.exit(main())
