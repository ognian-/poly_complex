"""Actual e-projection of the permuted surface in the old regular24 chart."""
from sage.all import QQ, matrix, vector, prod
from pathlib import Path
import sys,json,hashlib
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];sys.path.insert(0,str(ROOT))
import orbit_core_v1 as core
import sympy as sp
from apoly import theory293_hodge as old

K,L,R,x,F,z,c,s,D,PS=core.setup()
Q=-PS/4
sigma=R.hom([x[0],x[3],x[2],x[1],x[4],x[5]],R)
assert sigma(F)==F
source_permuted=-sigma(Q)  # determinant of the transposition on source Omega
oldframe_permuted=-source_permuted # inherited Omega is minus source Omega
assert oldframe_permuted==sigma(Q)
chars=old.CHARACTERS
v=vector(L,[oldframe_permuted.monomial_coefficient(prod(q**(a-1)for q,a in zip(x,alpha)))if sum(alpha)==24 else 0 for alpha in chars])
source_v=-v
special=old.special_cycles();C=special['initial_residue_columns']

def evaluate(co):
    p=sp.Poly(sp.expand(co),old.a,old.ZETA)
    return sum(QQ(str(q))*c**i*z**j for (i,j),q in p.terms())

M=matrix(L,C.rows,C.cols,[evaluate(q)for q in list(C)])
coordinates=M.solve_right(v)
assert M*coordinates==v and all(q in QQ for q in coordinates)
coords=list(map(QQ,coordinates))
retained=[i for i,a in enumerate(v)if a]
assert len(retained)==4
remaining=[]
for ex,co in oldframe_permuted.dict().items():
    alpha=tuple(int(a+1)for a in ex)
    if alpha not in chars:remaining.append({'character':alpha,'coefficient_basis':core.coefficient_data([co])[0]})
assert len(remaining)==4
# Exact cycle projection e is the already-defined rational family group projector;
# compare its literal ANN test as a separate implementation of membership.
ANN={tuple(n*a%8 for a in (-1,-1,2,2))for n in (1,3,5,7)}
keep=[ex for ex in oldframe_permuted.dict()if tuple((ex[j]+1)%8 for j in (3,4,2,5)) in ANN]
assert {tuple(int(a+1)for a in ex)for ex in keep}=={chars[i]for i in retained}
oldGram=matrix(QQ,[[QQ(str(Cij))for Cij in row]for row in special['Gram_A_B_C_D'].tolist()])
square=vector(QQ,coords)*oldGram*vector(QQ,coords)
poly=R({tuple(a-1 for a in chars[i]):v[i]for i in retained})
socle=tuple([6]*6);coeff=(poly*poly).monomial_coefficient(prod(q**6 for q in x))
assert square==-16*coeff/8**7
assert -v!=v # omitting the transposition determinant reverses the marked vector
pins=[]
for p in [ROOT/'apoly/theory293_hodge.py',ROOT/'apoly/theory291_hodge_cycles.py',HERE/'orbit_core_v1.py',HERE/'marked_permutation_v1.py']:
 b=p.read_bytes();pins.append({'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
out={'schema':'Theory436PermutedOcticOriginal24-v1','status':'PASS','automatic_promotions':0,'atlas_mutations':0,
 'receiver':'e-projection of sigma^*S, sigma swaps x1 and x3 on the actual central signed octic; distinct from unpermuted S and moving Xi',
 'permutation':[0,3,2,1,4,5],'permutation_determinant':-1,'source_Omega_to_old_Omega':-1,
 'source_residue_polynomial':'-Q_S(x0,x3,x2,x1,x4,x5)','old_frame_residue_polynomial':'Q_S(x0,x3,x2,x1,x4,x5)',
 'original24_characters':chars,'original24_column':core.coefficient_data(v),
 'original_cycle_basis':['A','B','C','D'],'coordinates_in_original_cycle_basis':list(map(str,coords)),
 'basis_Gram':[[int(q)for q in row]for row in oldGram.rows()],'projected_square':str(square),
 'retained_row_indices':retained,'retained_characters':[chars[i]for i in retained],
 'four_nonprojected_terms':remaining,'unprojected_class_fully_in_original24':False,
 'independent_checks':['actual signed F preserved by sigma','determinant -1 on Omega','old source orientation -1 reconciled','literal e-character ANN test equals four retained regular24 entries','M_293 times coordinates equals all24 entries','source socle square equals old Gram square'],
 'hostile':'Omitting the permutation determinant yields the negative marked column while leaving its square unchanged; square alone does not certify the marking.',
 'nonclaims':['This is a rational e-projected cycle class, not an integral projector','No original24 statement for all of unpermuted S','No moving Xi marking or family continuation inferred','No original Betti integral lattice saturation'],
 'dependencies':pins}
with (HERE/'marked-permutation-output-v1.json').open('x')as fh:json.dump(out,fh,indent=2);fh.write('\n')
print(json.dumps({'status':'PASS','coordinates':list(map(str,coords)),'square':str(square),'remaining_terms':len(remaining)}),flush=True)
