from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from sage.all import *
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[];chainchecks=0')],ns)
for k in['mul','inv','ev','I','S','U','freeword','factor','G','red','wi','subst','rels']:globals()[k]=ns[k]
def mp(a,n):
 z=I
 for _ in range(n):z=mul(z,a)
 return z
U=mul(inv(S),U) # actual parabolic T, distinct from the order6 retained generatorU
u5=mp(U,5);word=freeword(factor(u5));assert ev(word,G)==u5
old=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));acts=old['outer_actions'];by={tuple(a['quotient_matrix']):a for a in acts};mod5=lambda m:tuple(int(x)%5 for x in m)
a=by[mod5(U)];sm=tuple(map(Q,a['section_lift']));action=a['outer22words']
# Use actual U rather than its possibly different saved section: adjust by original A-word.
corr=freeword(factor(mul(U,inv(sm))));images=[red(corr+w+wi(corr))for w in action];assert all(ev(w,G)==mul(mul(U,g),inv(U))for w,g in zip(images,G))
def exponent(w):return vector(ZZ,[w.count(j)-w.count(-j)for j in range(1,23)])
R=matrix(ZZ,[exponent(w)for w in rels]).transpose();J=matrix(ZZ,[exponent(w)for w in images]).transpose();v=exponent(word);assert (J-identity_matrix(ZZ,22))*v==0
Norm=sum((J**i for i in range(5)),matrix.zero(ZZ,22));lattice=block_matrix([[R,Norm]]).column_module();order=next((k for k in range(1,6)if k*v in lattice),None);assert order in[1,5]
# Actual sectionU^0...U^4 gives nonabelian2cocycle carry U5. Verify all125triples before augmentation.
triples=[]
for i in range(5):
 for j in range(5):
  for k in range(5):
   carry=lambda x,y:(x+y)//5
   left=mp(u5,carry(i,j)+carry((i+j)%5,k));right=mp(u5,carry(j,k)+carry(i,(j+k)%5));assert left==right;triples.append([i,j,k])
# Full original relation loopU^5 has conjugation monodromy bytheactualNword; all22words verified.
loop=[]
for j in range(22):
 w=[j+1]
 for _ in range(5):w=subst(w,images)
 rhs=red(word+[j+1]+wi(word));assert ev(w,G)==ev(rhs,G);loop.append({'generator':j,'composed_word':w,'inner_word':rhs})
out={'schema':'Theory402ActualArithmeticC5Transgression-v1','group':'Original22generator31relator N=A amalgam_E B; quotient C5generatedbyTmod5','section':['T^i fori=0,...,4'],'actual_relation_T5':list(map(str,u5)),'T5_original_A_word':word,'nonabelian_cocycle':'c(i,j)=T^(5floor((i+j)/5)); twistedcocycle follows by actualorderedmultiplication, all125triplesexecuted','actual_triples_checked':len(triples),'original22generator_relation_loop':loop,'coefficient_module':'H1(N,Z)=Z22/imR with actualconjugationTactionJ','relation_matrix':[[int(x)for x in r]for r in R.rows()],'action_matrix':[[int(x)for x in r]for r in J.rows()],'invariant_transgression_vector':list(map(int,v)),'transgression_order_in_invariants_mod_norm':order,'norm_lattice_membership':{'v_in_relation_plus_norm':v in lattice,'five_v_in_relation_plus_norm':5*v in lattice},'full_geometric_coherence':'The actualgroup extensiondefines naturalinnerconjugation transformations betweenfunctors oftheoneobjectNgroupoid; the displayed2cocycle identity is thepentagon. Itsnerve is a homotopycoherent quotientaction onBN. The actualaspherical2complex givesaK(N,1) model, so itsbasedmaps/homotopiesextend uniquelyup tocontractiblehigherchoices. Explicitoriginalcellularcupcomparisons remain separate.','guards':['Nonabeliansectioncocycle is not a strict quotientaction onN.','The C5restriction and its actualabelianizedcoefficientclass do not compute allSL2F5/Q8transgressions.','Highercoherence existence ontheactualasphericalmodel follows fromasphericity andgroupoidnerve; no explicitfinitegeometriccup/recorder map isinferred.'],'automatic_promotions':0};(D/'arithmetic-cyclic-transgression-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONEactualT5',word,'H2C5coefficientclassorder',order,flush=True)
