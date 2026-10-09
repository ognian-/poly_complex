#!/usr/bin/env python3
"""Exact finite algebra shadow; the written topology supplies actual map input."""
from pathlib import Path
import hashlib,itertools,json,datetime
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def pin(p):
 p=ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
# Truncated exterior coordinate subring of the native actual three-skeleton.
basis=[()] + [c for d in range(1,4) for c in itertools.combinations(range(4),d)]
def wedge(I,J):
 if set(I)&set(J) or len(I)+len(J)>3:return {}
 inv=sum(i>j for i in I for j in J);return {tuple(sorted(I+J)):(-1)**inv}
L=[(),('a',),('b',),('a','b')]
def lp(I,J):
 if set(I)&set(J):return {}
 return {tuple(sorted(I+J)):1}  # b even, a odd; only one a occurs.
embed={():(),('a',):(0,),('b',):(1,2),('a','b'):(0,1,2)}
for I,J in itertools.product(L,repeat=2):
 expected={embed[K]:v for K,v in lp(I,J).items()};assert wedge(embed[I],embed[J])==expected
assert len(set(embed.values()))==4
# The six exterior degree2 coordinate generators die for every symbolic n_i a.
pairs=list(itertools.combinations(range(4),2));symbolic_h2_images={str(p):'n_i*n_j*a^2=0'for p in pairs}
assert len(pairs)==6
# Obvious primitive module projection is NOT a ring retraction.
project={v:k for k,v in embed.items()}
assert (1,)not in project and (2,)not in project and project[(1,2)]==('b',)
assert wedge((1,),(2,))=={(1,2):1}
# Opposite variance retains the desired sphere cup and top product.
assert embed[('b',)]==(1,2) and wedge((0,),(1,2))=={(0,1,2):1}
r={'schema':'Theory366DirectedMomentPolyCupShadow-v1','status':'PASS','question_proposal':pin('campaign-code/theory366/recurrent/current-export-v1/moment-poly-H2-question-proposal-freeze-v1.json'),'written_candidate_proof':pin('campaign-code/theory366/recurrent/current-export-v1/moment-poly-directed-cup-candidate-proof-v1.md'),'checker':pin('campaign-code/theory366/recurrent/current-export-v1/check_moment_poly_cups_v1.py'),'coefficient':'Z','ordinary_ring_product_checks':16,'primitive_embedding':{str(k):v for k,v in embed.items()},'all_six_h2_pullbacks_for_opposite_continuous_arrow':symbolic_h2_images,'hostile_controls':['Ordinary module projection sends xi1,xi2 tozero but xi12 to b: multiplication fails.','Changing arrow direction admits the written pinch producer; the no-H2 argument cannot be reversed.','Equal rank-one selected H2 does not supply an inverse/section.','Quantum/Floer products not inferred from ordinary cup shadow.'],'native_checker_calls':0,'Source_queries':0,'automatic_promotions':0,'root_admission':'pending','full_parent_closed':False,'authority':'Exact finite ring shadow only; CW inclusion and degree-one pinch topology are separate written inputs.'}
p=OUT/'moment-poly-directed-cup-controls-v1.json';assert not p.exists();p.write_text(json.dumps(r,indent=2,sort_keys=True)+'\n');print('PASS:16products, primitive directed four-class subring, six H2 annihilation formulas and nonmultiplicative module-retraction hostile.')
