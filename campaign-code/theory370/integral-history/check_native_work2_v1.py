from pathlib import Path
from fractions import Fraction as Q
import json,sys,random,hashlib
sys.dont_write_bytecode=True
R=Path.cwd(); O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));sys.path.insert(0,str(R/'campaign-code/theory361/work2-frontier'))
import theory348_integral as C,theory349_integral as P,work2_probe as W
facets=['t361-work2-mixed-common-sink','t361-work2-unbalanced-uniform','t363-work2-balanced-mismatch-global-radius','t364-unequal-star-nonuniform-work2-radius','t365-three-star-original-work2-question','t366-all84-modular-initial-rays','t366-whole-unequal18-three-star-radius','t367-dense84-exact-upper-gap-witnesses','t367-mixed32-global-modular-optima','t368-dense84-three-exact-global-radii','t369-native-Work2-Lipschitz-nonuniform-families','t367-constructed-force-work-coercivity','t365-full-field-energy-metric-question','t369-full-Jacobian-same-event-prior-separation']
rows=[]
for i,f in enumerate(facets):
 rng=random.Random(370000+i);base={a:Q(rng.randrange(-9,10))for a in range(324)};base={a:v for a,v in base.items()if v}
 # Genuinely changed actual full inputs, including all84 independent period coordinates.
 row=W.solve(base,f,Q(1,10000));assert row['global_modular_optimum_proved']
 ff={a:Q(v)for a,v in row['f']};gg={a:Q(v)for a,v in row['g']};hh={a:Q(v)for a,v in row['h']};cc={a:Q(v)for a,v in row['dual_cycle']}
 assert C.add((ff,1),(P.arithmetic_delta(2,hh),1))==gg
 assert P.periods(ff)==P.periods(gg)
 unscaled_phase=C.evaluate(base,cc);unscaled_radius=Q(row['exact_upper'])*10000;assert abs(unscaled_phase)==unscaled_radius*row['dual_l1']
 assert unscaled_phase
 row.update(facet_id=f,actual_complete_native_receiver='324 cochain addresses;486 primitive addresses;all85 retained constraints of rank84',new_input_sha256=hashlib.sha256(json.dumps(row['base'],separators=(',',':')).encode()).hexdigest(),ray_scale_interval=['0',str(Q(1,2)/abs(unscaled_phase))],unscaled_optimal_radius=str(unscaled_radius),ray_proof='For f_s=s base and g_s=s unscaled_g, exactall324 correction andall85 periods hold withJ=0. For0<=s<=1/(2|<base,c>|), nearestinteger distance is s|<base,c>|, so the actualclosedintegerdual matches ||g_s||infinity. Every integralJ and every realdelta h is covered.',broader_nonuniform_family_closed=False,source_analytic_or_PDE_map_supplied=False)
 rows.append(row);print('native sharp ray',i,f,row['exact_upper'],'dual',row['dual_l1'],flush=True)
out=dict(schema='Theory370ChangedNativeFullWork2SharpRays-v1',status='PASS',automatic_promotions=0,new_independent_input_rays=len(rows),rows=rows,claim='Fourteen new supplied dense nonuniform324inputs and fourteen guarded exactglobalmodular rays, not arbitrary84classification',old_inputs_replayed=False,full_parent_closed=False,LP_status_is_authority=False,all_exported_goals_exact_checked=True)
(O/'native-work2-sharp-rays-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
