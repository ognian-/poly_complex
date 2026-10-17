"""Actual signed PBW pair relators and triple overlap on full retained finite strands."""
from sage.all import *
from pathlib import Path
from itertools import combinations,permutations
import gzip,json
D=Path(__file__).resolve().parent;R=D.parents[2]
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
Ts={}
for p in ['campaign-code/theory428/integral-history/multiplication-matrices-v1.json.gz','campaign-code/theory429/integral-history/multiplication24-v1.json.gz']:
 d=json.loads(gzip.decompress((R/p).read_bytes()));Ts.update({tuple(map(int,k.split(','))):unpack(v)for k,v in d.items()})
rows=[]
for degree in range(5):
 for strand in [22,23]:
  for i,j in combinations(range(3),2):
   residual=Ts[strand+1,j,degree]*Ts[strand,i,degree]+Ts[strand+1,i,degree]*Ts[strand,j,degree];assert residual==0
   rows.append(dict(chain_degree=degree,strand=strand,pair=[i,j],all_matrix_entries_zero=True,shape=list(residual.dimensions())))
 print('pairs degree',degree,flush=True)
 diamonds=[]
 for w in permutations(range(3)):
  op=Ts[24,w[2],degree]*Ts[23,w[1],degree]*Ts[22,w[0],degree]
  canonical=Ts[24,2,degree]*Ts[23,1,degree]*Ts[22,0,degree];sg=(-1)**sum(w[i]>w[j]for i in range(3)for j in range(i+1,3));assert op==sg*canonical
  diamonds.append(dict(word=w,sign=sg,full_matrix_identity=True))
 rows.append(dict(chain_degree=degree,strand=22,triple_overlap_paths=diamonds))
out=dict(schema='Theory430ActualSignedPBWOverlap-v1',status='PASS',receiver='Actual original signedPBW module action on finite chain degrees0..4, strands22through25',pair_relator_matrix_checks=30,triple_rewrite_matrix_checks=30,rows=rows,conclusion='All actualpair relators T_jT_i+T_iT_j vanish and all sixthree-letter reorderings agree withsigned canonical product, in every availablechain degree. This supplies the finite operator-levelPBWdiamond omitted by merewordassociativity probes.',guard='Finite operator-level module relation/overlap, not a uniform PBWsyzygy resolution, a module-linear contraction, diagonal/cup producer, H4exactness or originalarithmetic4cell. Highercoherence of comparison fillers remains distinct.',automatic_promotions=0)
(D/'pbw-overlap-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualPBW pair30 triple30',flush=True)
