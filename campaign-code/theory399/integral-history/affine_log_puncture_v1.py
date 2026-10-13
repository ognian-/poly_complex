"""Actual puncture-set guard for source four-branch translations."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent
original={Q(1,6),Q(1,2),Q(5,6)};refined=original|{Q(1,12)}
def shift(S,a):return {(x+a)%1 for x in S}
candidates=[Q(i,12)for i in range(12)]
aut=[a for a in candidates if shift(original,a)==original];autV=[a for a in candidates if shift(refined,a)==refined]
assert aut==[Q(0),Q(1,3),Q(2,3)]and autV==[Q(0)]
quarter=Q(1,4);p=Q(1,6);assert(p+quarter)%1 not in original and(p+quarter)%1 not in refined
# Actual full81/256 productsets: independent coordinate translations, no hidden equality by permutation.
S=set(product(original,repeat=4));V=set(product(refined,repeat=4));trans=(quarter,Q(0),Q(0),Q(0));shift4=lambda z:tuple((x+a)%1 for x,a in zip(z,trans));assert len(S)==81 and len(V)==256
w=next(x for x in S if shift4(x)not in S);wv=next(x for x in V if shift4(x)not in V)
out={'schema':'Theory399FourBranchSameOpenTranslationGuard-v1','original_punctures_1d':list(map(str,sorted(original))),'refined_punctures_1d':list(map(str,sorted(refined))),'original_translation_stabilizer_1d':list(map(str,aut)),'refined_translation_stabilizer_1d':list(map(str,autV)),'original_full_stabilizer':'A[3],81 elements','refined_full_stabilizer':'trivial for coordinatewise translations','order4_translation':list(map(str,trans)),'original_missing_image':[list(map(str,w)),list(map(str,shift4(w)))],'refined_missing_image':[list(map(str,wv)),list(map(str,shift4(wv)))],'source_mechanism':'sigma_a(s)=log(s)/(2pi i)*4a(s); source four-torsion deck correction yields a biholomorphism between its own twisted/untwisted family.','receiver_local_obstruction':'If the target is the fixed open A minus((T,T)+A[3]), a translation restricts to a selfmap only if its vector lies in A[3]. A continuous translation path preserving this finite set is locallyconstant. Thus a nonconstant source logarithmic translation with nonzero a cannot supply the proposed same-open family map by this ansatz. Its nonzero4torsion deck correction already fails the81 and256 point tests.','guards':['Only fibrewise translation ansatz on this fixed puncture set is excluded; other maps/eligible donors remain open','Source compact family map is valid under its own hypotheses','No MHS morphism or original secondary operation follows from topological4branch labels'],'automatic_promotions':0}
(D/'affine-log-puncture-guard-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('sameopen81/256 translation hostile;3torsion versus4torsion')
