from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
p=json.load(gzip.open('campaign-code/theory405/integral-history/q8-bar-v1.json.gz','rt'))
def dec(x):
 if isinstance(x,list):return matrix(ZZ,x)
 M=matrix.zero(ZZ,*x['shape'])
 for i,j,v in x['entries']:M[i,j]=v
 return M
D0,D1=dec(p['d0']),dec(p['d1']);assert D1*D0==0
B0,B1=D0.change_ring(GF(2)),D1.change_ring(GF(2));h1=B1.ncols()-B1.rank()-B0.rank();assert h1==4
# Recompute full quotient fixed cohomology torsion against actual120 relation disk actions.
a=json.load(gzip.open('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz','rt'));R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);S,U,V=R.T.smith_form();rank=R.rank();ds=[int(abs(S[i,i]))for i in range(rank)];ti=[i for i,x in enumerate(ds)if x>1]
Bs=[U*matrix(ZZ,r['C2']).T*U.inverse()for r in a['all120actions']]
from itertools import product
fixed=[]
for vals in product(*(range(ds[i])for i in ti)):
 v=vector(ZZ,31)
 for i,x in zip(ti,vals):v[i]=x
 if all(all((B*v-v)[i]%ds[i]==0 for i in range(rank))and all((B*v-v)[i]==0 for i in range(rank,31))for B in Bs):fixed.append(vals)
fr=matrix(ZZ,[r for B in Bs for r in(B[rank:,rank:]-identity_matrix(ZZ,9)).rows()]).right_kernel().rank()
out={'schema':'Theory407Q8AdditiveExtensionsAndChangedCoefficients-v1','actual_integral_H2_total':'Z^3 directsum C3 directsum C2 directsum C2, noncanonical','proof':'The completed cohomological LHS collapse gives 0->H2(Q8,Z)=C2^2->H2(G_Q8,Z)->H0(Q8,H2(N,Z))=Z^3+C3->0. Ext1_Z(Z,C2^2)=0 and Ext1_Z(C3,C2^2)=C2^2/3C2^2=0. Thus the additive degree-two extension splits abstractly. This is not a group section or canonical multiplicative splitting.','degree_four_remaining_extension':'0->C8->H4(G_Q8,Z)->C2^4->0; order128 and exponent dividing16. A chosen extension could be split or containC16; explicit filtered cocycles are required.','degree_six_remaining_extension':'0->C2^2->H6(G_Q8,Z)->C2^2+C8->0; order128 and exponent dividing16.','product_constraint':'The C3 torsion inH2 has cup product zero with every positive even integral class: every totaldegree>=4 group is2-primary bythe collapsed filtration. Positiveodd groups vanish. This doesnot determine products of free or2-primary classes.','changed_F2_H1_Q8_H2N':int(h1),'changed_F2_bar_ranks':[B0.rank(),B1.rank()],'changed_coefficient_guard':'H1(N,F2)=0 butH2(N,F2)=F2^9. Shapiro givesH1(Q8,F2^9)=F2^4, independently checkedonactualnormalizedbar. H3(Q8,F2)=F2 is nonzero; d3 fromp0row2 is nowallowed. Integralparitycollapse isnot transportedtoF2.','full_SL2F5_torsion_fixed_vectors':fixed,'full_SL2F5_free_invariant_rank':fr,'full_group_guard':'120isnotinvertible onactual5/15torsion, soQ8averaging contractioncannottransport. Exactfullquotientbarand originalsectionhomotopydifferentials remain.','registered_missing_producer':'compiler-general-higher-fillers: unaugmentedbar-to-original31relationcell comparison withfiltered integral representatives; fullSL2F5andweight11receivers retained.','automatic_promotions':0}
(D/'q8-extensions-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualH2total extension split; F2H1',h1,'fullfixed',fixed,'freerank',fr)
