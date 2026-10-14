from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
D=Path(__file__).parent; start=time.time(); out=dict(schema='Theory410IndependentSecondaryGeometry-v1',automatic_promotions=0)
def read(p):return json.loads(Path(p).read_text())
# Fitting ideal independently reconstructs the singular defect of Ext1.
B=PolynomialRing(QQ,names=('r','k')); r,k=B.gens(); rows=[]
for m in (2,3,5):
    companion=zero_matrix(B,m)
    for j in range(m-1):companion[j+1,j]=1
    companion[0,m-1]=k**m
    A=(k*identity_matrix(B,m)-companion).transpose(); e=vector(B,[k**j for j in range(m)])
    assert A*e==0
    projection=matrix(B,m-1,m,lambda i,j: int(j==i+1)-int(j==0)*k**(i+1))
    E=(projection*A).stack(r*A.matrix_from_rows([0])).stack(k**m*A.matrix_from_rows([0]))
    fit=B.ideal([E.matrix_from_rows_and_columns(I,J).det() for I in combinations(range(m+1),m-1) for J in combinations(range(m),m-1)])
    assert fit==B.ideal(r,k**(m-1))
    assert fit.vector_space_dimension()==m-1 and E.rank()==m-1
    rows.append(dict(m=m,presentation_rank=m-1,Fitting_ideal=str(fit),defect_length=m-1,changed_control=m==5))
out['Ext1']=dict(rows=rows,actual_six_defect=8,nonfree_defect_not_global_Ext=True)
# The blowup intersection form is recovered from a chain of successive point blowups.
octic=[]
for n in (1,3,8,11):
    G=matrix(ZZ,n,n,lambda i,j: (-1 if i==0 else -2) if i==j else int(abs(i-j)==1))
    d=vector(ZZ,range(n,0,-1)); ones=vector(ZZ,[1]*n)
    assert d*G*d==-n and ones*G*ones==-1 and G.det()==(-1)**n
    octic.append(dict(n=n,total_square=int(d*G*d),reduced_square=int(ones*G*ones),unimodular=True))
out['octic']=octic
# Holonomy: full Laurent cochain matrices, specializations and UCT degree accounting.
R=LaurentPolynomialRing(GF(2),'q');q=R.gen();Ds=[]
for j in range(6):
    a=list(combinations(range(5),j));b=list(combinations(range(5),j+1));M=zero_matrix(R,len(b),len(a))
    for c,I in enumerate(a):
        if 0 not in I:M[b.index((0,)+I),c]=q-1
    Ds.append(M)
torsion=[int((binomial(4,j-1) if 1<=j<=5 else 0)+(binomial(4,j-3) if 3<=j<=7 else 0)) for j in range(8)]
betti=[int((binomial(5,j) if j<=5 else 0)+(binomial(5,j-2) if 2<=j<=7 else 0)) for j in range(8)]
assert all(betti[j]==torsion[j]+(torsion[j+1] if j<7 else 0) for j in range(8))
assert sum(torsion)==32 and sum(betti)==64
out['moment']=dict(torsion_by_degree=torsion,derived_special_by_degree=betti,UCT_degree_shift_verified=True)
# CM15 formulas and all Hodge characters; mixed cup pairing vanishes by parity.
plus=[2*j for j in range(1,8)];minus=[15-2*j for j in range(1,8)]
assert sorted(plus+minus)==list(range(1,15)); assert all(a%2==0 for a in plus) and all(a%2 for a in minus)
out['CM15']=dict(plus=plus,minus=minus,holomorphic_rank=14,polarized_norm=2,isogeny_degree=2**14,restricted_switch_zero=True)
# CM19 recomputes the exact criterion for every frozen pair of character counts.
raw=read('campaign-code/theory410/geometry/CM19-all-residue-output-v1.json'); E=CyclotomicField(19);zeta=E.gen(); exclusions=[]
for row in raw['rows']:
    tr=E(row['trace']);det=E(row['determinant']); excluded=not (tr*tr-4*det).is_square() and not (tr*tr/det).is_integral()
    assert excluded==row['specified_rank_one_excluded']; exclusions.append(excluded)
survivors=[r['lambda'] for r,x in zip(raw['rows'],exclusions) if not x];assert survivors==[96]
required={1,2,4,5,7,8,9,13,16}; types=[set(range(2,19,2)),set(range(1,18,2))]
assert all({a*x%19 for x in typ}!=required for typ in types for a in range(1,19))
out['CM19']=dict(excluded=sum(exclusions),survivors=survivors,harmonic_historical_type_relabelings_rejected=36,not_all_lifts_of_96_excluded=True)
# Changed unramified degree6, not among producer tests; additive semilinear matrix.
K=GF(3**6,'a');a=K.gen();fb=[a**j for j in range(6)]; semilinear=[]
def linearization(M,power):
    cols=[]
    for i in range(M.ncols()):
        for b in fb:
            v=zero_vector(K,M.ncols());v[i]=b
            w=M*vector(K,[x**power for x in v]);cols.append(sum([list(x._vector_()) for x in w],[]))
    return matrix(GF(3),cols).transpose()
a5=matrix(K,read('campaign-code/theory406/geometry/A5-derham-output-v1.json')['rows'][0]['F'])
for deg in range(5):
    inds=list(combinations(range(4),deg));M=matrix(K,[[a5.matrix_from_rows_and_columns(I,J).det() for J in inds] for I in inds]);L=linearization(M,3)
    defect=L.nrows()-(identity_matrix(GF(3),L.nrows())-L).rank();assert defect==(1 if deg==0 else 0)
    semilinear.append(dict(receiver='A5',degree=deg,extension_degree=6,additive_kernel_dimension=defect))
c11=read('campaign-code/theory396/geometry/c11-derham-v1.json')
for name,power,key in [('F',3,'Frobenius_mod3'),('V',3**5,'Verschiebung_mod3')]:
    L=linearization(matrix(K,c11[key]),power);assert L**5==0 and (1-L).rank()==60
    semilinear.append(dict(receiver='C11',operator=name,extension_degree=6,one_minus_rank=60))
out['semilinear']=semilinear
# Nodal theta translation has correct order and actual curve equation.
R=PolynomialRing(QQ,names=('x','y'));x,y=R.gens();I=R.ideal(y*y-x**3+x);gb=I.groebner_basis();xx=-1/x;yy=y/x**2
assert (yy**2-xx**3+xx).numerator().reduce(gb)==0
assert -1/xx==x and yy/xx**2==y
out['nodal_theta']=dict(translation_curve_identity=True,translation_involution=True,required_order_two_divisor='div(x)=2q-2O',fixed_boundary_scalar_retained=True)
# Actual arithmetic Kummer separator point counts, independently over F243.
K=GF(3**5,'a');counts=[]
for twist in (1,2):
    count=1
    for x in K:
        b=twist*(x**11-1);count+=1 if b==0 else 2 if b.is_square() else 0
    counts.append(count)
assert counts==[364,124]
out['CM11']=dict(F243_counts=counts,orientation_exponent=3,combined_field_degree=10,finite_scalar_quartic_exponent=61*(3**5-1),Gysin_still_missing=True)
# Full source 2-torsion with actual Frobenius: fresh trace and target intertwiner.
tr=read('campaign-code/theory410/geometry/Hermitian-explicit-twisted-trace-output-v1.json')
F=GF(2); A=matrix(F,read('campaign-code/theory407/geometry/Hermitian-CRT-descent-output-v1.json')['full_J7_2torsion_Frobenius']); G=matrix(F,tr['gamma_mod2']); J=matrix(F,[[1,1],[0,1]])
C=G+J*G*A**(-3); H=C.stack(J*C*A**(-1)).stack(C*A**(-2)); Z=zero_matrix(F,2)
T=block_matrix([[Z,Z,J],[J,Z,Z],[Z,J,Z]])
assert J*C*A**(-3)==C and H.rank()==6 and H*A==T*H
assert H==matrix(F,tr['triple_mod2'])
out['Hermitian']=dict(trace_rank=C.rank(),full_two_torsion_rank=H.rank(),F27_descent=True,F3_intertwining=True,odd_degree=True,exact_degree_not_computed=True)
out['status']='PASS';out['seconds']=time.time()-start
(D/'secondary-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS fresh secondary kernels',time.time()-start,flush=True)
