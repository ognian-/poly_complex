"""Independent sign/count/denominator audit of the new octic Gram candidate."""
from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).parent
# Count actual source selection on the8graphterms and2surfacecharacters.
h=[(1,1,6),(3,3,2)];ah=[tuple((-x)%8 for x in a)for a in h];F=[(2,2,6,6),(6,6,2,2)]
def selected(s,t,f):
 return any((t[0],t[1],f[2],f[3])==((-n)%8,(-n)%8,(2*n)%8,(2*n)%8)and(s[2]+f[0])%8==0 and(t[2]+f[1])%8==0 for n in [1,3,5,7])
terms=[(s,t,f)for X,Y in [(h,ah),(ah,h)]for s in X for t in Y for f in F if selected(s,t,f)]
assert len(terms)==4 and all((tuple((-x)%8 for x in s),tuple((-x)%8 for x in t),tuple((-x)%8 for x in f))in terms for s,t,f in terms)
graph_total=-2*6*16**2;term_pair=QQ(graph_total)/8;surface_pair=-QQ(1)/8;source_gram=len(terms)*term_pair*surface_pair;target_gram=64*source_gram
assert(term_pair,source_gram,target_gram)==(-384,192,12288)
# D1 phase coefficient is+i onone surfacecharacter and-i ontheother,
# relative to D0; opposite signs occur twice each, givingcrossGram0.
phase_sum=sum(1 if f==F[0]else-1 for s,t,f in terms);assert phase_sum==0
mats=[]
for ss in itertools.product([-1,1],repeat=4):
 M=matrix(ZZ,2,2,[8*x for x in ss])
 if M.T*M==128*identity_matrix(ZZ,2):mats.append(M)
assert len(mats)==8 and all((16*M.inverse()).base_ring()==QQ for M in mats)
# Exact bounded hostiles supplement the all-denominator parityproof.
for n in range(5):
 val=128*4**n;lim=isqrt(val);sol=[(a,b)for a in range(lim+1)for b in range(lim+1)if a*a+b*b==val];assert sol==[(8*2**n,8*2**n)]
out=dict(schema='Theory420AnalyticOcticGramReview-v1',status='SUPPORTED-WITH-PHASE-RESIDUAL',actual_selected_tensors=terms,graph_mixed_total=graph_total,graph_conjugate_pair_per_tensor=str(term_pair),surface_conjugate_pair_per_tensor=str(surface_pair),selected_source_Gram=[[192,0],[0,192]],actual_target_Gram=[[12288,0],[0,12288]],sign_argument='Graphselfintersection0 onE×E; its twofiberparts havecrosssquare2degα, so mixedsquare−2degα=−12. Pullback×f scalesintersection16². Thetwoholomorphiccomponentnorms areboth8timesellipticnorm and|α|²6, so eachof8oppositetype graphterms pairswithitsconjugate as−384. D0charactercoeff1/2 gives−1/8 from(D+,D−)=−1/2. Fourselectedtermsgive192;D1oppositephasessumcrosspairto0.',dyadic_argument='Theory294 explicitly has1024e integralBettioperator. EachA,B,C,D is e ofanintegralcycle/automorphism. Constructedcycles usecos(pi integer/2)/32 coefficients, integralproperimages ande; hence theirclasses areinH4(Z)[1/2]. PairingC_jwithAorB staysdyadic anddividingby32gives u_j,v_j. No odddenominatoris introducedbythedegree6isogenygraph, whichisanintegralalgebraiccycle.',marked_Gram_constraint='InbasisU=A+C−D,V=B+C+D withGram96I, constructedcolumnmatrixM satisfiesM^TM=128I andentriesinZ[1/2].',dyadic_classification_proof='Writeonecolumn(u,v)=(a,b)/2^n. a²+b²=2^(7+2n). Repeatedmod4divisibility forcesa,bboth even untilremainingequationa0²+b0²=2, hencea0,b0=±1. Thusu,v=±8; orthogonalityleaves8matrices.',eight_possible_markings=[[[int(z)for z in row]for row in M.rows()]for M in mats],inverse_denominator=16,remaining='Actualorderedrelativephases/signs selectoneof8signedHadamardmatrices. Gramanddyadicdescent alone do NOT fixthatchoice, original24BettiPhamintegralnormalization, saturation, badfibersorChowidentity.',authority='Independent reconstruction ofsourcecharacter count, intersection signs/scales, dyadicprojector argument andall-denominator parityproof, conditioned oncurrentexactFermatnorm/actualdegree16/selecteddegree64inputs.',automatic_promotions=0,native_composable=False)
(D/'octic-gram-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fourselectedtensors;Gram12288I;eightsignedHadamardambiguity')
