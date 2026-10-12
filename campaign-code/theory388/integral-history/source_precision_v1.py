from pathlib import Path
import json
from sage.all import matrix,ZZ,GF,PolynomialRing,vector
D=Path(__file__).parent
# Actual B(F3)=C3 insideSL2(F3), source's exceptionalresiduecase.
F=GF(3);g=matrix(F,[[1,1],[0,1]]);assert g**3==matrix.identity(F,2)and g!=matrix.identity(F,2)
# Normalizedbar2 Torcycle [g|g]+[g²|g], integralboundary3[g].
pairs=[(1,1),(1,2),(2,1),(2,2)];B=matrix(ZZ,2,4)
for j,(a,b)in enumerate(pairs):
 B[a-1,j]+=1;B[b-1,j]+=1
 if(a+b)%3:B[(a+b)%3-1,j]-=1
z=vector(ZZ,[1,0,1,0]);assert B*z==vector(ZZ,[3,0]);assert B.change_ring(F)*z.change_ring(F)==0
# In periodicresolutionaftertensortrivialZ/3 allmapszero, soH2=Z/3.
bar={'literal_subgroup_generator':[[int(v)for v in r]for r in g],'actual_integral_bar2_boundary':[list(r)for r in B],'Tor2cycle_coefficients':list(z),'integral_boundary':[3,0],'mod3_boundary':[0,0],'periodic_resolution':'...Z[C3] --N-->Z[C3] --(g−1)-->Z[C3]; aftertensorZ:...--3-->Z--0-->Z; aftertensorZ/3bothzero','source_tensor_only_hostile':'H2(C3,Z)tensorZ/3=0 butH2(C3,Z/3)=Z/3 fromTor1(H1(C3,Z),Z/3). ThereforethequotedUCTtensoronlystep requiresvanishingTorhypothesis.','original_SL2_receiver':'This actualB(F3) subgroupcontroldoesnotconstructtheoriginalwholeSL2(A)filteredcomplex; residue3isthepaperexceptionalcase.','incoming_d2_typing':'ForincomingmapE3,0->E1,1, survivingtargetusescokernelafteroutgoingkernel, notkernelatdomain. SourceprintedkernelatE1,1isilltypedwithoutareinterpretation.'}
# Directdegreewiseminorlengthsourceadaptationwithtwointeractingprimefactors.
R=PolynomialRing(ZZ,'u');u=R.gen();f=(u-3)*(u-6);q=(u-3)**2;A=matrix(R,[[f,0],[0,q]])
length=[]
for p in[3,5]:
 s=matrix(ZZ,A(u=0));sn,uu,vv=s.smith_form();vals=[ZZ(abs(v)).valuation(p)for v in sn.diagonal()];length.append({'prime':p,'specialized_Smith':[int(v)for v in sn.diagonal()],'degree1_length':sum(vals)})
assert length[0]['degree1_length']==4
ny={'polynomial_source_model':'A=Z3[u]localat(3,u), q_s=(u−3)(u−6); primefactorsdistinct, bothverticalvaluation1','perfect_complex':'A² --diag((u−3)(u−6),(u−3)²)-->A² degrees0,1','horizontal_lengths':[3,1],'vertical_lengths':length,'degreewise_not_Euler':True,'guard':'OriginalAinf/NygaardFrobeniusfilteredproducer remainsmissing; this separatelycallablepolynomialminorcheckerusesactualsourcefactor/minor mechanism butnoAinfidentification.'}
(D/'source-precision-v1.json').write_text(json.dumps({'schema':'Theory388SourcePrecision-v1','SL2_Tor_control':bar,'degreewise_minors':ny,'automatic_promotions':0},default=int,indent=2)+'\n');print('actualB(F3)barTorcycle, tensor-onlyUCT rejected; degreewiseminorlength4')
