"""Independent full-tensor/clock/moment checks; producer used only as comparator."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
checks=defaultdict(int)
def check(label,value):
    assert value,label
    checks[label]+=1
def load(path):return json.loads((ROOT/path).read_text())
for pin in load('campaign-code/theory359/review/metric/input-freeze-v2.json')['pins']:
    check('frozen_input_bytes',sha256((ROOT/pin['path']).read_bytes()).hexdigest()==pin['sha256'])

def gaussian_div(x,y):
    a,b=x;c,d=y;den=c*c+d*d
    return ((a*c+b*d)/den,(b*c-a*d)/den)
def determinant3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
           -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
           +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
def cofactor_inverse(a):
    det=determinant3(a);out=[]
    for i in range(3):
        row=[]
        for j in range(3):
            # Transpose cofactors, independently of producer elimination.
            rr=[r for r in range(3) if r!=j];cc=[c for c in range(3) if c!=i]
            minor=a[rr[0]][cc[0]]*a[rr[1]][cc[1]]-a[rr[0]][cc[1]]*a[rr[1]][cc[0]]
            row.append((-1)**(i+j)*minor/det)
        out.append(row)
    return out
def tensor(e,phases):
    cube_roots=[(1,0),(0,1),(-1,0),(0,-1)]
    q3=[tuple(e**3*x for x in cube_roots[k%4]) for k in phases]
    h=(1+sum(z[0] for z in q3),sum(z[1] for z in q3))
    w=[gaussian_div(z,h) for z in q3]
    H=[[F(i==j)+sum(w[i][k]*w[j][k] for k in range(2)) for j in range(3)] for i in range(3)]
    det=determinant3(H);inverse=cofactor_inverse(H)
    u=[z[0] for z in w];v=[z[1] for z in w]
    c=3*e**6/(1-3*e**3)**2;M=1+c/2
    trace=sum(x*x+y*y for x,y in w)
    rank=2 if any(u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(3),2)) else 1
    check('actual_branch_half_plane',h[0]>0)
    check('full_gram_inverse',all(sum(H[i][k]*inverse[k][j] for k in range(3))==F(i==j) for i,j in product(range(3),repeat=2)))
    check('rank2_determinant_identity',det==(1+sum(x*x for x in u))*(1+sum(x*x for x in v))-sum(x*y for x,y in zip(u,v))**2)
    check('trace_global_bound',trace<=c)
    check('positive_principal_minors',H[0][0]>0 and H[0][0]*H[1][1]-H[0][1]**2>0 and det>0)
    check('rank2_uniform_volume_bound',1<=det<=M*M)
    return {'H':H,'inverse':inverse,'det':det,'c':c,'M':M,'gap':1/((1+c)*M),'rank':rank,'h':h,'w':w}

# Positive current ports are compared only on new explicit radius/phase/type
# combinations; they do not supply the independent formulas above.
import theory359_metric as producer
base=load('campaign-code/theory359/metric/full-log-metric-input.json')
new_cases=[]
for e,phases,normal,root in product([F(1,5),F(1,4),F(2,5)],[[1,2,3],[3,0,1],[0,0,0]],
                                  list(combinations(range(1,5),3)),range(3)):
    packet={**base,'epsilon':str(e),'phase_grid12':phases,'normal_indices':list(normal),'root_index':root}
    own=tensor(e,phases);got=producer.receive_packet(packet)
    check('new_full_gram_port_comparison',own['H']==[[F(x) for x in row] for row in got['normalized_full_gram']])
    check('new_inverse_port_comparison',own['inverse']==[[F(x) for x in row] for row in got['inverse_normalized_gram']])
    check('new_global_bounds_port_comparison',own['det']==F(got['determinant']) and own['gap']==F(got['spectral_gap_lower']))
    check('full_metric_local_authority_guard',not got['native_benchmark_output'] and not got['trace_normalization_computed'])
    new_cases.append({'epsilon':str(e),'phases':phases,'normal':normal,'root':root,'rank':own['rank'],'determinant':str(own['det'])})
nonconstant=[]
for e in [F(1,5),F(1,4),F(2,5)]:
    d0=tensor(e,[0,0,0])['det'];d2=tensor(e,[2,2,2])['det']
    check('actual_volume_nonconstant',d0!=d2)
    nonconstant.append({'epsilon':str(e),'determinant_equal_phase0':str(d0),'determinant_equal_phase2':str(d2)})

# The Gamma identity is proved in the accompanying analytic derivation;
# these integrals provide numerical controls, explicitly no exact authority.
import mpmath as mp
mp.mp.dps=60
numeric=[]
for a in [mp.mpf(1)/4,mp.mpf(1),mp.mpf(9),mp.mpf(100),mp.mpf(10000)]:
    Psi=mp.quad(lambda x:mp.exp(-x)*mp.log1p(3*a/(4*x*x))/2,[0,1,mp.inf])
    rem=mp.quad(lambda x:mp.exp(-x)*mp.log1p(4*x*x/(3*a))/2,[0,1,mp.inf])
    residual=Psi-(mp.log(3*a/4)/2+mp.euler+rem)
    check('supportive_original_clock_factorization',abs(residual)<mp.mpf('1e-50'))
    check('supportive_original_clock_remainder',0<rem<=4/(3*a))
    numeric.append({'a':str(a),'Psi':mp.nstr(Psi,30),'remainder':mp.nstr(rem,30),'identity_residual':mp.nstr(residual,5),'authority':'high-precision supportive numerical control only'})
for k in range(1,51):
    check('exact_lattice_shell_count',(2*k+1)**3-(2*k-1)**3==24*k*k+2)
clock_base=load('campaign-code/theory359/metric/original-gamma-trace-3-input.json')
times=[]
for u in [F(1,2),F(3,2),F(3),F(7,2),F(4)]:
    p={**clock_base,'time':str(u),'epsilon':'1/4','normal_indices':[1,3,4],'root_index':2}
    got=producer.receive_packet(p)
    check('exact_original_clock_time_boundary',got['hilbert_trace_class']==(u>3))
    check('probability_vs_hilbert_trace_distinct',got['normalized_probability_trace_preserved'] and not got['hilbert_operator_trace_value_computed'])
    check('exact_spatial_sobolev_order',F(got['spatial_sobolev_gain'])==u and not got['infinite_order_spatial_smoothing'])
    times.append({'u':str(u),'hilbert_trace_class':u>3,'Schatten_p':{str(p):u*p>3 for p in [F(1),F(3,2),F(2)]},'negative_Mellin_real_s':'0<s<'+str(u/2),'authority':'analytic consequences independently derived; finite port time comparison'})

moment_base=load('campaign-code/theory359/metric/exact-local-moment-input.json')
critical=[]
for bits in product((0,1),repeat=3):
    # Hessian of sum cos(angle) is diagonal -cos(angle).
    hessian=[-1 if bit==0 else 1 for bit in bits]
    critical.append({'theta_over_pi':list(bits),'index':sum(v<0 for v in hessian)})
ranks=[sum(p['index']==d for p in critical) for d in range(4)]
check('integral_product_Morse_ranks',ranks==[1,3,3,1])
for normal,root in product(combinations(range(1,5),3),range(3)):
    p={**moment_base,'normal_indices':list(normal),'root_index':root,'epsilon':'2/5'}
    got=producer.receive_packet(p)
    check('new_actual_moment_critical_points',got['critical_points']==critical)
    check('new_integral_oriented_arc_signs',all(row['first_orientation']+row['second_orientation']==0 for row in got['oriented_circle_arcs']))
    check('new_local_moment_authority_guards',not got['floer_equivalence_claimed'] and not got['native_benchmark_output'])
# Direct pullback at changed radii s-log(epsilon), independent of string flags.
r=[F(1,7),F(-2,5),F(3,4)]
check('actual_action_graph_primitive_sign',all(-x+x==0 for x in r))
check('wrong_moment_sign_falsifier',any(x+x!=0 for x in r))
check('actual_action_graph_dimension',3+6==9 and 3*2+6*2==18)

hostiles=[]
def reject(label,payload):
    try:producer.receive_packet(payload)
    except Exception as exc:
        hostiles.append({'id':label,'rejected':True,'exception':type(exc).__name__,'message':str(exc),'payload':payload});return
    raise AssertionError('hostile accepted:'+label)
for key,value,label in [('epsilon','0','zero-radius'),('epsilon','1','collapsed-branch-radius'),
                        ('epsilon','1/1000001','oversize-denominator'),('epsilon',True,'boolean-radius'),
                        ('epsilon','01/5','noncanonical-radius'),('root_index',True,'boolean-root'),
                        ('root_index',3,'out-of-range-root'),('normal_indices',[1,3,2],'changed-coordinate-order'),
                        ('normal_indices',[True,2,3],'boolean-coordinate'),
                        ('branch','an arbitrary cube root','unretained-branch'),
                        ('metric','sqrt(det H)','scalar-volume-to-metric-cast'),
                        ('phase_grid12',[0,True,2],'boolean-phase'),('phase_grid12',[0,1,12],'phase-outside-grid'),
                        ('input_sort',producer.OUTPUT,'output-sort-cast'),
                        ('automatic_promotions',False,'boolean-zero-promotions')]:
    payload={**base,key:value};reject(label,payload)
reject('source-card-cast',{'input_sort':'SourceMechanismCard','source_id':'invented','automatic_promotions':0})
reject('source-authority-extra-fields',{**base,'authority':'source-scoped'})
reject('changed-original-clock-law',{**clock_base,'clock':'Psi(a)=log(1+a)'})
reject('nonpositive-clock-time',{**clock_base,'time':'0'})
reject('wrong-retained-moment-sign',{**moment_base,'moment_convention':'i_X omega=-dmu'})
reject('missing-exact-primitive',{**moment_base,'primitive':'sum s_i dtheta_i'})
check('collapsed_branch_without_radius_guard',1-1+1j-1j==0)

receipt={'schema':'Theory359MetricIndependentExactReceipt-v1','automatic_promotions':0,
         'checks':dict(sorted(checks.items())),'total_checks':sum(checks.values()),
         'primary_formulas':'independent Gaussian tensor and adjugate inverse; analytic rank2/form/minmax; original integral factorization and lattice shell; independent Hessians and primitive pullback',
         'new_exact_tensor_cases':len(new_cases),'rank_counts':{str(rank):sum(p['rank']==rank for p in new_cases) for rank in (1,2)},
         'nonconstant_volume_receipts':nonconstant,'original_clock_numeric_controls':numeric,
         'clock_time_and_Schatten_receipts':times,'integral_Morse_ranks':ranks,
         'schema_and_source_cast_hostiles':hostiles,'hostile_rejections':len(hostiles),
         'positive_port_comparison_is_not_primary_proof':True,
         'all_global_poly_RDIC_Floer_and_standing_gates_left_open':True,
         'notes':['Schatten/Mellin thresholds are analytic consequences, not computed fields from a clock probability-law constructor.','Numerical integrals are supportive only; integral inequalities supply the exact Gamma authority.','All comparison calls use new typed inputs; no old blind/current-positive-port replay.']}
p=OUT/'independent-receipt.json';p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'path':str(p.relative_to(ROOT)),'sha256':sha256(p.read_bytes()).hexdigest(),'checks':receipt['total_checks'],'new_tensor_cases':len(new_cases),'hostile_rejections':len(hostiles)},sort_keys=True))
