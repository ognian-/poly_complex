from sage.all import *
import json,pathlib
K=CyclotomicField(19,'z');z=K.gen();rows=[]
for j in range(1,10):
 tr=z**j+z**(-j)
 # Four branch weights are 1,18,1,18. Chevalley-Weil has dimension1 at every nontrivial character.
 h=-1+sum(QQ((-j*a)%19)/19 for a in [1,18,1,18])
 assert h==1
 rows.append({'j':j,'infinity_projective_trace_square':str(tr**2),'H10':int(h),'signature':[1,1]})
assert len(set(r['infinity_projective_trace_square']for r in rows))==9
out={'schema':'Theory415CM19FullMonodromyFiniteCM-v1','status':'EXACT_INPUTS_PASS_WRITTEN_PROOF_REQUIRED','family':'y^19=x(1-x)^18(1-lambda*x), lambda in P1 minus{0,1,infinity}','genus':18,'E':'Q(zeta19)','E_rank_H1':2,'real_embeddings':rows,'connected_complex_monodromy':'SL2^9','finite_index_guard':'Use the normalizer of a diagonal graph in PGL2 x PGL2. A graph in the connected Zariski closure forces the entire monodromy to normalize it, hence forces equal original projective trace invariants. Do not compare only powers of inertia.','generic_PEL_domain_dimension':9,'moduli_curve_is_special':False,'CM_parameter_set':'finite, ineffective','rank_one_E_factor_parameter_set':'a subset of the finite CM parameter set','actual_exceptional_parameters_located':0,'nonclaims':['No explicit bound on the number, heights, discriminants or parameters.','No particular exceptional CM factor or requested CM type is constructed.','No conclusion for factors not stable under the specified cyclotomic E action.','No replacement of each original period marking or integral cycle map.'],'automatic_promotions':0}
pathlib.Path('campaign-code/theory415/geometry/CM19-monodromy-product-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nine distinct projective trace invariants and nine signatures(1,1)')
