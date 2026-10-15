from sage.all import *
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).parent
# Actual CM11 norm difference is zeta11-fixed; sharpen the actual2-torsion target.
triples=list(combinations(range(1,11),3));inv=[t for t in triples if sum(t)%11==0]
assert len(inv)==10
orbits=[];left=set(inv)
while left:
 t=min(left);o=[]
 while t not in o:o.append(t);t=tuple(sorted(3*a%11 for a in t))
 orbits.append(o);left-=set(o)
assert sorted(map(len,orbits))==[5,5]
R=PolynomialRing(GF(2),'x');x=R.gen();A=companion_matrix(sum(x**i for i in range(11)));pairs=list(combinations(range(10),3));W=matrix(GF(2),120,120,lambda i,j:A.matrix_from_rows_and_columns(pairs[i],pairs[j]).det())
assert (W-1).right_kernel().dimension()==10
out={'schema':'Theory416CM11EquivariantDetectorRange-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'Original zeta11-fixed integral norm difference D on J11 overF243 and55 oriented Gysin/Bockstein components','completed_input':'Theory415 actual geometric H3(Q2/Z2(2)) F243-invariants=(Z/2)^120','new_range':'zeta11-fixed geometric image lies in (Z/2)^10; eleven is invertible at2, so averaging preserves exactness and actual integral eigensplitting','zero_sum_character_triples':inv,'Frobenius3_orbits':orbits,'conditional_F3_defined_range_rank':2,'conditional_guard':'Only if actual cycle descendsF3; F243 definition alone supplies rank10, not rank2. F3^5 acts identity modulo2 and each orbit has length5.','original55_missing_producer':'Actual properpush/Bockstein values in the ten named invariant coordinates and integral lift; character projection cannot select any of55 coefficients.','arithmetic_Hochschild_Serre_retained':True,'hostiles':['120-dimensional ambient range is too large for the actual zeta-fixed class.','Do not infer zero detector from rank10, or rank2 withoutF3 descent.']}
(D/'CM11-detector-equivariant-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Actual A5 Cartier rank distinguishes integral lattices sharing the scalar return.
F3=GF(3);cart=matrix(F3,[[0,0],[1,0]]);assert cart.rank()==1
mods=[]
for es in [(1,1,0,0),(1,0,1,0)]:
 FF=matrix(ZZ,4)
 for j,e in enumerate(es):FF[(j+1)%4,j]=(-1 if j==3 else 1)*3**e
 VV=3*FF.inverse();assert all(v in ZZ for v in VV.list()) and FF**4==-9*identity_matrix(ZZ,4)
 am=4-block_matrix([[FF.change_ring(F3),VV.change_ring(F3)]]).rank()
 pair=matrix(ZZ,4)
 for i,j in ([(0,2),(1,3)] if es==(1,1,0,0) else [(0,1),(1,2),(2,3),(0,3)]):pair[i,j]=1;pair[j,i]=-1
 assert FF.transpose()*pair*FF==3*pair and pair.det()%3!=0
 mods.append({'profile':es,'F':[list(map(int,r))for r in FF],'V':[list(map(int,r))for r in VV],'alternating_pairing':[list(map(int,r))for r in pair],'pairing_DVR_unit_determinant':int(pair.det()),'a_number':int(am)})
assert [r['a_number']for r in mods]==[1,2]
(D/'A5-one-step-lattice-separator-output-v1.json').write_text(json.dumps({'schema':'Theory416A5OneStepLatticeSeparator-v1','status':'PASS','automatic_promotions':0,'receiver':'Actual A5=J(y²=x⁵−1)/Z3','actual_Cartier_matrix':[[0,0],[1,0]],'actual_a_number':1,'competing_integral_Dieudonne_models':mods,'new_prospective_result':'Actual Cartier eliminates the alternating superspecial lattice although both have F4=−9. The contiguousprofile is a compatible model, not an identified original integral marking.','missing_producer':'Actual integral comparison basis/unit gauge and pairing transporting original A5 F,V to the compatible model; scalar return and BT1 type do not supply it.','AS3_guard':'Current actual AS3 rank6/a2 receiver is distinct from actualA5 rank4/a1.'},indent=2)+'\n')
# Actual C11 changed Nygaard complexes: first Bockstein map, not just Smith exponents.
K=QuadraticField(-11,'r');rr=K.gen();P=Qp(3,40);rt=next(v for v in P(-11).sqrt(all=True)if(v-1).valuation()>0);emb=K.hom([rt],P)
model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];weights=[1,2,3,4,5,10,9,8,7,6];coef={k:K(model['matrix_coefficients'][str(k)])for k in weights};labels=list(combinations(range(10),2));idx={v:i for i,v in enumerate(labels)};FF=matrix(K,45)
for j,(a,b)in enumerate(labels):
 ka,kb=weights[a],weights[b];im=[weights.index(3*ka%11),weights.index(3*kb%11)];sgn=1 if im[0]<im[1]else-1;FF[idx[tuple(sorted(im))],j]=sgn*coef[ka]*coef[kb]
rows=[]
for n,r in [(1,1),(2,2),(2,1)]:
 Fn=FF**n;ev=[ZZ(emb(next(v for v in Fn.column(j)if v)).valuation())for j in range(45)];N=diagonal_matrix(K,[3**max(r-e,0)for e in ev]);dd=N-Fn*N/3**r
 assert all(v==0 or emb(v).valuation()>=0 for v in dd.list())
 d9=matrix(ZZ,45,45,[int(emb(v).lift())%9 for v in dd.list()]);d3=d9.change_ring(F3);kb=d3.right_kernel().basis_matrix().transpose();lb=d3.left_kernel().basis_matrix();lift=matrix(ZZ,kb.nrows(),kb.ncols(),[int(v)for v in kb.list()]);im=d9*lift;assert all(v%3==0 for v in im.list());beta=lb*matrix(F3,im.nrows(),im.ncols(),[int(v//3)%3 for v in im.list()]);rows.append({'iterate':n,'level':r,'mod3_H0_dimension':kb.ncols(),'mod3_H1_dimension':lb.nrows(),'Bockstein_rank':int(beta.rank()),'Bockstein_matrix':[list(map(int,z))for z in beta],'kernel_basis':[list(map(int,z))for z in kb],'cokernel_dual_basis':[list(map(int,z))for z in lb]})
assert [r['Bockstein_rank']for r in rows]==[0,2,1]
(D/'C11-Bockstein-output-v1.json').write_text(json.dumps({'schema':'Theory416C11ActualBockstein-v1','status':'PASS','automatic_promotions':0,'receiver':'same actual integral C11 exterior-square Nygaard two-term complexes in pinned eigenunit gauge','new_operation':'connecting map H0(C mod3)->H1(C mod3), computed as[D lift/3] in actual cokernel, not inferred only from dimensions','rows':rows,'transport':'Use completed allprecision Cech unit gauge for both terms and beta; no new integral marking invented.','remaining':'Full derived filtered/syntomic realization, actual physical95/state/solid maps and coefficient-semilinear extension comparisons.','hostile':'n1 unitimage beta0 does not persist at n2: criticalrank2 and offcriticalrank1 Bockstein are nonzero.'},indent=2)+'\n')
print('PASS CM11 equivariant range10, A5 integral-lattice separator and C11 actual Bockstein ranks0,2,1')
