from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
P=Path(__file__).parent;start=time.time()
r1=json.load(open('campaign-code/theory389/geometry/CM11-divisor-relation-v1.json'))['relation_terms'];r2=json.load(open('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json'))['CM11_critical_pair']['new_second_relation_terms'];r3=json.load(open('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json'))['CM11_critical_pair']['residue_terms'];labels=sorted({tuple(f)for r in [r1,r2,r3]for t in r for f in t['factors']});idx={v:i for i,v in enumerate(labels)};R=PolynomialRing(QQ,len(labels),'d',order='degrevlex');xs=R.gens();poly=lambda r:sum((ZZ(t['coefficient'])*prod(xs[idx[tuple(f)]]for f in t['factors'])for t in r),R(0));rels=[poly(r) for r in [r1,r2,r3]]
G=list(R.ideal(rels).groebner_basis());print('GB count',len(G),'seconds',time.time()-start,flush=True)
# Verify every pair plus both ideal inclusions. Lift expresses GB in original ideal.
checks=[]
for i,j in combinations(range(len(G)),2):
 m=G[i].lm().lcm(G[j].lm());f=m//G[i].lt()*G[i]-m//G[j].lt()*G[j];rem=f.reduce(G);assert rem==0;checks.append([i,j])
assert all(f.reduce(G)==0 for f in rels)
I=R.ideal(rels);cert=[]
for g in G:
 row=list(g.lift(I));assert sum(a*b for a,b in zip(row,rels))==g;cert.append(list(map(str,row)))
den=lcm([c.denominator() for g in G for c in g.coefficients()]+[c.denominator()for row in cert for s in row for c in R(s).coefficients()]);print('denominator',den,'degree',max(g.degree()for g in G),flush=True)
out={'schema':'Theory393DivisorCompletion-v1','automatic_promotions':0,'variable_labels':[list(x)for x in labels],'order':'degrevlex','original_relations':list(map(str,rels)),'complete_Groebner_basis':list(map(str,G)),'original_ideal_certificates':cert,'number_of_all_S_pairs':len(checks),'all_S_pairs_zero':True,'coefficient_and_certificate_denominator':str(den),'integral_confluence':den==1,'geometric_transport':'Each basis relation is an explicitly certified integral combination of actual divisor relations; applying any marked ring homomorphism preserves every rule. Full receiver-specific higher-product map must be supplied to instantiate this universal statement.','actual_higher_product_receiver_marked':False}
P.joinpath('divisor-completion-v1.json').write_text(json.dumps(out,indent=2)+'\n')
