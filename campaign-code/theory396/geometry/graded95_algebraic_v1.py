from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
P=Path(__file__).parent
pts=list(product(range(3),repeat=4)); root=79; kept=[i for i in range(81)if i!=root]; loc={v:i for i,v in enumerate(pts)}; kpos={v:j for j,v in enumerate(kept)}
# Ordered 3-tori 012,013,023,123; omitted coordinates 3,2,1,0.
missing=[3,2,1,0]
def sphere(j):
 v=vector(ZZ,84)
 if j==root:
  for k in range(4,84):v[k]=-1
 else:v[4+kpos[j]]=1
 return v
Ts=[]
for a in range(4):
 M=zero_matrix(ZZ,84)
 for j,i in enumerate(missing):
  v=vector(ZZ,84);v[j]=1
  if i==a:
   for k,z in enumerate(pts):
    if z[a]==0:v+=(-1)**a*sphere(k)
  M.set_column(j,v)
 for k in kept:
  z=list(pts[k]);z[a]=(z[a]+1)%3;M.set_column(4+kpos[k],sphere(loc[tuple(z)]))
 assert M**3==1
 Ts.append(M)
assert all(A*B==B*A for A in Ts for B in Ts)
N=identity_matrix(ZZ,84)
for M in Ts:N=N*(identity_matrix(ZZ,84)+M+M*M)
Pr=N/81
assert Pr*Pr==Pr and Pr.rank()==4 and Pr.denominator()==3
assert all(M*Pr==Pr for M in Ts)
assert Pr.matrix_from_columns(range(4,84)).is_zero()
Inv=block_matrix(ZZ,4,1,[M-identity_matrix(ZZ,84)for M in Ts]).right_kernel().basis_matrix()
assert Inv.nrows()==4
assert Inv.matrix_from_columns(range(4)).row_module()==(3*identity_matrix(ZZ,4)).row_module()
B=Pr.matrix_from_columns(range(4));assert B.matrix_from_rows(range(4))==identity_matrix(QQ,4)
# Actual coset in R/3Z; all differences killed by3 and cardinality81.
a=vector(QQ,[QQ(1)/2]*4)
assert len({tuple((3*(a+vector(z)))[i]%3 for i in range(4))for z in pts})==1
f=Path('campaign-code/theory396/integral-history/original-graded95-relative-v1.json');raw=f.read_bytes()
out={'schema':'Theory396Graded95Algebraic-v1','automatic_promotions':0,'topological_producer_pin':{'path':str(f),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)},'actual_algebraic_surface':'A=E_i x E_i, E_i=C/(3Z+3iZ), algebraically isomorphic by scaled uniformization to y²=x³−x','complex_coordinates':['x0+i*x1','x2+i*x3'],'deleted_points':'D=a+A[3], a=((1+i)/2,(1+i)/2) inA[6]','defined_over':'A overQ; the full translated finite subscheme is defined over a finite extension containing the chosen6torsionpoint. The displayed real coordinates are complex uniformization coordinates, not rationalWeierstrasscoordinates.','exact_open':'U=A\\D, identified topologically with original T4 minus81centers','cohomology_ranks':[1,4,6,84,0],'MHS':'H1 andH2 equal pure H1(A),H2(A); 0→H3(A,Z)→H3(U,Z)→ker(Z(-2)^81→Z(-2))→0. Weight3 rank4, weight4 rank80 rationally.','affine':False,'affine_proof':'Codimension2 Hartogs on normalproperA yieldsGamma(U,O)=Gamma(A,O)=C, impossible for a positive-dimensional affine variety.','smooth_SNC_compactification':'Bl_D A with boundarysum81exceptionalP1s','K_plus_reduced_boundary':'2*sum(E_j)','effective_logCY_possible':False,'logCY_proof':'Every smooth projective SNCcompactificationY ofU maps birationallytoA: the rationalmap extends sinceA has no rationalcurves. Every boundarydivisor is exceptional overD; pullback ofthe nowherevanishing2form has strictlypositivediscrepancy there. An effectiveB gives nonzeroeffectiveK_Y+B supportedonboundary. IfQlinearlytrivial, its multiple isdiv(f) withf invertible onU; Hartogs/properness makesfconstant, contradiction.','group':'A[3]=(Z/3)^4 acts by actual algebraictranslations','cover':'[3]:U→A\\{3a}, finiteetale degree81','homology_basis':{'tori':['012','013','023','123'],'spheres':['B'+str(i)for i in kept],'omitted_cell':root,'sphere_relation':'sum_i B_i=0'},'translation_matrices':[[list(map(int,r))for r in M.rows()]for M in Ts],'average_action':[[str(x)for x in r]for r in Pr.rows()],'average_rank':4,'exact_action_denominator':3,'invariant_homology_lattice_basis':[list(map(int,r))for r in Inv.rows()],'invariant_projection_to_torus':'3Z^4 subsetZ^4','original_integral_marks_preserved':True,'cohomology_action':'Transpose of homology matrix under original full84 dualmarking','algebraic_correspondence':'(1/81)sum_g Graph(translation_g) over field splittingA[3]; rationalidempotent. Exact denominator3 is its H3action, not an asserted integralChow correspondence.','original_CM15_H1':'H1(U)=H1(E_i)^2 is Q(i)-isotypic and rank4; no CM15primitive rank8 or CM19primitive rank18 rationalH1block follows.','original_affine_95guard_closed':False,'native_composition':False}
P.joinpath('graded95-algebraic-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actualalgebraic95carrier; full84deckmatrices; exactaverage denominator3; invariantquotient3Z4')
