"""Compare the actual sector-fibre metric with its marked period quotient."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import sys
from sage.all import QQ, matrix, vector

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C

def encode(M):
    return [[str(q) for q in row] for row in M.rows()]

def main():
    source='campaign-code/theory386/integral-history/work2-metric-v1.json.gz'
    raw=(ROOT/source).read_bytes()
    p=json.loads(gzip.decompress(raw))['points'][0]
    entries=p['entire_sector_metric_minima']
    U=matrix(QQ,[list(map(QQ,e['scaled_minimizer'])) for e in entries])
    E=matrix(QQ,[U.row(i)-U.row(0) for i in range(1,24)])
    N=matrix(QQ,[e['integer_periods'] for e in entries])
    deltaN=matrix(QQ,[N.row(i)-N.row(0) for i in range(1,24)])
    weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
    cycles=[C.boundary(4,{v:1},C.COMPLETED) for v in range(81)]
    cycles += [C.coordinate_inclusion(3,{I:1}) for I in C.AXIS_SETS[3]]
    A=matrix(QQ,[[c.get(i,0) for i in range(324)] for c in cycles])
    B=A*matrix.diagonal(weights)
    assert E*B.transpose()==-deltaN
    e_indices=list(E.transpose().pivots())
    base=E.matrix_from_rows(e_indices)
    image=(-deltaN).matrix_from_rows(e_indices)
    K=image.left_kernel().basis_matrix()
    gauge=K*base
    assert gauge.rank()==K.nrows() and gauge*B.transpose()==0
    print('span',base.nrows(),'period rank',deltaN.rank(),'period-zero span',gauge.nrows(),flush=True)
    # Produce actual rational primitives for these newly found zero-period
    # directions; no claim of integral primitives after arbitrary normalization.
    d=matrix(QQ,[[col.get(j,0) for j in range(486)]
                 for col in C.boundary_columns(3)])
    raw_gauge=gauge*matrix.diagonal(weights)
    primitives=d.solve_right(raw_gauge.transpose())
    assert d*primitives==raw_gauge.transpose()
    print('all rational coboundary primitives checked',flush=True)
    # The full Q-orthogonal quotient by ALL original coboundaries, not only
    # the15-dimensional part lying in the affine span of this finite fibre.
    independent=list(B.transpose().pivots())
    T=B.matrix_from_rows(independent)
    rhs=(-deltaN).matrix_from_columns(independent)
    coefficients=(T*T.transpose()).solve_right(rhs.transpose()).transpose()
    harmonic=coefficients*T
    assert harmonic*B.transpose()==-deltaN
    vertical=E-harmonic
    assert vertical*B.transpose()==0 and harmonic*vertical.transpose()==0
    full_gram=E*E.transpose()
    quotient_gram=harmonic*harmonic.transpose()
    vertical_gram=vertical*vertical.transpose()
    assert full_gram==quotient_gram+vertical_gram
    print('full/quotient/vertical ranks',full_gram.rank(),quotient_gram.rank(),vertical_gram.rank(),flush=True)
    payload={'schema':'Theory387Work2PeriodQuotient-v1','automatic_promotions':0,
      'authority':'exact computational candidate pending independent reconstruction',
      'source':{'path':source,'bytes':len(raw),'sha256':sha256(raw).hexdigest()},
      'point_count':24,'cochain_affine_rank':int(E.rank()),
      'period_affine_rank':int(deltaN.rank()),'period_zero_affine_span_dimension':int(gauge.rank()),
      'independent_edge_indices':e_indices,'period_changes':encode(deltaN),
      'gauge_combinations_of_independent_edges':encode(K),
      'gauge_primitive_columns':encode(primitives),
      'harmonic_edge_vectors':encode(harmonic),
      'full_gram':encode(full_gram),'quotient_gram':encode(quotient_gram),
      'vertical_gram':encode(vertical_gram),
      'full_period_rank':int(B.rank()),'quotient_affine_rank':int(harmonic.rank()),
      'vertical_affine_rank':int(vertical.rank()),
      'exact_pythagorean_gram_decomposition':True,
      'coefficient_guard':'Rational cochain quotient by original rational coboundaries; integral lattice and all period markings retained separately.',
      'nonclaims':['Orthogonal quotient representatives need not obey the optimum minimax box.',
                   'No canonical selector across integer sectors.',
                   'No geometric native-vertex realization or Hodge-cycle producer.']}
    target=Path(__file__).with_name('work2-period-quotient-v1.json.gz')
    target.write_bytes(gzip.compress(json.dumps(payload,sort_keys=True).encode(),mtime=0))

if __name__=='__main__':main()
