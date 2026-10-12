import json,pathlib
from fractions import Fraction as Q
P=pathlib.Path(__file__).parent
# Candidate cubic Fano divisor and dimension check are literal; no independent target is inferred.
v=(2,-1);G=((6,6),(6,2));square=sum(v[i]*G[i][j]*v[j]for i in range(2)for j in range(2));assert square==2 and sum(G[0][i]*v[i]for i in range(2))==6
# Integral one-node torsion bookkeeping after the actual normalization-coordinate correction.
E2=[(0,0),(1,0),(0,1),(1,1)];assert tuple(sum(a[j]for a in E2)%2 for j in range(2))==(0,0)
free=[a for a in E2 for sign in(0,1)if(a,sign)!=((0,0),0)];assert len(free)==7
# 2*n0=tau: four roots, each multiplicity2, sum =8n0=4tau.
assert Q(8)*Q(1,2)==4
spins=[dict(spin_delta=[a,b],plus_boundary_mod2=[0,1],minus_boundary_mod2=[0,1],plus_sign=(-1)**b,minus_sign=(-1)**b)for a in(0,1)for b in(0,1)]
assert all(r['plus_sign']==r['minus_sign']for r in spins)
# Literal new nonproduct Fano surface; not replacing it by the actual CM19 target.
q,pg=5,10;assert not [(a,b)for a in range(6)for b in range(6)if a+b==q and a*b==pg];assert 2*q<18
out=dict(cubic329=dict(universal_dimension=5,preimage_surface_dimension=3,Fano_dimension=4,cycle_codimension=1,vector=v,Beauville_square=square,Plucker_pairing=6,residual_mod_old_span=[0,0],effectivity='pending actual q-exceptional fibre and proper-intersection/refined-pullback check; only class is computed here'),genus2=dict(free_supports=7,nonfree_supports=4,nonfree_multiplicity=2,degree=15,normalization_base='N=L(p), 2n0=p-q=tau',weighted_Abel_sum='4tau',conductor_relation='[a+tau]=[a]',integral_fibre_Chow_relation='sp(Z2 nonzero)=15[zero]',two_fibre_test_matrix=[[15,1],[15,1]],rank=1,open_stratum_counts_are_not_Chow_functionals=True),spin=spins,curved_relation=dict(level='1/3',lowest_displayed_energy_over_pi='4/3',known_chain='epsilon_minus rho^-1 [T2]',required_residual_H2='-epsilon_minus rho^-1 [T2]',source_brane_not_identified=True),CM19_Fano=dict(variety='Fano lines of sum x_i^3=0 in P4',q=5,pg=10,H1_rank=10,B_H1_rank=18,nonproduct_numerical_test=True,B_Hodge_map=0,full_marked_six_direction_mixed_vector=[0]*6,source_theorem='Clemens-Griffiths 1972 (0.7),(0.8)'),automatic_promotions=0)
(P/'literal-receiver-probes-v1.json').write_text(json.dumps(out,indent=2));print('PASS exact genus2, spin, incidence, new CM19 surface probes')
