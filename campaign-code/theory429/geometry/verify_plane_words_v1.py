from sage.all import *
from pathlib import Path
from itertools import product
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,'a');K=NumberField(R.gen()**4+2,'a');a=K.gen();R=PolynomialRing(K,'z');E=K.extension(R.gen()**2-a*a*R.gen()-1,'z');z=E.gen();a=E(a);R=PolynomialRing(E,'r');L=E.extension(R.gen()**2-z,'r');r=L.gen();zz=L(z)
seeds=json.load(open(D/'octic-moving-planes-output-v1.json'))['basis'];out=json.load(open(D/'plane-joint-closure-output-v2.json'));triples=list(product(range(8),repeat=3));zpow=[zz**i for i in range(8)];rows=[]
for ni,(word,poly)in enumerate(zip(out['transport_words'],out['basis'])):
 w={tuple(c['root_exponents']):QQ(c['coefficient'])for c in seeds[word['seed']]['plane_weights']}
 for name,j in word['actions']:
  axis=0 if j<2 else 1;typ=j%2;nw={}
  for inds,c in w.items():
   aa=inds[axis]
   bb=(aa+2 if typ==0 else -aa-1)if name=='left-fiber'else(aa+(2 if aa%2==0 else -2)if typ==0 else aa+(-1 if aa%2==0 else 1))
   jj=list(inds);jj[axis]=bb%8;nw[tuple(jj)]=c
  w=nw
 terms=[(e,L(E(c))/r**(e[1]+e[4]+e[5]+3))for e,c in poly]
 for aa,bb,cc in triples:
  want=-sum(c*zpow[(-aa*(e[1]+1)-bb*(e[4]+1)-cc*(e[5]+1))%8]for e,c in terms)/ZZ(512)**2
  assert want==w.get((aa,bb,cc),0),(ni,aa,bb,cc,want,w.get((aa,bb,cc),0))
 rows.append(dict(basis_index=ni,transport_word=word,plane_weights=[dict(root_exponents=list(inds),coefficient=str(c))for inds,c in sorted(w.items())],weight_sum=str(sum(w.values())),full_inverse_Fourier_checks=512))
 print('verified',ni,time.time()-start,flush=True)
(D/'plane-transport-word-validation-v1.json').write_text(json.dumps(dict(status='PASS',basis_count=36,rows=rows,checks=36*512,guard='Actual transported rational weights match every joint-closure determinant polynomial. Primitive normalization and root-cover/left-action distinctions remain.',automatic_promotions=0),indent=2)+'\n')
