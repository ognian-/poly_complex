"""Reconstruct the full local Ad-minus-I lattices from the proposed actual g's."""
from sage.all import *
from pathlib import Path
import json
OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[2]
old=json.loads((ROOT/'campaign-code/theory393/geometry/ramified-cm-types-v1.json').read_text())['CM15_ramified']
proposed=json.loads((ROOT/'campaign-code/theory394/geometry/ramified-coinvariants-v1.json').read_text())
K=CyclotomicField(15); z=K.gen(); conjugate=K.hom([z**-1]); H=diagonal_matrix(K,[2,2,3-2*(z+z**-1)])
L=matrix(QQ,old['integral_Lie_basis']); piv=L.pivots(); inv=L.matrix_from_columns(piv).inverse()
basis=[matrix(K,3,[K(list(row[8*j:8*(j+1)])) for j in range(9)]) for row in L]
def coeffs(M):
    return vector(QQ,[c for a in M.list() for c in a.vector()])
rows=[]
for record in proposed['rows']:
    p=record['prime']; im=[]
    for entry in record['actual_elements']:
        g=matrix(K,[[sage_eval(a,locals={'zeta15':z}) for a in row] for row in entry['matrix']]); gi=g.inverse()
        assert g.det()==1 and g.transpose().apply_map(conjugate)*H*g==H
        assert coeffs(g).denominator()%p and coeffs(gi).denominator()%p
        for X in basis:
            raw=coeffs(g*X*gi-X); co=vector(QQ,[raw[i] for i in piv])*inv
            assert co*L==raw and co.denominator()%p
            im.append(co)
    A=matrix(QQ,im); den=A.denominator(); assert den%p
    smith=[a for a in (den*A).change_ring(ZZ).elementary_divisors() if a]
    assert len(smith)==32
    vals=[int(a.valuation(p)) for a in smith]
    assert vals==record['local_cokernel_Smith_valuations']
    rows.append(dict(prime=p,actual_matrices=len(record['actual_elements']),Lie_generators=32,Ad_images=len(im),Smith_valuations=vals,loss=max(vals),minimum_depth=record['depth']))
    print(p,len(im),vals,flush=True)
(OUT/'ramified-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory394IndependentRamifiedReview-v1',automatic_promotions=0,rows=rows,full_input_Lie_basis_inherited=True,finite_Newton_argument='Written independently in review-derivations-v1.md'),indent=2)+'\n')
