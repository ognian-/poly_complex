"""Independent cubic calculation: enumerate the entire F3 monomial frame.

The recurrence is coded from the first three derivatives of F^(-h), with the
exact curved germ's cubic coefficient, and no author jet code or matrix input.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from itertools import product
import json,time

D=Path(__file__).resolve().parent;R=D.parents[2];t0=time.monotonic()
path='campaign-code/theory427/root/octic-projected-ideals-output-v1.json'
data=(R/path).read_bytes();packet=json.loads(data)
P=PolynomialRing(QQ,'a');K=NumberField(P.gen()**4+2,'a');a=K.gen()
P=PolynomialRing(K,'z');E=K.extension(P.gen()**2-a*a*P.gen()-1,'z');a=E(a)
polys=[{tuple(e):E(c)for e,c in row['full_primitive_polynomial']}for row in packet['cycle_equations']]
coeffs={m:vector(E,[p.get(m,0)for p in polys])for m in set().union(*(set(p)for p in polys))}
zero=zero_vector(E,64)
def rational_matrix(rows):
    if not rows:return matrix(QQ,0,64)
    out=[]
    for row in rows:
        expanded=[]
        for c in row:
            cc=(list(E(c))+[K(0)]*2)[:2]
            expanded.append(sum([(list(K(a))+[QQ(0)]*4)[:4]for a in cc],[]))
        out.extend([[expanded[j][q]for j in range(64)]for q in range(8)])
    return matrix(QQ,out)
def functional(m,h,i,j):
    b=list(m);b[0]+=4*i;b[1]+=4*i;b[3]+=4*j;b[4]+=4*j
    ell=h+i+j;c=QQ(1)
    for r in range(6):
        if b[r]%8==7:return zero
        while b[r]>=8:
            c*=QQ(b[r]-7)/(8*([1,1,-1,1,1,-1][r])*(ell-1))
            b[r]-=8;ell-=1
    if ell!=3:return zero
    return c*coeffs.get(tuple(6-v for v in b),zero)
frame=[];counts={}
for h in [1,2]:
    monomials=list(IntegerVectors(8*h-6,6,max_part=6));counts[str(h)]=len(monomials)
    for m in monomials:
        vals={(i,j):functional(m,h,i,j)for n in range(1,4)for i in range(n+1)for j in [n-i]}
        if any(vals.values()):frame.append((h,tuple(m),vals))
assert counts=={'1':21,'2':2667}
reports=[]
for k in [QQ(1),QQ(2),QQ(-1),QQ(1)/2,QQ(3)]:
    kap=-(1+a*a*k)/(1-a*a*k);c3=QQ(11)/192*kap*(1-kap*kap)
    rows=[[],[],[]];straight=[]
    for h,m,v in frame:
        r1=-h*(v[1,0]+kap*v[0,1])
        r2=QQ(h*(h+1))/2*(v[2,0]+2*kap*v[1,1]+kap*kap*v[0,2])
        r3straight=-QQ(h*(h+1)*(h+2))/6*(v[3,0]+3*kap*v[2,1]+3*kap*kap*v[1,2]+kap**3*v[0,3])
        r3=r3straight-h*c3*v[0,1]
        for i,row in enumerate([r1,r2,r3]):
            if row:rows[i].append(row)
        if r3straight:straight.append(r3straight)
    mats=[rational_matrix(r)for r in rows]
    ranks=[int(mats[0].rank()),int(mats[0].stack(mats[1]).rank()),int(mats[0].stack(mats[1]).stack(mats[2]).rank())]
    assert ranks==[14,14,24]
    cum=mats[0].stack(mats[1]).stack(mats[2])
    vk=[]
    for mode in [0,1]:
        weights={'A':1,'B':0,'C':k,'D':-k}if mode==0 else {'A':0,'B':1,'C':k,'D':k}
        vk.append(vector(QQ,[QQ(row['weight'])*weights[row['label']]for row in packet['cycle_equations']]))
    assert all(cum*v==0 for v in vk)
    wrong=mats[0].stack(mats[1]).stack(rational_matrix(straight))
    assert any(wrong*v!=0 for v in vk)
    reports.append(dict(k=str(k),coefficient_constraint_ranks=ranks,class_kernel_dimensions=[36-n for n in ranks],
                        cubic_curvature=str(c3),straight_tangent_constraint_rank=int(wrong.rank()),
                        straight_tangent_rejects_at_least_one_actual_Vk=True))
    print(reports[-1],flush=True)
out=dict(schema='Theory428IndependentFullF3CubicJets-v1',status='PASS',
    frame_monomial_counts=counts,nonzero_frame_tests=len(frame),changed_k_values=reports,
    source=dict(path=path,bytes=len(data),sha256=sha256(data).hexdigest()),
    branch_source='theory294-hodge.md, exact cubic of r(t)=kappa*r(s)',
    method='First three F^(-h) derivatives with full central F3 frame, signed exact pole reduction and socle functional',
    finite_jet_only=True,no_algebraicity_from_jets=True,no_author_jet_code_imported=True,
    elapsed_seconds=float(round(time.monotonic()-t0,3)),automatic_promotions=0)
(D/'independent-cubic-jets-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',elapsed_seconds=out['elapsed_seconds'])))
