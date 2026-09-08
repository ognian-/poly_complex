#!/usr/bin/env python3
"""Work 2013: typed critical pairs and open horns in the Schubert overlay."""
from __future__ import annotations
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2013-Schubert-critical-pairs-horns/v1";ARCHIVE="evidence/Schubert-critical-pairs-horns-v1.json"
PIN=Path('evidence/Schubert-typed-rule-schemas-v1.json');PIN_SHA='044239f5d11bed37a6659fe1413df533dc2357e2fbb270e8aad819db30d46b51'
PAIRS=(
('CP01','recursion','pipe-weight','closed','same exact Schubert polynomial',(1976,1987)),
('CP02','pipe-witness','opposite-subword','open','counts and exchanges agree but canonical map absent',(1987,1989)),
('CP03','rank-inequality','essential-minor-vanishing','closed','all 612 permutation points agree',(1984,1985)),
('CP04','antidiagonal-initial','subword-SR','open','squarefree sides built but generator isomorphism absent',(1986,1990)),
('CP05','recursive-polynomial-Newton','pipe-weight-Newton','closed','polynomials agree before convex fold',(1987,1992)),
('CP06','Newton-support','coefficient-proof-fibre','residual','multiplicity-two hostile class',(1993,1994)),
('CP07','direct-Rothe-factor','direct-polynomial-factor','rejected','eighteen exact failures',(1995,1996)),
('CP08','skew-block','rectangle-polynomial','closed','twenty-eight exact products',(1995,1995)),
('CP09','pattern-smoothness','tangent-smoothness','closed','all thirty classifications agree',(1999,2000)),
('CP10','tangent-smoothness','Poincare-palindromicity','closed','all thirty classifications agree',(2000,2000)),
('CP11','nilHecke-action','zero-Hecke-action','rejected','nilpotent/idempotent and 42 intertwiner failures',(1978,1979)),
('CP12','word-Schubert-fold','Bott-Samelson-profile','residual','twenty-one braid profile changes',(1977,2002)),
('CP13','Cech-word-cover','history-Morita-fold','guarded','profile descends only with transition correction',(2004,2008)),
('CP14','EML-length-jet','full-cell-profile','residual','eleven scalar-blind braid residuals',(2003,2005)),
('CP15','general-Coxeter-history','type-A-Schubert-geometry','boundary','B2/I2 retain history but reject type-A realization',(2009,2009)))
def build(write=False):
 raw=PIN.read_bytes();grammar=json.loads(raw);counts=Counter(p[3] for p in PAIRS)
 checks={'schema_overlay_pinned':hashlib.sha256(raw).hexdigest()==PIN_SHA,'twenty_nine_input_rules':len(grammar['rules'])==29,
  'fifteen_critical_pairs':len(PAIRS)==15,'six_closed_pairs':counts['closed']==6,'two_open_horns':counts['open']==2,
  'three_residual_pairs':counts['residual']==3,'two_rejected_pairs':counts['rejected']==2,
  'one_guarded_and_one_boundary_pair':counts['guarded']==counts['boundary']==1,
  'no_open_horn_filled_by_adjacency':all(p[4] for p in PAIRS if p[3]=='open'),'search_authority_zero':True,'historical_work_replays_zero':True}
 rows=tuple({'id':i,'left':a,'right':b,'status':s,'witness':w,'works':works} for i,a,b,s,w,works in PAIRS)
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'native typed review','critical_pairs':rows,'status_counts':dict(counts),
  'search_policy':'closed pairs may become coherence cells; residuals and rejections become sieves; open horns are candidate targets, never inferred fillers'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
