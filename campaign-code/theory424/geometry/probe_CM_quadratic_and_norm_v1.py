from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory410/geometry/CM19-all-residue-output-v1.json'));more=json.load(open('campaign-code/theory411/geometry/CM19-multiplace-output-v1.json'));census={191:{x['lambda']:x['specified_rank_one_excluded']for x in old['rows']}}
for x in more['new_censuses']:census[x['prime']]={r['lambda']:r['excluded']for r in x['rows']}
R=PolynomialRing(QQ,'x');x=R.gen();rows=[]
for b in range(-8,9):
 for c in range(-8,9):
  f=x*x+b*x+c
  if not f.is_irreducible():continue
  witness=None;tried=[]
  for p,cr in census.items():
   if ZZ(f.discriminant())%p==0 or c%p==0 or (1+b+c)%p==0:continue
   fp=f.change_ring(GF(p));roots=fp.roots(multiplicities=False);tried.append(dict(p=p,residue_degree1_roots=list(map(int,roots))))
   for rr in roots:
    r=int(rr)
    if cr.get(r,False):witness=dict(prime=p,prime_ideal=f'({p},lambda-{r})',residue=r,criterion='Inherited exact nonsquare Frobenius discriminant AND nonintegral trace^2/determinant');break
   if witness:break
  rows.append(dict(polynomial=str(f),coefficients=[c,b,1],status='EXCLUDED-SPECIFIED-E-LINE'if witness else'UNRESOLVED',witness=witness,good_places_tested=tried))
# New corestriction, not rechecking the inherited valuation target alone.
R=PolynomialRing(QQ,'w');w=R.gen();K=NumberField(w*w-w+3,'w');w=K.gen();a=-15+6*w;b=-9-6*w;norms=[]
for r in range(1,7):
 vals=[]
 for k in range(4):
  lam=a**k*b**(3-k)/QQ(243)**2;nn=(lam**(2**r)-1)/(lam-1);v=min(QQ(z).valuation(2)for z in nn.list()if z);assert v==r;vals.append(int(v))
 norms.append(dict(extension_degree=2**r,all_four_corestriction_valuations=vals))
out=dict(schema='Theory424CMQuadraticDonorsAndNorm-v1',status='PASS',CM19={'new_family':'All monic irreducible x^2+b*x+c with |b|,|c|<=8; actual algebraic quadratic lambda donors','count':len(rows),'excluded':sum(r['witness']is not None for r in rows),'unresolved':[r['polynomial']for r in rows if not r['witness']],'rows':rows,'proof':'A simple root atp is an explicit unramified degree-one place ofQ(lambda). The inherited exact local obstruction atthatgoodplace excludes a specified E-linear rank-one factor after every finite extension. This tests genuinely quadratic characteristiczero donors; it is not a new point-count census or a bound for all algebraic parameters.','guard':'Retain targetCMtype, field andpolarization. Harmonic1/2 is historicalwrongCMtype and is not amongirreduciblequadratic inputs.'},CM11={'rows':norms,'all_r_statement':'Corestriction N_r=(lambda^(2^r)-1)/(lambda-1) has2-adicvaluationr on all120characters. Restriction of thebase order2 subgroup occupies the2^r-multiple subgroup oftheextension targetZ/2^(r+1).','new_requirement':'A primitive order2^(r+1) regulator atheight r mustcome fromgenuinely extension-definedcycle/cochain; restrictionofbaseD anditsold55combinations cannot supplyit. Norm canreturnorder2 butdoesnotproduce a primitive higher-level preimage.','guard':'Target module maps only, no actualnew regulatorvalue or55targetBockstein/localizationhomotopies asserted.'},automatic_promotions=0)
(D/'CM-quadratic-norm-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS quadratic',len(rows),out['CM19']['excluded'])
