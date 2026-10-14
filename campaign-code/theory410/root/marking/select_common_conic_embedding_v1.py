from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves'];base=json.load(open('campaign-code/theory409/root/marking/second-field-output-v1.json'))
K0=CyclotomicField(12,'z12');zbase=K0.gen();TT=PolynomialRing(K0,'G');GG=TT.gen();L=K0.extension(sage_eval(base['g_factor'],locals=dict(G=GG,z12=zbase)),'G');K=L.absolute_field('k');toL,fromL=K.structure();k=K.gen()
Q=PolynomialRing(QQ,'w');w=Q.gen();gA=QQbar.polynomial_root(Q(cat[48]['field']['g_polynomial']),CIF(RIF('-2.236','-2.235'),RIF('-0.170','-0.169')))
C=ComplexBallField(2048);zA=QQbar.zeta(12)
def emb0(a):return sum((C(q)*C(zA)**i for i,q in enumerate(a.list())),C(0))
beta=sum((emb0(a)*C(gA)**i for i,a in enumerate(toL(k).list())),C(0))
def emb(a):return sum((C(q)*beta**i for i,q in enumerate(K(a).list())),C(0))
roots=Q(cat[0]['field']['g_polynomial']).roots(QQbar,multiplicities=False);roots.sort(key=lambda q:(q.real(),q.imag()))
T=PolynomialRing(K,'w');ww=T.gen();fac=T(cat[0]['field']['g_polynomial']).factor();out=[]
for f,e in fac:
    if f.degree()==1:
        a=-f[0]/f[1];matches=[i for i,r in enumerate(roots)if (emb(a)-C(r)).contains_zero()];assert len(matches)==1
        out.append(dict(root_index=matches[0],exact=str(a),complex_ball=str(emb(a))))
    else:print('cubic support',[i for i,q in enumerate(f)if q!=0],flush=True)
j=dict(schema='Theory410CommonConicComplexEmbedding-v1',automatic_promotions=0,status='PASS',base_degree=64,embedding='Same fixed409 second conic complex place,2048bit ball evaluations of exact roots',linear_roots=out,remaining_cubic_factors=[str(f)for f,e in fac if f.degree()==3],elapsed_seconds=time.time()-t0,guard='The selected field has only four directly split first-family roots; the cubic factors require a further explicit lift and place check.')
(D/'common-conic-embedding-output-v1.json').write_text(json.dumps(j,indent=2)+'\n');print('PASS linear rootindices',[q['root_index']for q in out],flush=True)
