from sage.all import *
from pathlib import Path
import json,random
P=Path(__file__).parent
src=json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'));tar=json.load(open('campaign-code/theory393/geometry/hermitian-actual-target-v1.json'));S=matrix(ZZ,src['frobenius']);A=matrix(ZZ,tar['arithmetic_Frobenius2']);old=json.load(open('campaign-code/theory395/geometry/categorical-and-descent-v1.json'))['changed_F2_actual_norm_cycle'];N=matrix(ZZ,old['actual_F2_matrix']);U=(S-1).right_kernel().basis_matrix();V=(A-1).left_kernel().basis_matrix();rng=random.Random(396);best=(ZZ(2),N,None);counts={}
for k in range(500):
 u=vector(ZZ,[rng.choice([-1,0,1])for j in range(U.nrows())])*U;v=vector(ZZ,[rng.choice([-1,0,1])for j in range(V.nrows())])*V;M=N+u.column()*v.row();assert S*M==M*A
 if M.rank()<6:continue
 d=prod(abs(t)for t in M.elementary_divisors()if t);counts[str(d)]=counts.get(str(d),0)+1
 if d<best[0]:best=(d,M,(u,v,k))
 if d==1:break
idx,M,w=best;out={'schema':'Theory396F2OutsideNorm-v1','automatic_promotions':0,'actual_source':'Hermitiancubicsurface/F2, Picard7 unimodular','actual_target':'E²/F2, fullNS6marking','changed_producer':'AddoneproductofanactualF2sourcefixeddivisorandactualF2targetfixeddivisor tothepreviousintegralnormcorrespondence','source_fixed_lattice':[[int(t)for t in r]for r in U.rows()],'target_fixed_lattice':[[int(t)for t in r]for r in V.rows()],'search_seed':396,'actual_calls':k+1,'best_image_index':int(idx),'full_matrix':[[int(t)for t in r]for r in M.rows()],'Smith':list(map(int,M.elementary_divisors())),'kernel':[[int(t)for t in r]for r in M.left_kernel().basis_matrix()],'surjective':idx==1,'outside_norm_class_if_index1':idx==1,'actual_realization':'OverfiniteF2, Brauer(F2)=0 soGaloisfixedlinebundleclassesdescend. TheunimodularsourcePicardpairingrealizesthefixedlinearfunctionalbyanactualF2divisor; itsproductwiththeactualdescendedtargetdivisorgives thisaddedrank1correspondence. No1/2averaging.','chosen_correction':None if w is None else{'source_vector':list(map(int,w[0])),'target_vector':list(map(int,w[1])),'iteration':w[2]},'H1_action':0,'isometry':False,'original_receiver_identified':False,'characteristic3_bridge':False,'remaining':'BindthisnewactualintegralF2correspondencetotheintendedoriginalreceiverorconstructtherequiredH1/characteristic3map; surjectiveNSisnotanH1map.'}
P.joinpath('f2-outside-norm-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS index',idx,'calls',k+1)
