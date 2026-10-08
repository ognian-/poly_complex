from pathlib import Path
import importlib.util,sys,json,hashlib
from fractions import Fraction as F
import mpmath as mp
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('theory358_sparse_ancilla_native',D/'producer.py');native=importlib.util.module_from_spec(spec);sys.modules[spec.name]=native;spec.loader.exec_module(native)
def write(name,x):(D/name).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
outputs=[]
for n in [7,257,10**12]:
 p=native.fixture(n);out=native.receive_packet(p)
 write('n'+str(n)+'-input.json',p);write('n'+str(n)+'-output.json',out)
 outputs.append({'n':n,'ambient_dimension':81*n,'input_ref':'n'+str(n)+'-input.json','output_ref':'n'+str(n)+'-output.json','identity_allocated':False,'rho_sparse_entries':out['density']['stored_nonzero_sparse_entries'],'E_rho_sparse_entries':out['expected_density']['stored_nonzero_sparse_entries'],'actual_Gamma_Fourier_blocks':5,'actual_Gamma_square_blocks':15,'parent_question_closed':False})
p=native.fixture(1)
for row in p['gram_vectors'][0]:row['ancilla']=0
p['evaluation_pairs']=[[0,0,1,0],[0,0,0,0],[2,0,2,0]]
write('n1-generic-input.json',p);write('n1-generic-output.json',native.receive_packet(p))
# Independent orbit support fact. Every translated vector has two native addresses,
# mutually disjoint supports acrossG, hence all81norm2vectors are orthogonal.
supports=[]
for shift in native.G:
 v=native.vertex_translation(0,shift);w=native.vertex_translation(1,shift)
 supports.append({257*v,257*w+1})
assert all(len(a)==2 for a in supports)
assert all(not a&b for i,a in enumerate(supports) for b in supports[i+1:])
# ActualGamma rates computed through both primaryformula and defining integral.
mp.mp.dps=100
rates=[]
for a in [3,6,9,12]:
 c=mp.sqrt(mp.mpf(3)*a/4)
 formula=mp.log(c)+mp.euler+mp.re(mp.exp(1j*c)*mp.e1(1j*c))
 integral=mp.quad(lambda x:mp.exp(-x)*mp.log(1+mp.mpf(3)*a/(4*x*x))/2,[0,1,mp.inf])
 assert abs(formula-integral)<mp.mpf('1e-90')
 rates.append(formula)
assert all(rates[i]<rates[i+1] for i in range(3))
def realq(q):return mp.mpf(q.numerator)/q.denominator
def entropy(n,u):
 ee=[mp.mpf(1)]+[mp.exp(-u*a) for a in rates]
 p=[sum(realq(c)*e for c,e in zip(native.kernel_coefficients(v),ee)) for v in range(81)]
 assert min(p)>0 and abs(sum(p)-1)<mp.mpf('1e-95')
 eps=mp.mpf(249)/500;f=lambda x:x*mp.log(x)
 D=(sum(f(eps+2*a) for a in p)-81*f(eps+mp.mpf(2)/81))/(81*n*eps+2)
 assert D>0
 return D,p
numeric=[]
for u in [mp.mpf('0.5'),mp.mpf('1.5')]:
 control=[]
 for n in [7,257,10**12]:
  ent,p=entropy(n,u);control.append({'n':n,'relative_entropy':mp.nstr(ent,80),'scaled_entropy':mp.nstr(ent*(81*n*mp.mpf(249)/500+2),80)})
 assert max(mp.mpf(r['scaled_entropy']) for r in control)-min(mp.mpf(r['scaled_entropy']) for r in control)<mp.mpf('1e-75')
 numeric.append({'u':str(u),'actual_probability_minimum':mp.nstr(min(p),80),'cases':control})
write('actual-Gamma-numeric-probe.json',{'schema':'Theory358ActualGammaEntropyNumerics-v1','precision_decimal_digits':100,'rates_Psi3_6_9_12':list(map(lambda x:mp.nstr(x,80),rates)),'direct_defining_integral_vs_matched_Gammaformula_less1e_minus90':True,'actual_clock_probabilities_positive_mass1_numeric':True,'actual_relative_entropy_probes':numeric,'interval_certification':False,'scope':'highprecision numerical check, mathematicalsourcepremise/finite exactblocks/entropyproof separate','automatic_promotions':0})
write('execution-receipt.json',{'schema':'Theory358SparseAllFiniteAncillaExecution-v1','native_cases':outputs,'generic_n1_separate':True,'orthogonal_Gram_orbit_supports':81,'pairwise_support_disjointness_checks':3240,'families_for_evaluation':1,'companion_n_values_are_not_independent_training_families':True,'native_coefficient_scope':'Q-real GramsubsetofC; written channelproofallfinitecomplexmatrices','infinite_solid_or_allcomplex_literal_Gram_port':False,'actual_Gamma_not_scalarrefresh':True,'automatic_promotions':0})
print('n7,n257,n10^12 actualGamma/sparse products+genericn1+independent81Gram orthogonality+actualGammaentropy numericalchecks PASS')
