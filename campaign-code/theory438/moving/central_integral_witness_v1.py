from pathlib import Path
import json,hashlib
from sage.all import QQ,ZZ,matrix
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
proposal=json.loads((HERE/'central-witness-proposal-v1.json').read_text())
for ref in proposal['pins']:
 raw=(ROOT/ref['path']).read_bytes();assert len(raw)==ref['bytes']and hashlib.sha256(raw).hexdigest()==ref['sha256']
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())['Aoki']
pre=json.loads((ROOT/'campaign-code/theory438/octic/marked-preimages-v1.json').read_text())
mark=json.loads((ROOT/'campaign-code/theory438/octic/galois-marking-output-v1.json').read_text())
H=matrix(QQ,old['integral_basis_coefficients']);U=matrix(ZZ,old['integral_basis_in_orbit_generators'])
P=matrix(QQ,pre['Aoki_coordinate_rows']);Mark=matrix(QQ,mark['Aoki_to_original_marked'])
assert P*Mark==matrix.identity(QQ,4)
keep=set(mark['retained_source_character_indices']);projected=P*H
for col in range(projected.ncols()):
 if col//8 not in keep:
  projected.set_column(col,[0]*4)
piv=H.pivots();Q=projected.matrix_from_columns(piv)*H.matrix_from_columns(piv).inverse()
assert Q*H==projected and Q*Mark==matrix.identity(QQ,4)
W=matrix(ZZ,8*Q);orbits=W*U
# These are complete character equalities in the full rational span, not
# equalities only after rational projection. All other28 blocks vanish.
assert W*H==8*projected and W*Mark==8*matrix.identity(QQ,4)
B=matrix(ZZ,[[1,0,1,-1],[0,1,1,1]])
V=B*orbits
sparse=lambda A:[[{ 'orbit_index':j,'phase':old['phases'][j],'integer_coefficient':int(q)}for j,q in enumerate(row)if q]for row in A.rows()]
out=dict(schema='Theory438CentralIntegralMovingPlaneWitness-v1',status='PASS',automatic_promotions=0,receiver='central Fermat fibre only, with actual coordinate swap sigma=(x1 x3)',basis_targets=['8A','8B','8C','8D'],basis_coordinates_in_Aoki=[[int(q)for q in r]for r in W.rows()],basis_coordinates_in_actual128_orbits=[[int(q)for q in r]for r in orbits.rows()],basis_sparse_terms=sparse(orbits),moving_plane_targets=['8v1','8v2'],moving_plane_sparse_terms=sparse(V),full36_character_identity_verified=True,all_nonretained_character_blocks_zero=True,central_basis_coefficient_optimum=8,optimality='Any common coefficient denominator for v1 orv2 is divisible by8 by the actual Pham periods; these integral orbit combinations divided by8 attain8 on the central fibre.',recipe='For each listed term use sigma^*(g_phase^*[Z_c]-2h^2), with the actual Theory436 residual seed and its chosen c=sqrt(zeta+zeta^3); multiply by the displayed integer. Divide the appropriate 8v row by8 to represent v. Keep the full field and source ideal specifications.',seed_reference='campaign-code/theory436/octic/orbit-lattice-output-v1.json',source_primitive_seed=old['primitive_seed'],moving_realization_claimed=False,residual='These fixed central residual surfaces have not been extended as integral cycles over the moving branch. Ambient integrality and rational moving recipes do not supply that extension.')
(HERE/'central-integral-witness-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',integral_basis_rows=4,orbit_terms=[len(r)for r in sparse(orbits)],moving_terms=[len(r)for r in sparse(V)],central_denominator_optimum=8,moving_realization=False)))
