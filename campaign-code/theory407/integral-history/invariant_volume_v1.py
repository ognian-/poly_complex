from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/signed_composition_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('def pwr(')],ns);C=ns['C'];verts=list(product(range(3),repeat=4));b=json.load(open(D/'work2-next-branch-v1.json'));G=[tuple(z['translation'])for z in b['all81_deck_stabilizers']if z['weight_preserving']];H3=[tuple((a*x)%3 for x in next(g for g in G if any(g)))for a in range(3)]
def orb(k,H):
 cells=[(v,I)for v in verts for I in combinations(range(4),k)];left=set(range(len(cells)));oo=[]
 while left:
  j=min(left);v,I=cells[j];o=sorted({C.cell_address(tuple((v[i]+h[i])%3 for i in range(4)),I)for h in H});left.difference_update(o);oo.append(o)
 M=matrix(ZZ,len(cells),len(oo))
 for j,o in enumerate(oo):
  for i in o:M[i,j]=1
 return M,oo
rows=[]
for H in [H3,G]:
 Q={k:orb(k,H)for k in [1,2,3]};Ds={}
 for k in [1,2]:
  delta=ns['bdy'](k+1,[1]*4).T;Bk,ok=Q[k];Bn,on=Q[k+1];DH=matrix(ZZ,[[sum(delta[o[0],i]for i in oo)for oo in ok]for o in on]);assert delta*Bk==Bn*DH;Ds[k]=DH
 d1,d2=Ds[1],Ds[2];assert d2*d1==0;Z=d2.right_kernel_matrix().T;CC=matrix(ZZ,Z.solve_right(d1));S,U,V=CC.smith_form();rank=CC.rank();diag=[abs(int(a))for a in S.diagonal()if a];assert all(a==1 for a in diag)
 reps=Z*U.inverse()[:,rank:];assert reps.ncols()==6 and d2*reps==0
 norms=[max(abs(v)for v in c)for c in reps.columns()];Lbound=sum(norms)/2;bdnorm=max(sum(abs(v)for v in row)for row in d1.rows());bound=bdnorm/2+Lbound
 rows.append({'group_order':len(H),'quotient_coboundary1':[[int(v)for v in r]for r in d1.rows()],'quotient_coboundary2':[[int(v)for v in r]for r in d2.rows()],'integral_H2_representatives':[[int(v)for v in r]for r in reps.rows()],'primitive_H2_basis_smith':diag,'cohomology_rank':6,'basis_supnorms':list(map(int,norms)),'lifting_volume_upper_bound':str(Lbound),'boundary_l1_operator_norm':str(bdnorm),'source_filling_sup_error_bound_plus_epsilon':str(bound),'proof':'Choose eachcoefficientof an integralH2basis in[-1/2,1/2] torepresentthecohomologicaltorus. ThenL2<=half sumsupnorms. Sourceintegralcohomologicalfillinglemma giveshalfboundarynorm+L2+epsilon. Orbit-suminclusion isisometric oncochainlInfinity, sooutput isactualH-invariantintegral486filler forinvariantinputmeetingintegralcoboundaryguard.','qualification':'Explicitupperbound, notoptimalL2. Itboundsdistance toinputf, nottheabsolute normofanarbitraryHermitefiller.'})
 print('group',len(H),'norms',norms,'L',Lbound,'sourcebound',bound,flush=True)
out={'schema':'Theory407ActualInvariantLiftingVolumeBounds-v1','rows':rows,'source':'2610.02987 chainext.tex integralcohomologicalfillings proposition956-1029','hypothesis':'InputrealH-invariant2cochain hasintegercoboundary whichisoriginalintegercoboundary; completed406saturation makesitintegerquotientcoboundary.','hostile':'Arbitraryinteger3target withnointegralfiller cannotinvokelemma; finitebasisbound doesnotgiveglobalequivariantlinearsection onnoninvarianttargets.','automatic_promotions':0}
(D/'invariant-volume-v1.json').write_text(json.dumps(out,indent=2)+'\n')
