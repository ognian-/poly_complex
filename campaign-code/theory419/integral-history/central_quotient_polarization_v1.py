from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;C=json.load(open('campaign-code/theory417/integral/coupled-commutator-v1.json'));Ks=[matrix(ZZ,m)for m in C['coupled_quaternionic_matrices']]
rows=[]
for v in [(1,0,0),(1,1,1),(1,2,2),(2,-1,3)]:
 K=sum((a*M for a,M in zip(v,Ks)),zero_matrix(ZZ,4));N=sum(a*a for a in v);assert K*K==-N*identity_matrix(ZZ,4);d=AA(N).sqrt();I=-K.change_ring(AA)/d;assert I*I==-1 and I.T*K*I==K and K*I==d*identity_matrix(AA,4)
 # Integral polarizationtype from alternatingSmithnormalform.
 S=K.smith_form(transformation=False);diag=[abs(S[i,i])for i in range(4)];assert diag==[1,1,N,N]
 # Exact test anyothercentralcombination type11iffparallelv.
 for w in [(1,0,0),(0,1,0),(0,0,1),(1,1,1),v]:
  L=sum((a*M for a,M in zip(w,Ks)),zero_matrix(ZZ,4));parallel=vector(QQ,v).cross_product(vector(QQ,w))==0;assert (I.T*L*I==L)==parallel
 ee=identity_matrix(ZZ,4);e0=ee.column(0);jj=next(j for j in range(1,4)if matrix(ZZ,[e0,-K*e0,ee.column(j),-K*ee.column(j)]).det()!=0);Siso=matrix(ZZ,[e0,-K*e0,ee.column(jj),-K*ee.column(jj)]).T
 Kstd=block_diagonal_matrix(matrix(ZZ,[[0,N],[-1,0]]),matrix(ZZ,[[0,N],[-1,0]]));assert K*Siso==Siso*Kstd
 rows.append(dict(isogeny_columns=list(map(list,Siso)),isogeny_lattice_index=abs(Siso.det()),pullback_polarization=list(map(list,Siso.T*K*Siso)),CM_field_discriminant_parameter=-N,explicit_CM_product_source='E_(i*sqrt(N))²',central_quotient_vector=v,norm_squared=N,polarization_type=[1,N],square_root_rational=d in QQ,CM_Qi_when_square=d in QQ,positive_Riemann_form=True,only_parallel_Chern_class_is_type11=True))
out=dict(schema='Theory419ActualCentralQuotientPolarizations-v1',status='PASS-EXACT-WRITTEN-FAMILY',automatic_promotions=0,formula='Forprimitivev∈Z³, K_v=sumv_iK_i hasK_v²=-||v||²I. I_v=-K_v/||v||, K_vI_v=||v||Ipositive. Themarkedreal torusR4/Z4 isthereforeanabeliansurfacewithpolarizationtype(1,||v||²).',rows=rows,maximal_same_orientation_Chern_rank=1,rank_bound='ThefullactualChernspace haspositivewedgeform2I3. AcomplexsurfaceH11haspositiveindex1; anytwoindependentretainedChernclasses cannotbothbe11. InconstructedI_v, exactquaternionrelations showonlyparallelCherncombinationsare11.',rational_square_CM='For everyprimitivev, theintegralmatrixK_v isacomplexlinearendomorphismwithK_v²=-NI. Selectingintegercolumns(e0,-K_ve0,ej,-K_vej)givesanexplicitfiniteindexisogenyfromE_(i*sqrt(N))²; K_vS=SKstd checked. IfNisasquarethefieldisQ(i). Thepullbackpolarizationisretainedandneednotbeproduct.',guard='Oneactualcentralquotient ofretainedcoupledbundle; originalthree-centerbundle remainsobstructed. ThisdoesnotidentifyoriginalunspecifiedE, originalV/K/Lcellularmapor134/367Hodgecycles.',remaining='Actualoriginalclassifying/cochainmap, retainedcentralquotientchoiceindependence, algebraicequationsand originalgeometricmarking.')
(D/'central-quotient-polarization-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS primitivecentralquotientpolarizedsurfaces, maxrank1, square-normCMexamples')
