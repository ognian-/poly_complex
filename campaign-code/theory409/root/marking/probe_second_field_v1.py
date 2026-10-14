from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves'];Q=PolynomialRing(QQ,'w');gp=Q(cat[48]['field']['g_polynomial'])
gA=QQbar.polynomial_root(gp,CIF(RIF('-2.236','-2.235'),RIF('-0.170','-0.169')))
K0=CyclotomicField(12,'z12');z12=K0.gen();emb=K0.hom([QQbar.zeta(12)],QQbar)
R=PolynomialRing(K0,'G');factors=R(gp).factor();print('factors',[(f.degree(),e)for f,e in factors],time.time()-t0,flush=True)
for f,e in factors:
 val=sum(ComplexBallField(128)(emb(a))*ComplexBallField(128)(gA)**j for j,a in enumerate(f.list()))
 print('factor',f.degree(),'numeric',val,flush=True)
 if val.contains_zero(): chosen=f
L=K0.extension(chosen,'G');K=L.absolute_field('k');toL,fromL=K.structure();g=fromL(L.gen());zz=fromL(L(z12));print('field',K.degree(),time.time()-t0,flush=True)
R=PolynomialRing(K,'C');C=R.gen();fs=(C**3-g**2).factor();print('c factors',[(f.degree(),e)for f,e in fs],time.time()-t0,flush=True)
rs=(C**3-3).factor();print('r factors',[(f.degree(),e)for f,e in rs],time.time()-t0,flush=True)
# Serialize the precise tower rather than expensive compositum reduction.
out=dict(g_factor=str(chosen),Kpoly=str(K.polynomial()),g=str(g),z12=str(zz),c_factors=[str(f)for f,e in fs],r_factors=[str(f)for f,e in rs],elapsed=time.time()-t0)
(D/'second-field-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
