"""Chosen groupoid coherence for the actual arithmetic extension, all quotient triples."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];chainchecks=0')],ns)
mul,inv,ev,I,S,U,factor,freeword,G=[ns[k]for k in ['mul','inv','ev','I','S','U','factor','freeword','G']]
old=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'))
acts=old['outer_actions']; qs=[tuple(a['quotient_matrix'])for a in acts];ss=[tuple(int(Q(v))for v in a['section_lift'])for a in acts];idx={q:i for i,q in enumerate(qs)}
mm=lambda a,b:tuple(int(v)%5 for v in mul(a,b))
product=[[idx[mm(a,b)]for b in qs]for a in qs]
c=[[mul(mul(ss[i],ss[j]),inv(ss[product[i][j]]))for j in range(120)]for i in range(120)]
assert all(tuple(int(x)%5 for x in a)==(1,0,0,1)for r in c for a in r)
checks=0
for i in range(120):
 for j in range(120):
  for k in range(120):
   assert mul(c[i][j],c[product[i][j]][k])==mul(mul(mul(ss[i],c[j][k]),inv(ss[i])),c[i][product[j][k]])
   checks+=1
qgens=[(0,1,4,0),(2,0,0,3)];sub={(1,0,0,1)}
while True:
 nxt=sub|{mm(a,b)for a in sub for b in qgens}
 if nxt==sub:break
 sub=nxt
assert len(sub)==8
qi=sorted(idx[q]for q in sub);rows=[]
for i in qi:
 for j in qi:
  w=freeword(factor(c[i][j]));assert ev(w,G)==c[i][j]
  rows.append({'left':i,'right':j,'product':product[i][j],'actual_N_word':w,'matrix':list(c[i][j])})
# Order-three source lift: original U has order six and U^2 has order three.
v=mul(U,U);assert mul(mul(v,v),v)==I
vs=[I,v,mul(v,v)];assert len({tuple(int(x)%5 for x in a)for a in vs})==3
for i in range(3):
 for j in range(3):assert mul(vs[i],vs[j])==vs[(i+j)%3]
out={'schema':'Theory402ChosenArithmeticFullCoherence-v1','actual_section_lifts':ss,'quotient_multiplication':product,'nonabelian_cocycle_matrices':c,'all_quotient_triples_checked':checks,'actual_Q8_pair_words':rows,'Q8_order':8,'chosen_nerve_construction':'Let F_g be conjugation by the saved section s_g on the one-object groupoid N. The arrow c(g,h)=s_g s_h s_gh^-1 is the natural transformation F_gh => F_g F_h. The checked equation c(g,h)c(gh,k)=F_g(c(h,k))c(g,hk) is exactly its associativity coherence. With unit normalization this is a pseudofunctor; the nerve supplies all higher simplices and hence a chosen homotopy-coherent action. If saved s_1 is nontrivial, use its natural unit arrow rather than silently identify it with 1.','actual_cellular_transport':'Use the literal graph-of-roses K(N,1) and its universal covering tree of contractible spaces. A functor-induced based map is represented by its actual22 words and31 relation disks. A transformation is represented by its retained basepoint track c. Since pi_n(K)=0 for n>=2, the spaces of extensions of these tracks across every higher coherence boundary are contractible. This gives chosen extensions by transport through the nerve, not new finite cellular cup formulas.','Q8_nonsplitting_proof':'A section homomorphism would embed Q8 into SL2(Z[1/2]) inside SL2(R). Every finite subgroup of SL2(R) preserves a positive inner product by averaging and is conjugate into SO(2), hence cyclic. Q8 is noncyclic. Thus this actual restricted extension cannot split, although its nonabelian coherent action exists.','C3_split_lifts':[list(map(str,a))for a in vs],'C3_split_test':'All9 products agree exactly; this chosen C3 subgroup has zero section-cocycle and zero extension transgression on this restriction. It does not settle other3-primary coefficients or higher differentials.','coefficient_one_Q8_probe':{'new_input':'64 actual original-N pair words and512 restricted triples inside the full1728000 checks','available':'Explicit twisted factor set and chosen nerve coherent quotient action on actual N','missing':'A normalized integral bar-to-original-cellular/Smith comparison carrying a coefficient-one generator of the Q8 periodic resolution, and an explicit lift through the LHS filtration. Nonsplitting alone does not give the requested coefficient-one higher transgression.','test':'Push the saved factor-set words and relation disks through that comparison, evaluate the proposed transgression on the coefficient-one periodic generator, and compare its boundary with the original unaugmented differential.'},'guards':['No strict quotient action on N is asserted.','All120 original Fox relation maps are inputs; new work is their full chosen section coherence and Q8/C3 restrictions.','Original cellular/Smith/geometric cup and source state/core identifications remain missing.','Completed K to Laurent torus comparison is a different receiver from arithmetic K(N,1).'],'automatic_promotions':0}
(D/'arithmetic-full-coherence-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS full triples',checks,'Q8 words',len(rows),'C3 split products',9,flush=True)
