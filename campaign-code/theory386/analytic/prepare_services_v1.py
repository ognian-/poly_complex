from pathlib import Path
import json,copy,subprocess,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def dump(n,x):(P/n).write_text(json.dumps(x,indent=2)+'\n')
cases={}
def add(label,script,good,changed,hostile):
 cases[label]=dict(script=script,tests={'positive':good,'changed':changed,'hostile':hostile})
base=dict(schema='Theory386CIRIndependent-v1',A='1/2',b='1',epsilon='1/8',x='1',R='8',duration='1/3',clock='2/3',localtime_convention='n(T_h<zeta)=1/scale(h)');c=base|dict(duration='2/5',clock='1/2',R='16');add('cir','cir_independent_v1.py',base,c,base|dict(epsilon='0'))
base=dict(schema='Theory386ContactHeat-v1',h='2',order=4,receiver='fixed-Heisenberg-lattice-volume-2sqrt(h)');add('contact','contact_heat_v1.py',base,base|dict(h='9/4'),base|dict(h='1/4'))
base=dict(schema='Theory386NonintegerThorin-v1',u='3',x='1',subdivisions=16,convolution_cells=16,cutoff_bits=12,endpoint_bits=12);add('thorin','thorin_noninteger_v1.py',base,base|dict(u='7/2',x='3/2'),base|dict(u='4'))
base=dict(schema='Theory386ThorinRefinement-v1',level=3,smax='3/2',objective='sum-of-squared-Laplace-discrepancies-on-fixed-support-simplex');add('refinement','thorin_refinement_v1.py',base,base|dict(level=5),base|dict(objective='linear-exponent-Hessian'))
base=dict(schema='Theory386GraphCorner-v1',q='5',amplitude='1/288',series_terms=160,receiver='original-cyclic-branch-pinching-with-faithful-M3-ancilla');add('graph','graph_corner_v1.py',base,base|dict(q='11/2',amplitude='1/192'),base|dict(receiver='original-E81-depolarizer'))
base=dict(schema='Theory386OriginalSector-v1',time_real='1/4',time_imag='1/8',doeblin_eta='1/10',doeblin_time='1',receiver='original-Psi-full-algebra-complete-heat-deck');add('sector','original_sector_v1.py',base,base|dict(time_real='1/3',time_imag='-1/5',doeblin_eta='1/20'),base|dict(time_real='0'))
base=dict(schema='Theory386DiffuseEntropy-v1',cutoff=8,amplitude='1/288',reference='I3/3-tensor-diag(1/6,1/3,1/2)');add('entropy','diffuse_entropy_v1.py',base,base|dict(cutoff=16,amplitude='1/192'),base|dict(amplitude='1/2'))
base=dict(schema='Theory386AngularExpectation-v1',q='99/20',subdivisions=8,amplitude='1/100000');add('angular','angular_expectation_v1.py',base,base|dict(q='989/200',subdivisions=12),base|dict(amplitude='1/10'))
base=dict(schema='Theory386DiracClifford-v1',mesh=12,heat_time='1/144',amplification=2,receiver='actual-full-metric-cyclic-E81-and-full-Clifford');add('dirac','dirac_clifford_v1.py',base,base|dict(mesh=24,heat_time='1/576',amplification=3),base|dict(mesh=4))
base=dict(schema='Theory386NormalizationDAG-v1',a='1/16',b='1/16',n=256,bits=96,relative_tolerance='1/100',operation_budget=10000,common_event_eta='2/7',source_law='declared-disjoint-product-bits-and-one-common-event');add('normalization','normalization_dag_v1.py',base,base|dict(a='17/8',b='3/16',n=512,operation_budget=20000,relative_tolerance='1/20'),base|dict(a='0'))
base=dict(schema='Theory386HistoryNoise-v1',shape='1',rate='1',step_time='1/2',laplace='1/3',initial_y='2',common_event_eta='2/7',history_mode='actual-initialized-forward-step-product-noise-extension',history=dict(schema='InfiniteRecorderCylinderInput-v1',probability=[2,5],steps=18,event=[]));add('history','history_noise_v1.py',base,base|dict(shape='17/8',step_time='3/4',history=base['history']|dict(steps=20,event=[[0,1],[2,0]])),base|dict(history_mode='original-deterministic-no-noise'))
# Deterministic words are fixtures; only the declared disjoint-coordinate product law supports distribution statements.
def gamma(shapes):
 from fractions import Fraction as Q
 B=256;J=48;K=2;M=2**B;na=sum(int(Q(a))+bool(Q(a)%1) for a in shapes)
 row=[]
 for i in range(na):
  for j in range(J):row.extend([M//2,M//8])
 row.append(M//8)
 return dict(schema='Theory386RationalGamma-v1',shapes=shapes,rates=['1','3/2'],total='1',bits=B,cut_bits=12,min_sum='1/1048576',inner_attempts=J,attempts=K,prefixes=[row]*K,source_semantics='disjoint-coordinate-product-fair-bits-external-premise')
base=gamma(['1/16','17/8']);add('gamma','rational_gamma_v1.py',base,gamma(['3/32','9/4']),base|dict(source_semantics='deterministic-fixture-is-random'))
dump('service-plan-v1.json',cases)
for label,row in cases.items():
 for kind,inp in row['tests'].items():dump(f'{label}-{kind}-input-v1.json',inp)
print('PREPARED',len(cases))
