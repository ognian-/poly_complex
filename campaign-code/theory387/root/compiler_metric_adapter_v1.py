"""Consume an actual divisor-recipe Gram; retain Galois and cycle guards."""
from hashlib import sha256
from pathlib import Path
import json
from sage.all import QQ, matrix, vector, factorial

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def enc(M): return [[str(q) for q in row] for row in M.rows()]
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    path=HERE.parent/'geometry/CM11-special-orbits-v1.json'
    z=json.loads(path.read_text())
    G=matrix(QQ,z['rosati_gram']);T=matrix(QQ,z['galois_matrix'])
    # Stored Galois rows are the images of basis divisors.
    assert T*G*T.transpose()==G and T**5==matrix.identity(QQ,25)
    assert G.det()==3**30*11**22
    fixed=matrix(QQ,z['fixed_integral_recipe_basis'])
    assert fixed*T==fixed and fixed.rank()==5
    FG=fixed*G*fixed.transpose()
    assert FG==matrix(QQ,z['fixed_recipe_gram'])
    projector=sum([T**i for i in range(5)],matrix(QQ,25))/5
    assert projector**2==projector and projector.rank()==5
    assert projector*G==G*projector.transpose()
    vertical=matrix.identity(QQ,25)-projector
    assert projector*G*vertical.transpose()==0
    assert G==projector*G*projector.transpose()+vertical*G*vertical.transpose()
    # Fractional coefficients are a literal obstruction to treating averaging
    # as an integral recipe operation without a separate descent construction.
    denominators=sorted(set(int(q.denominator()) for q in projector.list()))
    assert 5 in denominators
    output=json.loads((HERE/'metric-service-examples/cm11-rosati-input-v1-output.json').read_text())
    simplex=next(s for s in output['simplices'] if s['dimension']==25)
    assert QQ(simplex['gram_determinant'])==G.det()
    assert QQ(simplex['cayley_menger_determinant'])==2**25*G.det()
    assert QQ(simplex['squared_volume'])==G.det()/factorial(25)**2
    # Geometric cup product is indefinite, so cannot be substituted into the
    # positive Rosati receiver merely because both forms come from divisors.
    cup=matrix(QQ,z['cup_gram'])
    assert cup[0,0]==20 and cup[1,1]==-8
    cup_trace=vector(QQ,G.row(0))
    assert cup==cup_trace.column()*cup_trace.row()-G
    out=dict(schema='Theory387CompilerMetricAdapter-v1',automatic_promotions=0,
      inputs=[pin(path),pin(HERE/'metric-service-examples/cm11-rosati-input-v1-output.json')],
      divisor_recipe_dimension=25,rosati_determinant=str(G.det()),
      cayley_menger_determinant=str(2**25*G.det()),
      simplex_volume=str(QQ(3**15*11**11)/factorial(25)),
      metric_normalization=z['Rosati_metric_normalization'],
      galois_action_convention='Rows are images of basis divisors; T G T^t=G.',
      galois_isometry_checked=True,galois_fixed_rank=5,
      rational_reynolds_projector=enc(projector),averaging_denominators=denominators,
      exact_orthogonal_gram_split=True,fixed_recipe_gram=enc(FG),
      fixed_recipe_determinant=str(FG.det()),
      hostile_cup_metric_negative_norm=str(cup[1,1]),
      authority='Exact adapter from separately constructed actual finite-field divisor recipes; geometric input authority remains subject to independent review.',
      nonclaims=['No full integral Neron-Severi saturation from recipe Gram.',
       'Rational Reynolds averaging is not an integral divisor recipe or a Chow descent proof.',
       'The characteristic3 recipe block does not give characteristic0 Hodge cycles or rational CM15 H1 maps.',
       'Cayley determinants measure this declared Rosati configuration, not volumes of the underlying varieties.',
       'Global native Source evaluator unchanged.'],native_composable=False)
    (HERE/'compiler-metric-adapter-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:out[k] for k in ['divisor_recipe_dimension','galois_fixed_rank','averaging_denominators','fixed_recipe_determinant','hostile_cup_metric_negative_norm']}))

if __name__=='__main__': main()
