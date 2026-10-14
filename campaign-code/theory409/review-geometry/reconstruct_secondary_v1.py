from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
D=Path('campaign-code/theory409/geometry');O=Path('campaign-code/theory409/review-geometry');read=lambda p:json.loads(Path(p).read_text());out={}
# Character counts with a norm-compatible generator chosen at the start, rather
# than the producer's later discrete-log relabelling between two generators.
p=229;FF=GF(p*p,'b');gg=FF.multiplicative_generator();g1=gg**(p+1);E=CyclotomicField(19,'z');zz=E.gen();roots2={gg**((p*p-1)//19*j):j for j in range(19)};roots1={g1**((p-1)//19*j):j for j in range(19)}
rows=[]
for lam in [95,135]:
 assert (FF(lam)**2-lam+1)==0
 traces=[]
 for n in [1,2]:
  base=list(map(FF,GF(p))) if n==1 else FF;roots=roots1 if n==1 else roots2;power=(p**n-1)//19;counts=[0]*19
  for t in base:
   v=t*(1-t)**18*(1-lam*t)
   if v:counts[roots[v**power]]+=1
  traces.append(-sum(counts[j]*zz**j for j in range(19)))
 tr,tr2=traces;det=(tr*tr-tr2)/2;disc=tr*tr-4*det;ratio=tr*tr/det
 assert det==229 and not disc.is_square() and not ratio.is_integral()
 rows.append(dict(lambda_residue=lam,trace=str(tr),determinant=str(det),discriminant_square=False,trace_square_over_det_integral=False))
out['CM19']=dict(rows=rows,scope='two specified equianharmonic donors, E-linear rankone factor after any finite extension; not all donors')
# Original labels reconstructed as modular integers and exact modular Newton
# steps, independently of the original p-adic implementation and precision API.
p=4177;mod=p**32;Zm=Zmod(mod);Q=PolynomialRing(QQ,'w');w=Q.gen();models=read('campaign-code/theory401/geometry/section-short-fields-v1.json');old=read('campaign-code/theory402/geometry/k3-ordered-output-v1.json');emit=read(D/'conic-joint-padic-family-output-v1.json');T=PolynomialRing(Zm,'t');t=T.gen();checks=[]
for row,expect in zip(old['ordered_sections'],emit['rows']):
 model=models[row['model']];f=Q(model['g_polynomial']);fm=f.change_ring(Zm);g=Zm(row['g_residue']);assert gcd(int(fm.derivative()(g)),p)==1
 for j in range(7):g-=fm(g)/fm.derivative()(g)
 c=Zm(row['c_residue']);assert gcd(int(3*c*c),p)==1
 for j in range(7):c-=(c**3-g*g)/(3*c*c)
 assert fm(g)==0 and c**3==g*g
 cs={n:c**v['c_power']*Q(v['g_polynomial']).change_ring(Zm)(g)for n,v in model['coordinates'].items()};cs.update(c=c,g=g)
 secA=cs['a']*t*t+cs['b']*t+c;secB=cs['d']*t**3+cs['e']*t*t+cs['f']*t+g
 assert secB**2-secA**3==t*(t*t-1)*(t*t-4)
 assert int(g)==int(expect['g_mod_p32'])%mod and int(c)==int(expect['c_mod_p32'])%mod
 checks.append(dict(model=row['model'],g_residue=row['g_residue'],c_residue=row['c_residue'],exact_mod_p32_identity=True))
out['joint_padic']=dict(rows=checks,common_field='Q4177 by simple-root Hensel uniqueness',complex_place_not_supplied=True)
# Exact actual constant-section check, not a claim about rational sections.
oldp=read('campaign-code/theory406/geometry/conic-jacobian-output-v1.json');F=GF(4177);R=PolynomialRing(F,names=('lam','t','u','z','w'));lam,t,u,z,w=R.gens();result=[]
for row in oldp['rows']:
 eq=[]
 for n in ['Q0','Q1']:
  poly=R(row[n]);eq += [poly.coefficient({lam:j})for j in range(poly.degree(lam)+1)]
 verdict=[R.ideal(eq+[v-1]).is_one()for v in [t,u,z,w]];assert all(verdict);result.append(dict(pair=row['pair'],four_unit_ideals=verdict))
out['old_pencil_constant_sections']=result
# Exact A5 graded exterior operators, with no identification of a chain-level
# syntomic complex or of the original rank10 C11 object.
M=matrix(GF(3),read('campaign-code/theory406/geometry/A5-derham-output-v1.json')['rows'][0]['F']);dims=[]
for d in range(5):
 ix=list(combinations(range(4),d));W=matrix(GF(3),len(ix),len(ix),lambda i,j:M.matrix_from_rows_and_columns(ix[i],ix[j]).det());dims.append(int((identity_matrix(GF(3),len(ix))-W).nullity()))
assert dims==[1,0,0,0,0];out['A5_1minusF_nullities']=dims
# Whole Koszul contraction, stronger than comparison of ranks alone.
F=GF(5);identities=[]
for d in range(6):
 src=list(combinations(range(5),d));nxt=list(combinations(range(5),d+1));prev=list(combinations(range(5),d-1))if d else []
 def exterior_degree(i):
  a=list(combinations(range(5),i));b=list(combinations(range(5),i+1));A=zero_matrix(F,len(b),len(a))
  for j,I in enumerate(a):
   if 0 not in I:A[b.index((0,)+I),j]=1
  return A
 def contraction_degree(i):
  a=list(combinations(range(5),i));b=list(combinations(range(5),i-1))if i else [];A=zero_matrix(F,len(b),len(a))
  for j,I in enumerate(a):
   if 0 in I:A[b.index(I[1:]),j]=1
  return A
 A=contraction_degree(d+1)*exterior_degree(d)
 if d:A+=exterior_degree(d-1)*contraction_degree(d)
 assert A==identity_matrix(F,len(src));identities.append(True)
out['torus_local_system_contracting_homotopy']=identities
out['scope_guards']=['No global W Ext increase, universal conductor hull, full H2 monodromy, etale detector, original Work2 marking, full syntomic comparison, or full CM donor classification.','Cubic degree2 exclusion is a written minimal-degree plus residual-plane proof using the completed no-plane input.','CM15 donor pushforward and Fermat Albanese obstruction are written geometric proofs, not arbitrary cycle exclusions.']
(O/'secondary-reconstruction-output-v1.json').write_text(json.dumps(dict(schema='Theory409SecondaryIndependentChecks-v1',status='PASS',automatic_promotions=0,checks=out),indent=2)+'\n');print('PASS CM19, all8 exactmodp32, three pencils, A5 exterior, and Floer local-system contracting homotopy')
