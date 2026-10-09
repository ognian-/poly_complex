"""Independent actual cubical incidence/period reconstruction; no native imports."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import defaultdict
import json
from sage.all import QQ,matrix
OUT=Path(__file__).resolve().parent
V=list(product(range(3),repeat=4));I={v:i for i,v in enumerate(V)}
AX={d:list(combinations(range(4),d)) for d in range(5)}
def addr(v,a):return I[tuple(v)]*len(AX[len(a)])+AX[len(a)].index(tuple(a))
def col(d,a):
    v,slot=divmod(a,len(AX[d]));v=V[v];axes=AX[d][slot];r=defaultdict(int)
    for j,k in enumerate(axes):
        face=axes[:j]+axes[j+1:];z=list(v);z[k]=(z[k]+1)%3
        r[addr(z,face)]+=(-1)**j;r[addr(v,face)]-=(-1)**j
    return {a:v for a,v in r.items() if v}
def decode(x):return {a:Q(v) for a,v in x}
def pair(x,y):return sum((x.get(a,0)*v for a,v in y.items()),Q(0))
def boundary(x,d):
    r=defaultdict(Q)
    for a,v in x.items():
        for b,c in col(d,a).items():r[b]+=v*c
    return {a:v for a,v in r.items() if v}
def delta(h):return {a:v for a in range(324) if (v:=pair(h,col(3,a)))}
def combine(*xs):
    r=defaultdict(Q)
    for x,t in xs:
        for a,v in x.items():r[a]+=v*t
    return {a:v for a,v in r.items() if v}
STARS=[col(4,a) for a in range(81)]
TORI=[]
for axes in AX[3]:
    c={}
    for pos in product(range(3),repeat=3):
        p=[0]*4
        for a,v in zip(axes,pos):p[a]=v
        c[addr(p,axes)]=1
    TORI.append(c)
PER=STARS+TORI
def periods(f):return [pair(f,c) for c in PER]
def radius(g):return max(map(abs,g.values()),default=Q(0))
def centered(v):return v-(v+Q(1,2)).numerator//(v+Q(1,2)).denominator

def main():
    checks=[]
    for fn in ['mixed-pair-certificates.json','uniform-boundary-certificates-v2.json','changed-uniform-probes.json','mixed-new-cut-hostile.json']:
        data=json.loads((OUT/fn).read_text());data=[data] if type(data) is dict else data
        for r in data:
            base=decode(r['base']);g=decode(r['g']);h=decode(r['h'])
            if fn in ['changed-uniform-probes.json','mixed-new-cut-hostile.json']:base={a:v*Q(r['scale']) for a,v in base.items()}
            if g!=combine((base,1),(delta(h),1)) or periods(g)!=periods(base):raise ArithmeticError('independentfull85/324 certificate '+r['name'])
            if radius(g)!=Q(r['exact_upper']):raise ArithmeticError('independent declared exactnorm')
            if r['global_modular_optimum_proved']:
                c=decode(r['dual_cycle'])
                if boundary(c,3) or any(v.denominator!=1 for v in c.values()) or abs(centered(pair(base,c)))/sum(abs(v) for v in c.values())!=radius(g):raise ArithmeticError('independent globalmodular discoverydual')
            checks.append(r['name'])
    for fpath in OUT.glob('native-changed-construction-*.json'):
        r=json.loads(fpath.read_text());f=decode(r['f']);g=decode(r['g']);h=decode(r['h']);J=decode(r['J']);c=decode(r['lower_cycle'])
        if any(v.denominator!=1 for v in list(J.values())+list(c.values())) or boundary(c,3):raise ArithmeticError('native integrality/dual closure')
        if g!=combine((f,1),(delta(h),1),(J,1)):raise ArithmeticError('independent every324nativeequation')
        if any((a-b).denominator!=1 for a,b in zip(periods(f),periods(g))):raise ArithmeticError('independent native85periods')
        if abs(centered(pair(f,c)))/sum(abs(v) for v in c.values())!=radius(g):raise ArithmeticError('global centered modular dual')
        checks.append(fpath.name)
    P=matrix(QQ,[[c.get(a,0) for a in range(324)] for c in PER])
    b0,b1=STARS[:2];L=sorted(set(b0)-{4});R=sorted(set(b1)-{4})
    phase=matrix(QQ,85,14,lambda i,j:PER[i].get((L+R)[j],0)*(b0[(L+R)[j]] if j<7 else -b1[(L+R)[j]]))
    constraints=matrix(QQ,[[1]*7+[-1]*7,[int(a==0) for a in L]+[-int(a==8) for a in R]])
    domain=constraints.right_kernel().basis_matrix().transpose()
    rank=(phase*domain).rank()
    uniform=matrix(QQ,85,2,lambda i,j:sum(PER[i].get(a,0)*(b0[a] if j==0 else b1[a]) for a in (L if j==0 else R))/QQ(7))
    if rank!=12 or P.rank()!=84 or uniform.rank()!=2:raise ArithmeticError('actualphase/fullperiod ranks')
    constraints_dict=dict(schema='Theory361Work2FullExactConstraints-v1',automatic_promotions=0,all85_period_rows=[[[a,int(v)] for a,v in c.items()] for c in PER],all324_primitive_equation_rows=[[[a,int(v)] for a,v in col(3,c).items()] for c in range(324)],cochain_count=324,primitive_count=486,period_row_count=85,period_rank=84,mixed_domain_constraints=[list(map(int,row)) for row in constraints],mixed_domain_basis=[[str(v) for v in row] for row in domain],mixed_phase_rank=rank)
    (OUT/'full-constraints.json').write_text(json.dumps(constraints_dict,indent=2)+'\n')
    r=dict(schema='Theory361IndependentWork2Check-v1',automatic_promotions=0,independent_incidence=True,imports_predecessor_native_modules=False,exact_certificate_count=len(checks),checked=checks,actual_full85_period_rank=84,actual_mixed_sign_phase_rank=12,actual_uniform_phase_rank=2,formal_verification=False)
    (OUT/'independent-work2-check.json').write_text(json.dumps(r,indent=2)+'\n');print('independent exactnative certificates',len(checks),'periodrank84 mixedphase12')
if __name__=='__main__':main()
