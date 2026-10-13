from pathlib import Path
from sage.all import *
import json
D=Path(__file__).parent;r=json.load(open('campaign-code/theory395/integral-history/adjacent-valued-stars-v1.json'))
# Actualchangedcoefficientframingonall57vertices: scalealllatticesbythediagonalrationalQ2isomorphism diag(2,1,1).
# Normalizingprojectivelywouldlose theliteralcoefficientmap;keepactualinclusionmatrices.
lats=[matrix(ZZ,x)for x in r['lattice_vertices']];F=matrix.diagonal(QQ,[2,1,1]);maps=[];smiths=[]
for B in lats:
 C=matrix(ZZ,F*B);J=B.inverse()*C
 # SomefixedoldlatticesarenotpreservedbyF;recordexactdomainratherthanforcinganendomorphism.
 maps.append(dict(source=list(map(list,B.rows())),target=list(map(list,C.rows())),ambient_map=list(map(list,F.rows())),new_index=int(abs(C.det()/B.det())),same_lattice=abs(C.det())==abs(B.det())))
 assert abs(C.det())==2*abs(B.det());smiths.append([1,1,2])
# CoefficientchainmapsbetweenoldintersectioncosheafandchangedscaledcosheafareidentityintransportedbasesC_sigma=F B_sigma.
# Simultaneousnormalizedprojectiveverticesisnotthisdata.
A=matrix.diagonal(ZZ,[1,1,2]);one=matrix.identity(ZZ,3);assert A.det()==2 and not A.inverse().base_ring() is ZZ
out=dict(schema='Theory396ValuedFramingIndexComparison-v1',test=25,all57actual_lattice_maps=maps,global_index=2,exact_chain_comparison='Use everychangedlatticeF L_v andeverychangedintersectionF(intersectionL_v). SinceFisinvertibleoverQ2,itpreservesintersections; inclusionmatricesinthetransportedbasesareexactlytheoldintegerboundarymatrices. Thisisanactualisomorphismofthetwoabstractcoefficientcomplexes, withambientlinearF ofdeterminant2.',integral_ambient_guard='Asa mapbetweenfixedambientZ2³lattices, F hasindex2andisnotunimodular. Callingittheidentityframingontheoriginalfixedambientlatticewouldbeincorrect. Noindependentvertexhomothetynormalizationisperformed.',source_eligible_model='OverC takeG=GL3 andtheoneparameter subgroup lambda(t)=diag(t,1,1). Itdefinesa toricframingtransitionon theoverlapG_m. Thematrixwithvaluation(1,0,0) gives theextended-apartmentray; theactualQ2latticemap isitsvaluationrealization, not anequivalenceofbasefieldsorproofthatanynoncommutingQ2cocycleisatoricbundle.',hostile='lambda(2)^-1 has1/2anddoesnotpreservethefixedZ2³lattice; independentrescalingofverticeschangescoefficientintersectioninclusions. Retainactualframing/bases.',automatic_promotions=0)
(D/'building-scaled-framing-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n')
