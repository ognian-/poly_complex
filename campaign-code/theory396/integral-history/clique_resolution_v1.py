from pathlib import Path
from itertools import product
from collections import defaultdict
import json
D=Path(__file__).parent
vertices=[0,1,3,4];edges=[(0,1),(1,3),(3,4)];root='t';tree=[(root,v)for v in vertices]
# Group-ringboundarychecks afteractualuniversalconeTietzechange, usingformalcommutingpairs.
def polynomial(terms,commute):
 out=defaultdict(int)
 for c,w in terms:
  w=list(w)
  if len(w)==2 and set(w)==set(commute):w=sorted(w)
  out[tuple(w)]+=c
 return{k:v for k,v in out.items()if v}
rows=[]
for a,b in edges:
 terms=[(1,(a,)),(-1,()),(-1,(b,a)),(1,(b,)),(1,(a,b)),(-1,(a,)),(-1,(b,)),(1,())];assert not polynomial(terms,(a,b));rows.append(dict(edge=[a,b],d2={str(a):['1','-'+str(b)],str(b):[str(a),'-1']},d1d2_zero=True))
out=dict(schema='Theory396ActualConeCliqueSpannerResolution-v1',test=38,source_graph=dict(vertices=[root]+vertices,edges=tree+edges),tree_clique_spanner=tree,actual_source_hypothesis='Everyedge(a,b)ofthepathhasuniquetreepatha-t-b,whoseverticesforma3cliqueinthecone. Theflagcomplexoftheconeiscontractible,soitsBestvinaBradykernelisfinitelypresented.',actual_Tietze_map='A_cone =<t,v_i | [t,v_i], [v_i,v_j] forpathedges>. Putg_i=t^-1v_i. Then[t,g_i]=1 andthethree remainingrelatorsbecome[g_i,g_j]=1. Theheightmapt,v_i->1 sendsg_i->0; henceA_cone=Z(t) x A_path andBBG_cone=A_path withtheactualfourmarkedgenerators.',resolution='TheactualSalvetticomplexofpathRAAGisasphericalandhasuniversalcoveraugmentedresolution0->ZG³->ZG4->ZG->Z->0. Facesared2(eij)=(1-gj)ei+(gi-1)ej,d1(ei)=gi-1.',all_signed_boundary_checks=rows,degree_zero_section='AsZmodules,n->n*identityisasection. ItisnotZGlinear: multiplyingbyanonidentitygchangesitsfinite-supportcoefficient. Inaninfinitegroupanyfinite-supportleft-invariantelementofZGis0, soan equivariantaugmentationsectioncannotexist.',original_circuit_comparison='Theoriginalmissing-edgecommutator[g0,g3]isnotaddedbytheselegitimateTietzemoves. Under g0->X,g3->Y,g1,g4->1 itstillhascentralHeisenbergcharge1. AddingcentralZandarelating2cellchangesthesource; itisnottheBBGtreepathrewrite.',automatic_promotions=0)
(D/'clique-resolution-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
