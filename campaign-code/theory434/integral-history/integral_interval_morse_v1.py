"""Actual259-basis Gysin: integral filtered Schur reduction and changed cochain interval."""
from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;R=D.parents[2];O=R/'campaign-code/theory432/integral-history'
src=(O/'gysin_integral_v1.py').read_text();ns={'__file__':str(O/'gysin_integral_v1.py')};exec(src[:src.index('checks=[]')],ns)
bb,F,base,ds,dt,hs,ps,ff,cup,ms,counts=[ns[k]for k in['bb','F','base','ds','dt','hs','ps','ff','cup','ms','counts']]
dims=[len(bb[k])for k in range(5)];Id={k:identity_matrix(ZZ,dims[k])for k in range(5)}
def mat(fun,k,outdim):return matrix(ZZ,[fun(k,vector(ZZ,Id[k].column(i)))for i in range(dims[k])]).T if dims[k] else matrix(ZZ,outdim,0)
d={k:mat(ds,k,dims[k+1]if k<4 else 0)for k in range(5)};h={k:mat(hs,k,dims[k-1]if k else 0)for k in range(5)};proj={k:mat(ps,k,dims[k])for k in range(5)}
weights={k:[(int(a[1]).bit_count()if a[0]=='t'else dict(u=2,e=2,v=4)[a[0]])for a in bb[k]]for k in range(5)}
def filt(M,wi,wo):return all(wo[i]<=wi[j]for(i,j),x in M.dict().items()if x)
for k in range(5):
 assert proj[k]**2==proj[k] and proj[k].rank()==[1,4,6,84,0][k]
 assert Id[k]-proj[k]==(d[k-1]*h[k]if k else zero_matrix(ZZ,dims[k]))+(h[k+1]*d[k]if k<4 else zero_matrix(ZZ,dims[k]))
 assert filt(proj[k],weights[k],weights[k]);assert k==0 or filt(h[k],weights[k],weights[k-1]);assert k==4 or filt(d[k],weights[k],weights[k+1])
# Changed unimodular basis inside each weight block forces genuinely nondiagonal Schur data.
U={k:identity_matrix(ZZ,dims[k])for k in range(5)}
for k in range(5):
 for wt in sorted(set(weights[k])):
  ix=[i for i,w in enumerate(weights[k])if w==wt]
  for a,b in zip(ix[::2],ix[1::2]):U[k][a,b]=3
 assert abs(U[k].det())==1 and filt(U[k],weights[k],weights[k]) and filt(U[k].inverse(),weights[k],weights[k])
nd={k:U[k+1].inverse()*d[k]*U[k]for k in range(4)};nh={k:U[k-1].inverse()*h[k]*U[k]for k in range(1,5)};np={k:U[k].inverse()*proj[k]*U[k]for k in range(5)}
for k in range(5):assert Id[k]-np[k]==(nd[k-1]*nh[k]if k else zero_matrix(ZZ,dims[k]))+(nh[k+1]*nd[k]if k<4 else zero_matrix(ZZ,dims[k]))
# Gysin d(v_i)=omega: pivot v0,omega has A=1, Schur survivors vj-v0.
changed=base(3,('v',17))+2*base(3,('v',36))-4*base(3,('v',0));assert ds(3,changed)[0]==-1;red=ps(3,changed);assert ds(3,red)==0 and red==base(3,('v',17))+2*base(3,('v',36))-3*base(3,('v',0))
# Noncommutative interval I with d u0=h,d u1=-h is integral. T sends actual t1 to a changed target vertex cochain.
T={k:zero_matrix(ZZ,counts[k-1]if 1<=k<=4 else 0,dims[k])for k in range(5)}
T[1][7,bb[1].index(('t',1))]=1;T[1][19,bb[1].index(('t',2))]=-2
G={}
for k in range(5):
 dc=matrix(ZZ,[dt(k-1,vector(ZZ,T[k].column(i)))for i in range(dims[k])]).T if k else zero_matrix(ZZ,counts[0],dims[0])
 td=T[k+1]*d[k]if k<4 else zero_matrix(ZZ,0,dims[k]);G[k]=matrix(ZZ,F[k])-dc-td
checks=[]
for k in range(4):
 for j,a in enumerate(bb[k]):
  x=vector(ZZ,Id[k].column(j));y=G[k]*x
  assert dt(k,y)==(G[k+1]*ds(k,x))
  # h-coordinate interval chain identity F-G = dT+Td.
  assert matrix(ZZ,F[k])*x-y==(dt(k-1,T[k]*x)if k else zero_vector(ZZ,counts[0]))+(T[k+1]*ds(k,x))
  checks.append([k,j])
assert G[1]!=F[1]
# Endpoint0 contraction on I: s(h)=-u1. Rational polynomial integration fails integrally already t dt.
# In target tensor R, changed actual primitive H0class1 times t dt requires t²/2 and has nonzero mod2 coker.
poly=PolynomialRing(ZZ,'t');t=poly.gen();assert (t*t).derivative()==2*t
badweights={k:list(v)for k,v in weights.items()};badweights[2][bb[2].index(('e',0))]=1;assert not filt(h[2],badweights[2],badweights[1])
dualchecks=[]
for k in range(4):
 a=vector(ZZ,[((17*(i+1))%11)-5 for i in range(dims[k])]);b=vector(ZZ,[((23*(i+1))%13)-6 for i in range(counts[k])]);assert (G[k]*a)*b==a*(G[k].T*b)
 dualchecks.append(dict(original_degree=k,dual_degree=4-k,integral_transpose_naturality=True,changed_evaluation_difference=str(((matrix(ZZ,F[k])-G[k])*a)*b)))
# Transposing F-G=dT+Td gives a dualchainhomotopy with H!^q=(-1)^(q-1)(T^(5-q))^t.
assert any(QQ(z['changed_evaluation_difference'])for z in dualchecks)
out=dict(schema='Theory434IntegralIntervalFilteredMorse-v1',status='PASS',actual_source_dimensions=dims,reduced_dimensions=[int(proj[k].rank())for k in range(5)],integral_cancelled_pairs=82,changed_dual_evaluation_checks=dualchecks,dual_chain_homotopy_formula='H!^q=(-1)^(q-1)(T^(5-q))^t; d!H!+H!d!=(F-G)^t',dual_variance_guard='Contravariant algebraic dualmap, not inverse-transpose selftransport or compact-support geometry; original Cdual versus Gysindual remain separately typed.',filtration='Increasing explicit Gysin weight: compact t_m weightdeg; u/e weight2; v/top weight4. This is a declared algebraic weight filtration, not the missing geometric Hodge filtration.',changed_unimodular_basis_shear=3,changed_differential_entries=sum(int(nd[k]!=d[k])for k in range(4)),all_chain_projection_homotopy_identities=True,all_maps_integral_and_weight_filtered=True,changed_residue_combination=list(map(str,changed)),reduced_residue_combination=list(map(str,red)),interval=dict(all_actual_source_basis_checks=len(checks),changed_target_vertices=[7,19],changed_source_compact_axes=[1,2],formula='G=F-dT-Td; path=u0 tensorF+u1 tensorG+h tensorT',G1_differs=True,allarity_claim=False,guard='This constructs an integral cochain interval between F and an explicitly changed cochain map G, not a strict DGA path. Higher Taylor transport and geometric filtered realization require separate proof.'),polynomial_hostile=dict(actual_target_H0_primitive=True,closed_class='1_target tensor t dt',integral_primitive_exists=False,reason='Coefficient of t in derivative is twice coefficient of t²; no integral primitive. Rational primitive t²/2 exists. Hence polynomial deRham interval MI3 fails overZ even on actual target primitive H0.',source_characteristic_zero_hypothesis_retained=True),filtration_hostile_rejected=True,MilnorWitt_comparison=dict(actual_cochain_positive_betti=[4,6,84],actual_algebraic_Gysin_vs_Nisnevich_MW_complex='different categories; no realization given',source_requires='Actual acyclic exchange presentation with saturated independent character columns, normal frames and MilnorWitt residues',actual_receiver_obstruction='Actual blowup/open has compact abelian surface function field and no rational seed torus: birational invariance of irregularity gives q=2 versus0 for rational cluster function field. Removing81points and blowing up do not change the field.',finite_integral_Schur_transfer=True,cluster_theorem_transferred=False),automatic_promotions=0)
(D/'integral-interval-morse-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS integral filtered reduction',dims,'->',out['reduced_dimensions'],'interval',len(checks),flush=True)
