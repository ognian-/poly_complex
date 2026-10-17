"""Actual moving nonzero puncture profiles, retained labels, weighted equivariance."""
from sage.all import *
from pathlib import Path
from itertools import product
import sys,json
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A=ns['A'];Ar=ns['Ar'];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);G=A[:81,:];GG=(Ar*diagonal_matrix([v*v for v in w])*Ar.T).inverse();allvs=C.VERTICES
# A one-cell cochain produces a balanced profile supported on its two adjacent cubes.
c=vector(QQ,324);c[0]=1;p=G*c;assert sum(p)==0 and len(p.nonzero_positions())==2
rows=[];profiles={};witness=None;weights_preserved=[]
for gi,g in enumerate(allvs):
 perm=[]
 for i in range(324):
  v,axes=C.decode_cell(3,i);perm.append(C.cell_address(tuple((v[j]+g[j])%3 for j in range(4)),axes))
 cc=vector(QQ,324)
 for i in range(324):cc[perm[i]]=c[i]
 pp=G*cc;profiles.setdefault(tuple(pp),[]).append(gi)
 preserved=all(w[perm[i]]==w[i]for i in range(324));weights_preserved.append(preserved)
 # Minimum energy under all actual85 fixed real periods is an exact strictlyconvex test.
 r=A*c;rr=A*cc;rrred=vector(QQ,[rr[j]for j in ns['rows']]);v0=diagonal_matrix([v*v for v in w])*Ar.T*GG*vector(QQ,[r[j]for j in ns['rows']]);vg=diagonal_matrix([v*v for v in w])*Ar.T*GG*rrred
 moved=vector(QQ,324)
 for i in range(324):moved[perm[i]]=v0[i]
 assert A*vg==rr
 if moved!=vg and witness is None:witness=dict(translation=list(g),difference_nonzeros=len((moved-vg).nonzero_positions()),original_energy=str(sum((v0[i]/w[i])**2 for i in range(324))),translated_original_energy=str(sum((moved[i]/w[i])**2 for i in range(324))),new_minimum_energy=str(sum((vg[i]/w[i])**2 for i in range(324))),radius_constraint_imposed=False)
 rows.append(dict(translation=list(g),translated_cell=perm[0],profile_support=[[i,int(v)]for i,v in enumerate(pp)if v],all85_periods=list(map(str,rr)),weight_preserving=preserved))
assert len(profiles)==81 and witness
# Uniform retained label law on orbit; distribution atg*p is pointmass translatedc.
# This is an equivariant moving fibre, not an invariant law inonefixednonzero fibre.
stab=profiles[tuple(p)];assert stab==[0]
# Couple arbitrary existing Markov and DPP laws on labels by exact maximal coupling.
from fractions import Fraction as Q
sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P
left=[0,1,2,5];right=[i for i in range(81)if i not in left];mass={i:sum(P.TRANSITION[i][j]for j in left)for i in right};z=sum(mass.values());mu={i:Q(mass[i],z)for i in right};nu={i:Q(1,len(right))for i in right};diag={i:min(mu[i],nu[i])for i in right};tv=1-sum(diag.values());coupling={(i,i):diag[i]for i in right if diag[i]}
for i in right:
 for j in right:
  amount=(mu[i]-diag[i])*(nu[j]-diag[j])/tv
  if amount:coupling[i,j]=coupling.get((i,j),0)+amount
assert all(sum(v for(a,b),v in coupling.items()if a==i)==mu[i]and sum(v for(a,b),v in coupling.items()if b==i)==nu[i]for i in right)
assert sum(v for(i,j),v in coupling.items()if i!=j)==tv
out=dict(schema='Theory428MovingPunctureProfile-v1',status='PASS',receiver='actualoriginal324cochains and81balancedpunctureperiods,translationG=(Z/3)^4',initial_cochain=[[0,1]],initial_nonzero_profile=[[i,int(v)]for i,v in enumerate(p)if v],moving_profile_orbit=81,profile_stabilizer=stab,all_rows=rows,weight_preserving_translations=sum(weights_preserved),weighted_minimizer_hostile=witness,law='Uniform g inG, retain(g,p_g,c_g). This law is G-equivariant on the total movingprofile space; conditional law inprofilep_g is delta_cg. Stabilizer trivial inthisexample. It does not give G-invariantlaw inonefixed nonzerofibre.',retained_coupling=dict(left=left,Markov_marginal={str(i):str(mu[i])for i in right},DPP_marginal={str(i):str(nu[i])for i in right},total_variation=str(tv),nonzero_coupling_entries=len(coupling),coupling=[[i,j,str(v)]for(i,j),v in sorted(coupling.items())],pushforward='Eachlabel now has distinctnonzeroperiodprofile, so pushforward toprofiles is injective and preserves the full label TV. This contrasts with previouszero-profile27orbitquotient.'),guard='Weighted leastenergy test has fixedreal85periods and noL-infinityprimaryconstraint or integersectorchoice; failure ofthisliteralminimum transport is not a proofaboutallWork2winners. Originalphysicalclock/PFstate remains missing.',automatic_promotions=0)
(D/'moving-profile-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS81movingprofiles',sum(weights_preserved),'weightpreserving,TV',tv,flush=True)
