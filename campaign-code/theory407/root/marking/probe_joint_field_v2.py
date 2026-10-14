"""Bounded actual common coefficient-field construction, preserving chosen embeddings."""
from sage.all import *
from sage.rings.qqbar import number_field_elements_from_algebraics
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).parent
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'))[:2]
R=PolynomialRing(QQ,'w');w=R.gen();polys=[R(m['g_polynomial'])for m in models]
roots=[f.roots(QQbar,multiplicities=False)for f in polys]
g0=min(r for r in roots[0]if r.imag()==0 and r.real()>0)
g1=roots[1][0]
ii=QQbar.zeta(4);z3=QQbar.zeta(3);rt2=QQbar(2).sqrt()
start=time.monotonic();rows=[]
for label,algs in [('first16',[g0]),('symmetry',[g0,ii,z3,rt2]),('two-models',[g0,g1,ii,z3,rt2]),('cube',[g0,g1,(g1*g1)**(QQ(1)/3),ii,z3,rt2])]:
    K, vals, emb = number_field_elements_from_algebraics(algs, minimal=True)
    T=PolynomialRing(K,'x')
    factors=[] # Factorization deferred until a common field is available.
    row=dict(stage=label,degree=int(K.degree()),defining_polynomial=str(K.polynomial()),generator_embedding=str(emb(K.gen()).interval(ComplexIntervalField(256))),factor_degrees=factors,elapsed_seconds=time.monotonic()-start)
    rows.append(row); print(label,K.degree(),factors,flush=True)
    (D/'joint-field-progress-v2.json').write_text(json.dumps(dict(schema='Theory407JointFieldExploration-v2',rows=rows,automatic_promotions=0),indent=2)+'\n')
    if K.degree()>192:break
    if label=='cube':
        Fs=GF(4177);pr=PolynomialRing(Fs,'x');red=pr(K.polynomial());rts=red.roots(multiplicities=False)
        row['mod4177_simple_roots']=[int(x)for x in rts]
        row['good_polynomial_reduction']=all(Fs(K.polynomial().derivative()(ZZ(x)))!=0 for x in rts)
        row['coefficient_generators']=[str(v)for v in vals]
        (D/'joint-field-progress-v2.json').write_text(json.dumps(dict(schema='Theory407JointFieldExploration-v2',rows=rows,automatic_promotions=0),indent=2)+'\n')
