"""A changed nonnested conditional generator on the actual source PF state."""
from sage.all import QQ,QuadraticField,matrix,vector,AA
from pathlib import Path
import json
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory406/analytic');ROOT=D.parents[2]
K=QuadraticField(1609,'r');r=K.gen();lam=(67+r)/150;other=(67-r)/150
Qkill=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
h=(Qkill-other*matrix.identity(K,2))*vector(K,[1,1])/(lam-other)
pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=sum(pi)
def expectation(labels):
    masses={a:sum(pi[i]for i in range(81)if labels[i]==a)for a in set(labels)}
    return matrix(K,81,lambda i,j:pi[j]/masses[labels[i]] if labels[j]==labels[i] else 0)
EA=expectation([i>=40 for i in range(81)])
rows=[]
for mod,c in [(2,QQ(2)),(3,QQ(3)/2)]:
    EB=expectation([i%mod for i in range(81)]);G=(matrix.identity(K,81)-EA)+c*(matrix.identity(K,81)-EB)
    assert EA*EA==EA and EB*EB==EB and pi*G==0 and G*vector(K,[1]*81)==0
    comm=EA*G-G*EA;assert comm!=0
    j=next(j for j in range(1,81)if G[j,0]<0)
    rows.append({'second_partition_modulus':mod,'second_rate':str(c),'reference_preserved':True,
                 'expectation_commutator_rank':int(comm.rank()),
                 'rank_one_initial_support_leak':{'inside':0,'outside':j,'outward_rate':str(-G[j,0])}})
L=matrix(K,[[K(v)for v in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']])
assert pi*L!=0
out={'schema':'Theory406ActualPFNonnestedComparison-v1','automatic_promotions':0,'checks':rows,
     'receiver':'Actual Q(sqrt1609) Doob source state lifted to40/41 original81-state labels; two explicitly changed weighted conditional generators.',
     'entropy_formula':'For positive relative density f and weighted expectations EA,EB, -d Ent_pi(exp(-tG)f)/dt=J_pi(f,EA f)+c J_pi(f,EB f). This follows from weighted conditional orthogonality against log EA f and log EB f, without commutation.',
     'positive_time_support':'The graph from EA already connects each40/41 block and EB connects across them, so G is irreducible. Positive-time densities have full support. A rank-one initial density has infinite initial Jeffreys production through the displayed leaking edge.',
     'original_generator_comparison':'The original L81 fails pi L81=0. Therefore these actual PF expectation constructions cannot be substituted for original L81; source state and clock must both be compared.',
     'nonnested_boundary':'EA G-G EA is nonzero in both changed cases. The nested proof applying one semigroup to both legs of each J term does not apply to these individual terms. The finite entropy identity does apply on the positive finite domain.',
     'guards':['This is a finite classical PF receiver with an explicitly changed generator, not the full noncommutative original PF operator.','Moving-support compression discards the displayed outward rate and changes the semigroup.','No uniform infinite-level derivative bound is inferred from finite dimensionality.'], 'native_ports':0}
(D/'pf-nonnested-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS two exact actual-state nonnested generators, support leaks and original-clock rejection')
