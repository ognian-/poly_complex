from sage.all import *
import json,pathlib,itertools
P=pathlib.Path(__file__).parent;pairs=list(itertools.combinations(range(10),2));rows=[]
def arr(M):return[list(map(int,r))for r in M.rows()]
D=matrix(ZZ,100,65);S=matrix(ZZ,100,45)
for k in range(10):D[10*k+k,10+k]=-1
for t,(a,b)in enumerate(pairs):D[10*a+b,20+t]=-1;D[10*b+a,20+t]=-1;S[10*a+b,t]=1
for old in json.load(open('campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'))['rows']:
 F=matrix(ZZ,old['Frobenius_H1_power_basis_matrix']);P1=matrix(ZZ,65);P2=matrix(ZZ,100);H=matrix(ZZ,65,45);W=matrix(ZZ,old['integral_H2_fixed_operator'])+old['prime']*identity_matrix(ZZ,45)
 for i in range(10):
  for k in range(10):P1[k,i]=F[k,i];P1[k,10+i]=binomial(F[k,i],2);P1[10+k,10+i]=F[k,i]**2
  for t,(a,b)in enumerate(pairs):P1[20+t,10+i]=F[a,i]*F[b,i]
 for t,(i,j)in enumerate(pairs):
  for k in range(10):P1[k,20+t]=F[k,i]*F[k,j];P1[10+k,20+t]=2*F[k,i]*F[k,j];H[10+k,t]=-F[k,i]*F[k,j]
  for q,(a,b)in enumerate(pairs):P1[20+q,20+t]=F[a,i]*F[b,j]+F[b,i]*F[a,j];H[20+q,t]=-F[b,i]*F[a,j]
 for i in range(10):
  for j in range(10):
   for a in range(10):
    for b in range(10):P2[10*a+b,10*i+j]=F[a,i]*F[b,j]
 assert D*P1==P2*D
 assert P2*S-S*W==D*H
 assert D.rank()==55 and 65-D.rank()==10 and 100-D.rank()==45
 no_binom=matrix(ZZ,H)
 for k in range(10):no_binom[10+k,:]=0
 defect=P2*S-S*W-D*no_binom
 rows.append(dict(prime=old['prime'],degree1_basis=['g'+str(i)for i in range(10)]+['binom(g'+str(i)+',2)'for i in range(10)]+['g'+str(i)+'g'+str(j)for i,j in pairs],degree2_basis=[[i,j]for i in range(10)for j in range(10)],degree1_Frobenius=arr(P1),degree2_Frobenius=arr(P2),differential=arr(D),exterior_section=arr(S),exterior_Frobenius=arr(W),retained_homotopy=arr(H),chain_map_identity=True,homotopy_identity=True,omit_binomial_defect_rank=int(defect.rank()),nonzero_mod2_defect_entries=sum(int(x%2!=0)for x in defect.list()),cohomology_ranks=[10,45],degree_ge3_not_modeled_by_finite_subcomplex=True))
(P/'cm11-bar-matrices-v1.json').write_text(json.dumps(dict(rows=rows,carry_hostile=dict(binomial_at_0=0,binomial_at_1=0,binomial_at_2=1,mod2_coordinate_function_does_not_descend=True),automatic_promotions=0),indent=2));print([(r['prime'],r['omit_binomial_defect_rank'],r['nonzero_mod2_defect_entries'])for r in rows])
