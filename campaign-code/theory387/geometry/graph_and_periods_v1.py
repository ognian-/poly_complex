from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
# Genuine entrywise actual graph block, source basis a,b,E0+,E0-,...,E5+,E5-.
B=diagonal_matrix(ZZ,[0,0]+[-1]*12);B[0,1]=B[1,0]=1
H=vector(ZZ,[6,2]+[-1]*12);Ds=[]
for i in range(6):
 for sign in range(2):
  v=vector(ZZ,[3,1]+[0]*12)
  for j in range(6):v[2+2*j+sign]=-1
  v[2+2*i+sign]+=3;v[2+2*i+1-sign]=-3;Ds.append(v)
assert all(Ds[2*i]+Ds[2*i+1]==H for i in range(6));assert sum(Ds[::2])==3*H
A=matrix(ZZ,[H]+Ds);G=A*B*A.transpose();assert G[0,0]==12
for i,v in enumerate(Ds):
 assert v*B*v==-12 and H*B*v==6
 for j,w in enumerate(Ds):
  expected=-12 if i==j else 18 if i//2==j//2 else 6 if i%2==j%2 else 0
  assert v*B*w==expected
basis=matrix(ZZ,[H]+Ds[:10:2]);assert basis.rank()==6
K=basis*B*basis.transpose()/6
assert all(v.denominator()==1 for v in K.list())
# Actual marked six-sheet cover chain cycles and exact harmonic periods.
n=6;S=matrix(ZZ,n,n,{((i+1)%n,i):1 for i in range(n)});I=identity_matrix(ZZ,n);Z=zero_matrix(ZZ,n)
d1=block_matrix([[S-I,Z,S**3-I,Z]]);d2=block_matrix([[Z],[S-I],[Z],[S**3-I]])
cycles=d1.right_kernel_matrix();bdcoords=matrix(ZZ,cycles.transpose().solve_right(d2).transpose());D,U,V=bdcoords.smith_form();r=bdcoords.rank();HB=matrix(ZZ,V.inverse()[r:,:]*cycles);assert HB.nrows()==14 and d1*HB.transpose()==0
K6=CyclotomicField(6);z=K6.gen();sigma=vector(K6,[z**s for s in range(6)]+[0]*18);assert sigma*d2==0
periods=HB*sigma;assert any(periods)
# Uncentered H1 sigma and any coboundary produce identical closed periods.
gauge=vector(K6,[z**i+i for i in range(6)]);assert HB*(sigma+d1.transpose()*gauge)==periods
out=dict(schema='Theory387ActualGraphAndPeriodMaps-v1',k3=dict(source_basis=['a','b']+[f'E{i}{s}'for i in range(6)for s in '+-'],pullback_rows=[list(map(int,v))for v in A.rows()],target_labels=['H']+[f'D{i}{s}'for i in range(6)for s in '+-'],full12_exceptional_columns_retained=True,pullback_gram=[list(map(int,v))for v in G.rows()],target_relations=['D_i+ +D_i-=H','sum_i D_i+=3H'],chosen_rank6_target_basis=['H','D0+','D1+','D2+','D3+','D4+'],target_rank6_gram=[list(map(int,v))for v in K.rows()],rank6_gram_determinant=int(K.det()),pullback_matrix_smith=list(map(int,basis.elementary_divisors())),projection_formula_scale=6,complete_integral_K3_basis_supplied=False,full_rank16_non_sign_pullback_supplied=False,Poincare_normalization_to_prescribed_KS_supplied=False),periods=dict(receiver='Actual regular-octagon genus2 curve and its prescribed connected unramified6cover',basepoint='Centre of marked octagon, lifted to sheet0',edge_basis='a1 sheets0..5,b1 sheets0..5,a2 sheets0..5,b2 sheets0..5',integral_H1_cycle_basis=[list(map(int,v))for v in HB.rows()],sigma_cover_cochain=list(map(str,sigma)),exact_harmonic_periods=list(map(str,periods)),reason='Unique harmonic representative of the specified deRham class has these exact closed-cycle periods by deRham comparison; no numerical point evaluation used.',actual_gauge_changed_cochain=list(map(str,sigma+d1.transpose()*gauge)),period_gauge_invariance_checked=True,smooth_to_cellular_potential='u=Delta_chi^{-1} d_chi^* alpha_Whitney; alpha_h=alpha_Whitney−d_chi u',actual_value_u_at_basepoint=None,smooth_cellular_energy_gauges_identified=False,proper_projector_denominator=6,centered_prime19_retained=True,higher_Gale_target_correspondence=False),automatic_promotions=0)
(P/'actual-graph-and-periods-v1.json').write_text(json.dumps(out,indent=2));print('PASS K3 graph rank6 determinant',K.det(),'harmonic periods',list(periods),flush=True)
