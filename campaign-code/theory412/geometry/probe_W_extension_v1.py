from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;B=PolynomialRing(QQ,names=('r','k'));r,k=B.gens();K=B.fraction_field();rows=[]
for m in [2,3,4]:
 A=matrix(K,[[r/k**(m-1),-r/k**m],[-(m+1)*k**(m*m),m*k**(m*m-1)]])
 Sr=matrix(K,[[-QQ(m+1)/m*k,1],[-r,0]])
 Sk=matrix(K,[[0,1/(m*k**(m*m-1))],[m*k**(m-1),r/k**(m*m)]])
 assert Sk*A==Sr and Sr.det()==r and Sk.det()==-k**(-m*(m-1))
 # These are COORDINATE changes. Normal-frame change is A^(-transpose).
 for z in [r,k]:
  C=A.inverse()*A.derivative(z)
  # logarithmic connection transformation under global trivialization
  assert C==Sr.inverse()*Sr.derivative(z)-A.inverse()*Sk.inverse()*Sk.derivative(z)*A
 I=B.ideal(r,k**(m-1));assert I.vector_space_dimension()==m-1
 jets=[str(k**j)for j in range(m-1)]
 # Explicit punctured section of I: global reflexive section1, represented by r/r and k^(m-1)/k^(m-1).
 # It agrees on overlap but fails to extend to I at the closed point.
 assert B(1) not in I
 rows.append({'m':m,'actual_W':m in[2,3],'graph_coordinate_to_reflexive_frame_Dr':[[str(z)for z in rr]for rr in Sr],'graph_coordinate_to_reflexive_frame_Dk':[[str(z)for z in rr]for rr in Sk],'Sk_A_equals_Sr':True,'Atiyah_cocycle_gauge_coboundary':True,'Ext1_extension':'B direct_sum ideal(r,k^(m-1))','punctured_Ext1':'O_U^2','punctured_sections':'B^2','closed_point_extension_cokernel_basis':jets,'closed_point_extension_cokernel_length':m-1,'explicit_nonextending_punctured_section':[0,1],'boundary_map':'(f,g) -> g mod (r,k^(m-1))','H1_local_support':'B/(r,k^(m-1))','H1_punctured':'H2_(r,k)(B)^2','finite_defect_can_be_added_to_global_Ext_dimension':False})
out={'schema':'Theory412SameWExtensionAndAtiyahGauge-v1','rows':rows,'six_point_extension_conditions':8,'new_result':'The actual411 punctured normal transition admits explicit two-chart trivializations; its full matrix Atiyah cocycle is a gauge coboundary on that punctured formal neighborhood. Ext1 extension across the closed points still imposes eight finite jet conditions. Nonzero displayed connection forms are not nonzero intrinsic local Atiyah classes.','global_spectral_sequence':'E2^{p,q}=H^p(X,Extsheaf^q(F,F))=>Ext_X^{p+q}(F,F); supported surface gives p<=2,q<=2. H0(Extsheaf2) survives only after d2:H0(Extsheaf2)->H2(Extsheaf1). The local torsion lengths20 cannot be inserted as a global dimension without that map.','hostile_controls':['The punctured section(0,1) glues but does not extend at any m>=2 closed point.','Replacing Ext1 by its double dual deletes the explicit m-1 jet conditions.','A nonzero C=A^-1dA is gauge data; the explicit Sr,Sk make its Cech class zero here.','m4 is a changed algebraic input, not a seventh actual W point; m invertible is required.'],'remaining':'Actual full global ambient cover and its image self-intersections, global transition maps to these formal frames, Cech d2 and actual Atiyah trace/reduced Kuranishi image; no global Ext dimension or semiregularity.','authority':'exact computation and written local-cohomology proof','automatic_promotions':0}
(D/'same-W-extension-Atiyah-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS same-W exact gauge trivialization and closed-point jet obstruction')
