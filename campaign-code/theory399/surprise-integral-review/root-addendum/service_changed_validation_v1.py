from pathlib import Path
import json
from sage.all import QQ,matrix
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
s=json.loads((D/'changed-hidden5-stdout-v1.json').read_text());L=matrix(QQ,json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']);g=s['groups'];m=len(g)
J=matrix(QQ,81,m,lambda i,j:int(i in g[j]));G=J.T*J;P=G.inverse()*J.T;A=P*L*J;I=matrix.identity(QQ,81)
moment=P*L*(I-J*P)*L*J;d=matrix(QQ,s['reduced_hidden_generator']);b=matrix(QQ,s['reduced_output']);c=matrix(QQ,s['reduced_input']);h=matrix(QQ,s['reduced_hidden_Gram'])
assert G==matrix(QQ,s['coarse_Gram']) and G*b==c.T*h and h*d==d.T*h
assert (G*moment).rank()==s['minimal_memory_dimension']==5
assert (2*matrix.identity(QQ,m)+A-b*(2*matrix.identity(QQ,5)+d).inverse()*c)*(P*(2*I+L).inverse()*J)==matrix.identity(QQ,m)
o={'schema':'Theory399ChangedPublicMemoryIndependentValidation-v1','automatic_promotions':0,'input_clusters':[[10,11,12,13],[40,41,42]],'first_weighted_memory_moment_rank':5,'service_minimal_memory_dimension':5,'fresh_z2_resolvent':True,'retained_Gram_reciprocity':True,'chosen_integral_coordinate_index':12,'native_composition':False}
(D/'service-changed-independent-output-v1.json').write_text(json.dumps(o,indent=2)+'\n');print('PASS publicchangedinput reconstructed independently atnewz2')
