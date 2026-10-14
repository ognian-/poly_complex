from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;path=Path('campaign-code/theory412/analytic/eplus-betti-output-v1.json');p=json.load(open(path));B=matrix(ZZ,p['combined_Betti_matrix']);old=matrix(ZZ,json.load(open('campaign-code/theory411/analytic/elliptic-betti-output-v1.json'))['combined_Betti_matrix']);E=matrix(ZZ,p['Betti_matrix']);assert B==E.stack(old);sf=list(map(int,B.smith_form()[0].diagonal()));assert sf==[1]*8+[6,6]
H={}
for prime in [2,3]:
 h=B.change_ring(GF(prime)).left_kernel_matrix();assert h.nrows()==2;H[str(prime)]=list(map(list,h.rows()))
L=B.column_module().basis_matrix().T;assert abs(L.det())==36
J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])]*5);G=L.T*J*L;typ=[int(abs(x))for x in G.smith_form()[0].diagonal()][::2]
I=matrix(ZZ,json.load(open('campaign-code/theory410/analytic/curve-ribbon-output-v1.json'))['intersection_matrix']);XE=matrix(ZZ,I.inverse()*E.T*J[:2,:2]);XO=matrix(ZZ,I.inverse()*old.T*J[:8,:8]);F6=XO.column_module().saturation();AE=XE.column_module();assert AE.saturation()==AE and AE.rank()==2 and F6.rank()==8
joint=AE+F6;sat=joint.saturation();index=joint.index_in(sat);assert index==4
# Rationalcrosspairingszero forcesorthogonalitybutnotintegralsplitting.
assert XE.T*I*matrix(ZZ,F6.basis_matrix()).T==0
out={'schema':'Theory412MixedEllipticIntegralCongruenceGlue-v1','status':'PASS','automatic_promotions':0,'analytic_peer_pin':{'path':str(path),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()},'combined_Smith_factors':sf,'image_mod2_mod3_equations':H,'image_theorem':'B(Z20) equals simultaneouskernelofdisplayed2mod2and2mod3linear equations, since inclusionisexacts andbothindicesare36. Cokernelis(C6)^2.','connected_image_cover_polarization_type':typ,'connected_image_lattice_basis':list(map(list,L.rows())),'Eplus_and_saturated_primitive6_join_index':int(index),'new_geometric_intersection_constraint':'ActualEpluspullback andsaturatedprimitive6abeliansubvarietyhavefiniteintersectionorder4. Thedeckinvolutionacts+1 ontheformerand−1 onthelatter, sointersectioniskilledby2. SinceEpluspullbackisprimitiveandinjective, thisisitsfullEplus[2]. Themarkedgeometric2torsionidentificationinsideprimitive6stillrequiresnamedpoints/maps.','hostile':'Zero rationalcrosscupdoesnotgiveintegraldirectsum; theactualjoinindex4rejectsthatinference. This2primaryglueisdifferentfrombothold9ellipticcoverkernelandodd81genus2glue.','remaining':'Named2torsiongraph/descentandmonodromy, actualhighergeometriccups/residue80/Hodge40. NooriginalPtargetmatchtoEplusis asserted.'}
(D/'mixed-elliptic-glue-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS mixedindex36,type',typ,'new2torsionintersectionindex',index)
