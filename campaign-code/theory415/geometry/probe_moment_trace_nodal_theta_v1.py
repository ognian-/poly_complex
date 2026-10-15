from sage.all import *
import json,pathlib
O=pathlib.Path('campaign-code/theory415/geometry')
R=PolynomialRing(ZZ,'g');g=R.gen();N=matrix(R,[[0,1],[0,0]]);I=identity_matrix(R,2);H=matrix(R,[[1,0],[0,-1]]);M=matrix(R,[[0,0],[1,0]]);T=I+g*N
assert T*H*T.inverse()-H==-2*g*N
assert T*M*T.inverse()-M==g*H-g**2*N
A=matrix(R,[[0,0,g],[-2*g,0,-g*g],[0,0,0]])
checks=[]
for gg in [1,2,3,6,15]:
 B=A.apply_map(lambda x:ZZ(x(gg)));im=B.column_module();delta=vector(ZZ,[0,-gg,0]);assert delta not in im and 2*delta in im
 ss=[abs(int(x))for x in B.smith_form()[0].diagonal()];assert ss==[gg,2*gg,0]
 checks.append({'g':gg,'traceless_H1_Smith':ss,'connecting_class_order':2})
pair=matrix(ZZ,[[(u*v).trace()for v in [matrix(ZZ,[[1,0],[0,0]]),matrix(ZZ,[[0,0],[1,0]])]]for u in [identity_matrix(ZZ,2),matrix(ZZ,[[0,1],[0,0]])]])
assert pair==identity_matrix(ZZ,2)
out={'schema':'Theory415MomentIntegralTraceBoundary-v1','status':'PASS','receiver':'Actual integral rank2 unipotent End local system on same T5 x S2 carrier, gcd g>0','new_exact_sequence':'0 -> sl2(E) -> End(E) --trace--> Z -> 0 of local systems','H0_trace_image':'2Z','connecting_class':'delta(1)=[-gN] in H1(sl2(E)), of exact order2','H1_sl2_circle':'Z plus Z/g plus Z/(2g)','checks':checks,'free_Poincare_trace_pairing':[[int(x)for x in row]for row in pair],'trace_pairing_bases':{'H0':['I','N'],'H1_free_quotient':['[E11]','[E21]']},'interpretation':'The free H0-H1 trace pairing is unimodular although trace on H0 has image2Z. An integral scalar/reduced splitting by half trace is invalid at2; a derived trace fiber must retain the connecting class.','full_carrier':'Tensor with untwisted T4 and S2, retaining grading and orientations.','source_scope':'Hom-local-system coefficient mechanism of1712.02252 is implemented on the cellular receiver; this does not produce global ambient Floer operations.','nonclaims':['No Floer A-infinity/quilt/Novikov or physical-six-insertion comparison.','No identification of this rank2 trace fiber with same-W semiregularity.'],'automatic_promotions':0}
(O/'moment-trace-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
R=PolynomialRing(QQ,names=('z','t'));z,t=R.gens();K=R.fraction_field();C=matrix(K,[[1,0],[-1/t,1/t]]);G=C*diagonal_matrix(K,[1,z/(z-t)])*C.inverse()
assert G==matrix(K,[[1,0],[1/(z-t),z/(z-t)]]) and G.det()==z/(z-t)
G0=G.apply_map(lambda x:x.subs(t=0));assert G0==matrix(K,[[1,0],[1/z,1]])
out={'schema':'Theory415SimultaneousNodalCuspDeterminant-v1','status':'PASS','receiver':'Actual Ferrand pinch O~q and its q->O doubled-conductor limit, L=Poincare tensor O_E(O), lines convention','nodal_V':'L|O plus L|q, rigidified constant factors retained','nodal_detV':'P_q, with P_q=O_E(q-O)','actual_determinant_theta':'O_P(V)(1) tensor pi*(P_q tensor O_E(O)) = O(1) tensor pi*O_E(q)','comparison_to_older_line':'The earlier descended line O(1) tensor pi*O_E(O) differs by pi*P_q. It remains a valid retained theta translate; it is not silently identified with this fixed-normalization-family determinant.','boundary_gluing':'S_O at base L identifies S_q at L tensor P_q^-1, so translation -q. The new determinant restrictions are O_E(q) and O_E(O), and pulling the latter by translation -q gives O_E(q), with the scalar rigidification retained.','divided_difference_transition':[[str(x)for x in row]for row in G],'determinant_transition':str(G.det()),'cusp_limit':[[str(x)for x in row]for row in G0],'cusp_theta':'O_P(E2)(1) tensor pi*O_E(O)','hostile':'Deleting detV before collision removes P_q; replacing -q by+q leaves class2q for a non2torsion q. A determinant-one cusp limit does not imply determinant-one nearby nodal transition.','nonclaims':['No global fine-stack/stability identification or original15/6 maps.','No use of2610.01829 separating-node product theorem on this nonseparating pinch.'],'automatic_promotions':0}
(O/'nodal-cusp-determinant-comparison-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integral trace connecting order2 and actual nodal-cusp determinant comparison')
