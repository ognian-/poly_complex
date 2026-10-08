from pathlib import Path
from hashlib import sha256
import json
from fractions import Fraction as Q
import theory360_group_higher as t
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
OUT=t.OUT
profiles={}
for name,input,receive in [('balanced-two-star',t.two_star_packet(),t.receive_two_star),('d8-integral-filtration',t.d8_filtration_packet(),t.receive_d8_filtration),('work2-d8-cover',t.d8_cover_packet(),t.receive_d8_cover)]:
 output=receive(input)
 for kind,payload in [('input',input),('construction',output)]:
  path=OUT/(name+'-'+kind+'.json');path.write_text(json.dumps(payload,indent=2)+'\n')
 profiles[name]={'input_path':str(OUT/(name+'-input.json')),'construction_path':str(OUT/(name+'-construction.json')),'receiver':'theory360_group_higher.'+receive.__name__}
(OUT/'integral-exterior-segment.json').write_text(json.dumps(t.integral_exterior_segment(),indent=2)+'\n')
# Exact parameter rank13: the domain constraint is sumleft=sumright. Native85 periods provide rank14 on all14 coordinates, restricted rank13.
b0,b1,a0,a1=t.stars()
from sage.all import QQ,matrix
cycles=[w.star(v) for v in range(81)]+list(n.coordinate_inclusion(3,{axes:1}) for axes in n.AXIS_SETS[3])
columns=[]
for k,a in enumerate(a0+a1):
 f={a:(b0 if k<7 else b1)[a]};columns.append([n.evaluate(f,c) for c in cycles])
M=matrix(QQ,columns).transpose();domain=matrix(QQ,[[1]*7+[-1]*7]).right_kernel_matrix().transpose()
assert M.rank()==14 and (M*domain).rank()==13
# Changed native common-sink hostile is required to guardthisfamily extension.
bad=next(row for row in json.loads(t.CERT.read_text()) if tuple(row['edges'])==t.BAD)
f=w.decode_derived(3,bad['f']);g=w.decode_derived(3,bad['g']);h=w.decode_derived(2,bad['h'])
leaf=w.opposite_ambient_address(0,0)
assert leaf==w.opposite_ambient_address(1,8)
cycle=w.star(leaf); assert n.evaluate(f,cycle)==-2 and n.inf_norm(g)==Q(1,4)
# scaledt=1/10 is onthe centered modular lower guard.
scaled={a:Q(1,10)*v for a,v in f.items()};scaledg={a:Q(1,10)*v for a,v in g.items()}
assert abs(p.centered(n.evaluate(scaled,cycle)))/8==Q(1,40)>Q(1,70)
hostile={'schema':'Theory360TwoStarSharedSinkHostile-v1','automatic_promotions':0,'pair':[0,8],'actual_sink':leaf,
 'input':w.old_flow.encode(scaled),'output':w.old_flow.encode(scaledg),'primitive':w.old_flow.encode({a:Q(1,10)*v for a,v in h.items()}),
 'lower_cycle':w.old_flow.encode(cycle),'actual_sharp_optimum':'1/40','false_two_star_cut_only_value':'1/70',
 'reason':'the14-face source-cut misses a shared third-vertex demand; omitting the common-sink guard understates the objective'}
(OUT/'two-star-shared-sink-hostile.json').write_text(json.dumps(hostile,indent=2)+'\n')
summary={'schema':'Theory360GroupHigherExactCheckReceipt-v1','automatic_promotions':0,'profiles':profiles,
 'finite_pair_certificates_checked':49,'cut_attaining_pair_certificates':48,'all85periods_per_certificate':True,
 'all324primitive_equations_per_certificate':True,'two_star_parameter_domain_dimension':13,'unrestricted14phase_period_rank':14,
 'actual_cut_l1_norm':14,'chosen_dense_optimum':'1/35','actual_common_sink_hostile_optimum':'1/40',
 'D8_original_weighted_filtration_degrees_checked':8,'D8_H_series_realized_all_degrees_by_nesting':True,
 'D8_actual_cover_vertices':328,'D8_actual_cover_edges':432,'D8_actual_based_kernel_generators':105,
 'D8_noncommuting_deck_generator_matrices_size':[105,105],'D8_pi2_integral_rank':15,
 'integral_exterior_nonmonic_segment_complete_kernel_rank':5,
 'no_old_aligned_cone_replay':True,'native_retained_C4':0,'full_parent_closures':0}
(OUT/'exact-check-receipt.json').write_text(json.dumps(summary,indent=2)+'\n')
