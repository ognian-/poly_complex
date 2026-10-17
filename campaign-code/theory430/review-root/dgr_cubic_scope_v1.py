"""Bounded independent cubic-deficit check; no extension of the DGR scope."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
definition=D/'dgr_sections_review_v1.py'
body=definition.read_bytes()
exec(compile(body.decode().split('rows=[]')[0],str(definition),'exec'))
sections=prods+[P,psi,W04]
triples=[(i,j,k)for i in range(6)for j in range(i,6)for k in range(j,6)]
rows=[]
for h,g in [(1,1),(3,2)]:
    I=R.ideal(H-h,G-g)
    cubics=[I.reduce(ph[i]*ph[j]*ph[k])for i,j,k in triples]
    allproducts=[I.reduce(a*b)for a in ph for b in sections]
    seq=[rank(cubics),rank(cubics+[I.reduce(P)]),rank(cubics+[I.reduce(P),I.reduce(Q*P)])]
    whole=rank(allproducts)
    assert seq==[52,53,54] and whole==54
    rows.append(dict(h=h,g=g,ordinary_coordinate_cubic_count=56,
       rank_with_no_addition_then_P_then_QP=[int(n)for n in seq],
       all_linear_times_repaired_quadratic_product_count=144,
       all_product_rank=int(whole),missing_degree_three_classes=['phi0 * P','phi1 * P'],
       affine_representatives=['P','Q*P']))
    print(h,g,'independent lex ranks',seq,'full product rank',whole,flush=True)
T=PolynomialRing(QQ,'t');t=T.gen();F=T.fraction_field()
section=1+F(6*t*(1+t))/(1-t)**3
coordinate=F(1+3*t+6*t**2+6*t**3-3*t**4-3*t**5+2*t**6)/(1-t)**3
assert section-coordinate==3*t**2+2*t**3
out=dict(schema='Theory430IndependentDGRCubicScope-v1',status='PASS',
    transcription='Independent source H/G/phi and lex order, opposite producer variable and monomial order.',
    rows=rows,section_ring_deficit=str(section-coordinate),
    section_ring_formula='h0(O)=1 and h0(nL)=6*n^2 for n>0 on the source smooth type(1,6) abelian surface.',
    pole_argument='div(f)+D>=0 and div(g)+2D>=0 imply div(fg)+3D>=0; equivalently the usual multiplication of sections of L and L^2 lands in L^3. Section membership retains the previously stated source Laurent/geometric hypotheses.',
    grading_guard='P and QP are affine functions representing phi0*P and phi1*P in degree3 of the section ring. P also represents a degree2 section. These graded copies must not be conflated or described as ordinary polynomial-degree3 functions.',
    scope='Actual ranks on the two named fibers; source-conditioned Hilbert comparison. No full-parameter/image/marking theorem or new service.',
    automatic_promotions=0)
(D/'dgr-cubic-scope-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact deficit and both52-to54 checks',flush=True)
