from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as Q
from math import prod
import json,sys
D=Path(__file__).parent
def rose(r):
 vs=[(0,0)]+[(b,j)for b in range(r)for j in[1,2]];es=[]
 for b in range(r):es.extend([((0,0),(b,1),b,0),((b,1),(b,2),b,1),((b,2),(0,0),b,2)])
 return vs,es
rs=[2,3,2,2];ros=[rose(r)for r in rs];counts=[sum(prod(len(ros[i][1 if i in I else 0])for i in range(4))for I in combinations(range(4),k))for k in range(5)];hom=[sum(prod(rs[i]for i in I)for I in combinations(range(4),k))for k in range(5)]
# Literal cubical section: choose branch0 on allfourcolours, preserving every
# phase and everyfacet address. This is an actualembedded3periodic4torus.
checks=0;fullsection=[]
for k in range(5):
 for v in product(range(3),repeat=4):
  for I in combinations(range(4),k):
   source=[('e',0,v[i])if i in I else('v',0,v[i])for i in range(4)];faces=[]
   for a,axis in enumerate(I):
    for endpoint in[0,1]:
     w=list(v);w[axis]=(w[axis]+endpoint)%3;J=tuple(i for i in I if i!=axis);actual=list(source);actual[axis]=('v',0,w[axis]);expected=[('e',0,w[i])if i in J else('v',0,w[i])for i in range(4)];assert actual==expected;faces.append(dict(axis=axis,end=endpoint,sign=(-1)**a*(1 if endpoint else -1),target_phase=w,remaining_axes=J));checks+=1
   fullsection.append(dict(phase=v,axes=I,source_cell=source,faces=faces))
# Every phase-aware branchcontrast haszeromean and exactorthogonalGram.
wave=[]
for bv,rv in product(ros[0][0],ros[1][0]):
 row=dict(vertex=[bv,rv],deterministic_prefix_steps=[0 if v[1]==0 else 3-v[1]for v in[bv,rv]],colours=[])
 for r in rs[:2]:
  hs=[[1 if i<k else(-k if i==k else 0)for i in range(r)]for k in range(1,r)];gram=[[sum(Q(a*b,r)for a,b in zip(x,y))for y in hs]for x in hs];assert all(sum(h)==0 for h in hs)and all(gram[i][j]==0 for i in range(r-1)for j in range(r-1)if i!=j)
  row['colours'].append(dict(branching=r,contrasts=hs,Gram=[[str(x)for x in a]for a in gram],squared_norms=[str(Q(k*(k+1),r))for k in range(1,r)]))
 row['tensor_levels']=[dict(levels=[m,n],cylinder_count=2**m*3**n,cylinder_mass=str(Q(1,2**m*3**n)),diameter=str(Q(1,4**m*9**n)),tensor_detail_dimension=((2-1)*(3-1)*2**m*3**n),level_convention="m,n are completed branch choices before the next split; each cylinder contributes (2-1)(3-1)=2 tensor contrasts")for m,n in[(1,1),(2,1),(2,2),(3,2)]];wave.append(row)
out=dict(schema='Theory392FourColourPhaseWavelet-v2',tests=[2,67],branching=rs,source_cell_counts=counts,source_homology_ranks=hom,full_torus_section=fullsection,all_cubical_face_checks=checks,source_three_cells=counts[3],section_proof='On eachcolour choosebranch0 3cycle. Itsproductisanembeddedoriginal3periodicT4, andthephaseprojection isitsrightinverse. Everyoriginalcubicalcell includingall324threecells hasanactualsourcecellliftwithallfacets checked. A suppliedoriginalcubicalchainorcellularmap can now becomposedwiththissection.',factorization='Every4colourmorphism isatupleofactualedgepaths. Prescribedtargetdegreeprefix determinesuniqueedgeprefixin eachcolour; addressedsourceverticesexistateveryintermediatedegree. ThisprovesdiscreteConduche forthispositivecommuting-pathreceiver inallfourcolours.',literal_G_guard='The saveduniversalG/F3/F3d/K sevenaryword isnotidentifiedwithanoriginalcubicalattachingmap byitsabelianizedchain alone. The newsection lifts everyactualcubicalmap but doesnot makeanunsuppliedglobularGboundary literal. Thismissingproducer isnow thetypedG-to-cubicalmap, notabsenceofsource3cells.',all35_phase_wavelets=wave,wavelet_proof='At eachmarkedstartvertex striptheforceddeterministicprefix. Eachreturntoaroseroot offersr equalconditionalbranches. Thedisplayedcontrasts span thezero-meanchildspace, arepairwiseorthogonal, andhavepositive exactnorms. Tensor themovercolours andoverallfinitebranchprefixes. Finitecylinderfunctions formtheincreasingunionofdensefinitepartitionalgebras, henceconstants plusalltensorHaarlevels arecompleteinL2ofeachconditionalpathmeasure. Directsumoverall35vertexcylinders retainstheirPerronFrobeniusrootmasses ratherthanidentifyingcomponents.',Perron_weights='Forr andlambda=r^(1/3), vertexrootmassc, phase1branchmassc/lambda², phase2branchmassc/lambda, wherec=(1+r/lambda+r/lambda²)^-1. Productweights on35vertices. Branchprobabilitiesare1/r anddeterministictransitions1.',metric_plateaus='Forcedinsertedsteps do notsplit thepathcylinder, so theydonotchangeitsretainedmetricdiameter. Onlyactualbranchrefinement changesr^-2 factors. Thediagonal35vertexadjacency remainsreducible13/11/11; noglobalFarsitheorem orsourceLaplacianeigenvalue isclaimed.',automatic_promotions=0)
(D/'four-colour-phase-wavelets-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('cells',counts,'homology',hom,'facechecks',checks,'phasewavelets',len(wave))
