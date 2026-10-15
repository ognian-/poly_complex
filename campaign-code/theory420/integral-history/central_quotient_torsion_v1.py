from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
old=json.load(open('campaign-code/theory419/integral-history/central-quotient-polarization-v1.json'));r=next(z for z in old['rows']if z['central_quotient_vector']==[1,2,2]);S=matrix(ZZ,r['isogeny_columns']);Q=matrix(ZZ,r['pullback_polarization']);Si=S.inverse();ker=set(tuple(x-floor(x)for x in Si*vector(ZZ,v))for v in product(range(4),repeat=4));assert len(ker)==8
orders={v:lcm(x.denominator()for x in v)for v in ker};assert sorted(orders.values())==[1,2,2,2,4,4,4,4]
for u in ker:
 assert all(x in ZZ for x in S*vector(QQ,u))
 for v in ker:assert vector(QQ,u)*Q*vector(QQ,v)in ZZ
# GenuinealgebraicCMsourcefor E_(3i), using therealcyclic3quotientofE_i.
K=QQbar;E=EllipticCurve(K,[0,0,0,-1,0]);x=(K(1)+K(3).sqrt()*K(2)/3).sqrt();y=(x**3-x).sqrt();P=E(x,y);assert 3*P==E(0) and P!=E(0)
P.set_order(3);phi=E.isogeny(P);F=phi.codomain();assert phi.degree()==3 and phi(P)==F(0)
# j(3i) expected ringclassdiscriminant -36; exactminimalpolynomialread fromactualcodomain.
j=F.j_invariant();mp=j.minpoly();assert mp.degree()==2
rows=[]
for v in sorted(ker):
 rows.append(dict(period_coordinates=list(map(str,v)),order=int(orders[v]),target_lattice_image=list(map(str,S*vector(QQ,v)))))
out=dict(schema='Theory420CentralQuotientActualTorsion-v1',status='PASS-LATTICE-KERNEL-AND-ALGEBRAIC-CM-SOURCE',automatic_promotions=0,central_vector=[1,2,2],kernel_structure=[2,4],isogeny_degree=8,polarization_type=[1,9],source_curve=dict(Ei='y²=x³-x',real_order3_x_minpoly=str(x.minpoly()),real_order3_x=str(x.n(100)),quotient_a_invariants=[str(a)for a in F.a_invariants()],j_minpoly=str(mp),j_selected_embedding=str(j.n(100)),degree=3),kernel_rows=rows,kernel_isotropic_for_pullback=True,explicit_torsion_equations=dict(division4_polynomial=str(F.division_polynomial(4)),marking='Kernelcoordinates inperiodbasis(1,3i) ofbothfactors areexact. Eachpoint lies inF[4]; selecting actual4divisionroots for theseperiodlabels stillrequires original normalizedAbelJacobi/periodmap.'),proof='S^-1Z4/Z4 is theactualdegree8kernel,Smithtype2,4; Q=S^tK_vS givesintegerpairingoneverykernelpair. Ei quotientbytherealorder3point has lattice(1/3)Z+iZ, scaledtoZ+3iZ, soF is anactualalgebraicmodelofE_(3i). Thetwo-factorquotientbythemarkedfinitekernel recoversnewcomplexsurface analytically; explicitmarkedkernelrootselectionandquotientequationsremain.',guards=['newprimitivecentralquotientreceiver','declaredrealpositive3torsionbranch','type1,9retained; notprincipalproduct','nooriginalE²orV/K/Lperiodidentification'],remaining='Select actualalgebraic4torsionrootswithnormalizedperiodlabels, producefinitequotient equations, originalcompactperiod/cochaincomparison andfullthreecenterbundle remain.')
(D/'central-quotient-torsion-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS kernelZ2xZ4 andgenuineCM3isogeny',mp)
