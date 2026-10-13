"""All85 marks forbid nontrivial all-prism mode deletion on the actual grid."""
from pathlib import Path
from itertools import product,combinations
import json,sys
from sage.all import QQ,ZZ,matrix,vector,CyclotomicField
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_metric as C
def main():
 src=R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json';z=json.loads(src.read_bytes())['full_marked_comparison'];M=matrix(ZZ,z['columns']);assert M.dimensions()==(324,85) and M.rank()==84
 K=CyclotomicField(3);w=K.gen();origins=list(product(range(3),repeat=4));axes=list(combinations(range(4),3));rows=[]
 for q in origins:
  F=matrix(K,4,85)
  for a,S in enumerate(axes):
   for o in origins:
    i=C.cells._address(o,S);c=w**(-sum(x*y for x,y in zip(q,o)))
    for j,v in M.row(i).dict().items():F[a,j]+=c*v
  rk=F.rank();assert rk==(4 if q==(0,0,0,0) else 1)
  rows.append(dict(frequency=list(q),marked_Fourier_rank=int(rk),nonzero_mark=next(j for j in range(85)if F.column(j))))
 assert len(rows)==81 and sum(r['marked_Fourier_rank']for r in rows)==84
 out=dict(schema='Theory395MarkedPrismDPP-v1',automatic_promotions=0,receiver='Literal original periodic3-grid0..3 skeleton and its85 integral marked3cycles',rows=rows,marked_rank=84,
  theorem='Every graded real idempotent P commuting with all four flat creation prisms, their adjoints, and the boundary, and fixing every original85 marked chain, equals identity. Thus no nontrivial orthogonal whole-mode removal/DPP conditioning can satisfy all these guards.',
  derivation='The reviewed all-prism classification gives P=A tensor I_exterior with A translation invariant. On each complex Fourier character A is scalar. The actual85 columns have a nonzero component in every one of81 characters, proved exactly here (rank4 at0, rank1 elsewhere). Fixing these components forces every scalar to1. This applies before positivity or integrality is considered.',
  changed_receiver='After supplying C4 and requiring preservation only of homology classes, the80 nonzero-frequency topcycles are boundaries and harmonic projection can remove them. That weaker requirement fails literal85-chain retention and is not a completion of the current problem.',
  source_application='The conditional projection/Schur DPP identities supply positive volume laws but not these simultaneous chain/prism/mark conditions. Applying whole-pair deletion to the actual full marked receiver yields this exact obstruction; changing observation coordinates alone cannot remove it.',
  successor='Relax an explicit prism requirement or retain marking corrections by an actual chain homotopy with C4; then construct the cup/metric distribution and check original literal marks. Do not call a harmonic quotient all85-retaining.')
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/marked-prism-dpp-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('all81 frequencies present in actual85 marks; only identity under all-prism guards',flush=True)
if __name__=='__main__':main()
