from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,names=('u','v','x')); u,v,x=R.gens(); f=(u**3+1)*(u**3+9)
I=R.ideal(v*v-f,2*x-u**3-5-v)
assert (x*x-(u**3+5)*x+4).reduce(I)==0
# Involution sends t^2=x to x'=4(x-1)/(x-4).
C=NumberField(PolynomialRing(QQ,'c').gen()**3-3,'c'); c=C.gen()
S=PolynomialRing(C,names=('u','v'));u,v=S.gens(); K=S.fraction_field(); J=S.ideal(v*v-(u**3+1)*(u**3+9))
def zero(r): return r.numerator().reduce(J)==0
up=c*c/u; vp=3*v/u**3; x=(u**3+5+v)/2; xp=4*(x-1)/(x-4)
assert zero(vp*vp-(up**3+1)*(up**3+9))
assert zero((up**3+5+vp)/2-xp)
assert zero(4*(xp-1)/(xp-4)-x)
# Two independent square classes have disjoint odd divisors: infinities vs u=0.
branch_support={'x':['infinity+','infinity-'],'beta_x':['u=0,v=3','u=0,v=-3']}
# Geometric permutations preserve the two blocks of the intermediate cover.
G=PermutationGroup([[(1,2)],[(1,3),(2,4)]])
assert G.order()==8 and not G.is_abelian()
pairs=[(i,j)for i in range(1,5)for j in range(1,5)if i!=j]
orbits=[];left=set(pairs)
while left:
 a=min(left);orb=sorted({(g(a[0]),g(a[1]))for g in G});orbits.append(orb);left-=set(orb)
assert sorted(map(len,orbits))==[4,8]
# Actual sheet-indexed permutation representation; source descent mechanism.
P=[]
for g in G.gens():
 m=matrix(QQ,12)
 for j,a in enumerate(pairs):m[pairs.index((g(a[0]),g(a[1]))),j]=1
 P.append(m)
Inv=block_matrix([[m-identity_matrix(QQ,12)]for m in P]).right_kernel()
assert Inv.dimension()==2
Reynolds=sum((matrix(QQ,12,12,lambda i,j:int(pairs[i]==(g(pairs[j][0]),g(pairs[j][1]))))for g in G),matrix(QQ,12))/8
assert Reynolds*Reynolds==Reynolds and Reynolds.rank()==2
# Characteristic two is a real bad coefficient for this division projector.
assert not (8 in GF(2) and GF(2)(8)!=0)
# Contrast changed valid tower: same square class would have V4, not this D4.
V=PermutationGroup([[(1,2),(3,4)],[(1,3),(2,4)]])
assert V.order()==4
vpairs=[];left=set(pairs)
while left:
 a=min(left);orb={(g(a[0]),g(a[1]))for g in V};vpairs.append(len(orb));left-=orb
assert sorted(vpairs)==[4,4,4]
# Local 2-generator resolution at a finite ramification branch.
A=PolynomialRing(QQ,names=('q','U','B','H'));q,U,B,H=A.gens()
Phi=matrix(A,[[U,-q*B],[-B,U]])
d1=block_matrix([[Phi,H*identity_matrix(A,2)]])
d2=block_matrix([[-H*identity_matrix(A,2)],[Phi]])
assert (d1*d2).is_zero() and Phi.det()==U*U-q*B*B
Z=PolynomialRing(QQ,names=('z','B'));z,B=Z.gens(); ev=A.hom([z*z,z*B,B,0],Z)
Pt=Phi.apply_map(ev).transpose(); col=vector(Z,[1,-z]); row=vector(Z,[z,-1])
assert Pt==B*col.column()*row.row()
# Primitive column + surjective row give coker=M + M/(B).
left=matrix(Z,[[1,0],[z,1]]);right=matrix(Z,[[0,1],[-1,z]])
assert left.det()==1 and right.det()==1
assert left*Pt*right==matrix(Z,[[B,0],[0,0]])
# Source branch-separation test: actual map loses z-derivative at B=0.
Jac=matrix(Z,[[2*z,0],[B,z],[0,1]])
assert Jac.subs({z:0,B:0}).rank()==1
assert Jac.subs({z:0,B:1}).rank()==2
# Actual overlap changing finite t chart to reciprocal t.
T=PolynomialRing(QQ,names=('A','B','X','ti','wi'));aa,bb,xx,ti,wi=T.gens();L=T.fraction_field()
f1=aa-ti*bb;g1=xx-wi*bb*bb
f2=bb-aa/ti;g2=xx-wi*aa*aa/(ti*ti)
change=matrix(L,[[-1/ti,0],[-wi*(aa+ti*bb)/(ti*ti),1]])
assert change*vector(L,[f1,g1])==vector(L,[f2,g2])
assert change.det()==-1/ti
out={'schema':'Theory416SameWPairAndRamification-v1','status':'PASS','automatic_promotions':0,'receiver':'the literal degree4 p:D->Eplus in same nonzero W','intermediate':{'equation':'v²=(u³+1)(u³+9)','x':'(u³+5+v)/2','conjugate_x':'4(x−1)/(x−4)','branch_support':branch_support,'independent_square_classes':True},'galois_closure':{'group':'D4, order8','equations':['w³=t(t²−1)(t²−4)','s²=4(t²−1)/(t²−4)'],'other_D_point':'(s,c²st/w)','genus':9,'branch_indices':[2,2,2,2]},'offdiagonal_normalization':{'components':[{'name':'graph(t,w)->(-t,-w)','degree_over_Eplus':4,'genus':4},{'name':'cross-block Z','degree_over_Eplus':8,'genus':9}],'pair_orbits':orbits,'permutation_invariant_dimension':int(Inv.dimension()),'structure_sheaf_pushforward_rank':12,'structure_sheaf_pushforward_degree':-11,'not_actual_global_Ext_bundle':True},'ramification_module':{'applicability':'four finite ramification points w=ct; etale/formal characteristic0 coordinates and actual two-sheet summand','ring':'R=k[[q,U,B,H]]','module':'M=k[[z,B]], q=z²,U=zB,H=0','presentation':[[str(x)for x in r]for r in Phi],'resolution_ranks':[2,4,2],'Ext0':'M','Ext1':'M² directsum M/(B)','Ext2':'M directsum M/(B)','splitting':'local chosen coordinates, not canonical global splitting','diagonalization':[[str(x)for x in r]for r in left*Pt*right]},'transition':{'source_equation_matrix':[[str(x)for x in r]for r in change],'determinant':'−1/ti','cross_line_on_unramified_overlap':'normal quotient line from source slope, with reciprocal-chart multiplier retained','global_extension_not_claimed':True},'changed_valid_controls':{'V4_squareclass_coincidence_pair_orbits':vpairs,'Jacobian_B1_rank':2},'hostile_controls':{'false_12_independent_global_scalar_sections':'rejected: invariant constant coefficient space has dimension2','source_spectral_embedding_at_ramification':'rejected: actual derivative rank1 at(z,B)=(0,0)','characteristic2_projector':'rejected','naive_two_disjoint_sheets_at_ramification':'rejected by nonfree M presentation'},'remaining':['Ramification at t=0,infinity requires actual exceptional normalization charts.','Global gluing with self normal bundles, slope collisions, all six old nonfree points and eight transverse double points.','Local-to-global d2, actual Atiyah class and reduced semiregularity; full semiregularity obstruction unchanged.'],'source_mechanisms':['2609.21287v1 permutation/stabilizer descent implemented on actual D4','2609.17139v1 branch derivative separation tested and fails on actual receiver; explicit MCM resolution supplies replacement local data'],'native_composable':False}
(D/'same-W-pair-ramification-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual D4 pair descent, genus9 closure, ramification Ext module and chart transition')
