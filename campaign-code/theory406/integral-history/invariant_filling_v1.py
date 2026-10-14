from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/signed_composition_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('def pwr(')],ns);C=ns['C'];delta=ns['bdy'](3,[1]*4).T
b=json.load(open(D/'work2-next-branch-v1.json'));old=json.load(open('campaign-code/theory405/integral-history/work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,b['global_interval']))/2
v=vector(QQ,[(P(a)-P(c))(mid)for a,c in zip(b['full324'],old['full324'])]);den=lcm(x.denominator()for x in v);v=vector(ZZ,den*v)
G=[tuple(z['translation'])for z in b['all81_deck_stabilizers']if z['weight_preserving']];nonzero=next(g for g in G if any(g));groups=[[tuple((a*x)%3 for x in nonzero)for a in range(3)],G];verts=list(product(range(3),repeat=4))
def orbitmatrix(k,H):
 cells=[(v,I)for v in verts for I in combinations(range(4),k)];remaining=set(range(len(cells)));orbits=[]
 while remaining:
  j=min(remaining);v,I=cells[j];o=sorted({C.cell_address(tuple((v[i]+h[i])%3 for i in range(4)),I)for h in H});remaining.difference_update(o);orbits.append(o)
 M=matrix(ZZ,len(cells),len(orbits))
 for j,o in enumerate(orbits):
  for i in o:M[i,j]=1
 return M,orbits
out=[]
for H in groups:
 B2,O2=orbitmatrix(2,H);B3,O3=orbitmatrix(3,H);DH=matrix(ZZ,[[sum(delta[o[0],i]for i in oo)for oo in O2]for o in O3]);assert delta*B2==B3*DH
 smith=[abs(x)for x in DH.smith_form()[0].diagonal()if x];assert all(x==1 for x in smith)
 z=vector(ZZ,[sum(v[i]for i in o)for o in O3]);target=B3*z
 HH,U=DH.T.hermite_form(transformation=True);rank=DH.rank();coords=HH[:rank,:].T.solve_right(z);assert all(x in ZZ for x in coords);f=U[:rank,:].T*coords;assert delta*B2*f==target
 out.append({'group':H,'order':len(H),'quotient_shapes':[B2.ncols(),B3.ncols()],'rank':rank,'nonzero_smith':list(map(int,smith)),'averaged_sum_target':list(map(str,target)),'invariant_integral_filler':list(map(str,B2*f)),'filler_l1':str(sum(abs(a)for a in B2*f)),'all_coefficients_integral':True,'no_division_by_group_order':True})
r={'schema':'Theory406TranslationInvariantIntegralFillers-v1','actual_next_wall':b['global_interval'],'difference_denominator':str(den),'subgroups':out,'theorem':'For each displayed translation subgroup H, every H-invariant integral coboundary in the original324 lattice has an H-invariant integral486 filler. DH has all nonzero Smith factors1, so its rational image is saturated; averaging overQ places any invariant original coboundary in that rational image. Saturation supplies an integral preimage without division in the final filler.','bound':'The displayed Hermite section provides finite receiver-dependent l1/linfinity coefficient bounds; no optimal/source lifting-volume constant asserted.','hostile':'Averaging an arbitrary integral filler may produce fractions: invariant-solvability here uses saturated DH, not the invalid general assertion that integral division by|H| is allowed. For the separate toy differential Z->Z,x->3x, target1 has rational but no integral preimage.','guards':['H is one specified subgroup of order3 or the actual metric-preserving order27 translation group.','Not a global integral G-equivariant linear section on every noninvariant target; not all group actions or full fan.','Summing the new branch over H is an explicitly changed invariant receiver, not a claim the unsummed branch has that stabilizer.'],'automatic_promotions':0}
(D/'invariant-filling-v1.json').write_text(json.dumps(r,indent=2,default=int)+'\n');print('PASS',[(r['order'],r['quotient_shapes'],r['rank'])for r in out])
