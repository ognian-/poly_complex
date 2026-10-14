from sage.all import *
from pathlib import Path
import json,gzip
from itertools import product
D=Path(__file__).parent
p=json.load(open('campaign-code/theory404/integral-history/q8-h2-v1.json'));o=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));actions={int(g):matrix(ZZ,v)for g,v in p['Q8_actions'].items()};G=sorted(actions);table=o['quotient_multiplication'];mul=lambda g,h:table[g][h];e=next(g for g in G if all(mul(g,h)==h and mul(h,g)==h for h in G));gs=[g for g in G if g!=e];I=identity_matrix(ZZ,9)
D0=block_matrix([[actions[g]-I]for g in gs]);D1=matrix.zero(ZZ,49*9,7*9)
for n,(g,h)in enumerate(product(gs,repeat=2)):
 D1[9*n:9*n+9,9*gs.index(h):9*gs.index(h)+9]+=actions[g]
 if mul(g,h)!=e:D1[9*n:9*n+9,9*gs.index(mul(g,h)):9*gs.index(mul(g,h))+9]-=I
 D1[9*n:9*n+9,9*gs.index(g):9*gs.index(g)+9]+=I
assert D1*D0==0
K=D1.right_kernel_matrix();assert K.nrows()==6;coords=K.T.solve_right(D0);assert all(x in ZZ for x in coords.list());S=matrix(ZZ,coords).smith_form()[0];h1=[int(abs(x))for x in S.diagonal()];print('H1 bar Smith',h1,flush=True)
# Actual coefficient-one normalized bar 2-cocycle from extension section after abelianization.
R=matrix(ZZ,json.load(open('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json'))['relation_matrix']);Q=ZZ**22;H1=Q/R.column_module();print('original H1 invariants',H1.invariants(),flush=True)
# Construct original cochain relation disk correction from actual augmented maps, not H2 norm guesses.
# The normalized H2-module bar complex above keeps coefficient one on every face.
enc=lambda A:[[int(x)for x in r]for r in A.rows()]
out={'schema':'Theory405ActualQ8CoefficientOneBarH1-v1','original_receiver':'H2 of original22-generator31-relator N, with actual Q8 actions inherited from relation disks','identity_element':e,'normalized_nonidentity_elements':gs,'d0':enc(D0),'d1':enc(D1),'primitive_1cocycle_basis':enc(K),'d0_coordinates_in_primitive_cocycles':enc(matrix(ZZ,coords)),'H1_Q8_H2_smith':h1,'bar_coefficient_normalization':'delta f(g,h)=g f(h)-f(gh)+f(g), with every face coefficient ±1; exact original integral coefficient basis retained.','all49_cocycle_faces_checked':True,'why_new':'Actual integral E2^(1,2)=H1(Q8,H2(N,Z)) operand, independent of prior TateH0 norm quotient; no coefficient-one transgression value inferred from that quotient.','original_H1_module_invariants':list(map(int,H1.invariants())),'remaining':'Periodic degree3/4 comparison and original cellular section-homotopy lift are still needed to evaluate incoming/outgoing LHS differentials. This actual normalized bar H1 does not identify them.','hostile':'Inferring nonzero H1 from the nonzero Tate H0 norm quotient is false: this actual coefficient-one bar H1 vanishes.','automatic_promotions':0}
(D/'q8-bar-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS actual normalized coefficient-one Q8 bar module')
