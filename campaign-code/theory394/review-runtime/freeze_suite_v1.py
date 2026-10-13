from common_v1 import *
import subprocess
G='t394-gasket-finite-perturbation-checker';T='t394-certified-triangular-trace'
g=dict(schema='Theory394GasketPerturbationInput-v1',receiver='declared-rational-perturbation-of-six-cell-gasket',alpha='1',beta='1')
t=dict(schema='Theory394TraceRequest-v1',receiver='classical',t=dict(real='3/2',imag='1/5'),absolute_bits=35)
cases=[]
def add(name,sid,payload,expected):
 ref=save('inputs/'+name+'.json',payload);cases.append(dict(case=name,service=sid,input=ref,expected=expected))
add('gasket-positive',G,g,'checked');add('gasket-changed',G,dict(g,alpha='-3/7',beta='2/5'),'checked');add('gasket-zero',G,dict(g,alpha='0',beta='0'),'checked')
for name,kw in [('original',dict(receiver='original-unperturbed-gasket')),('float',dict(alpha=0.5)),('extra',dict(unprovided_geometric_map=True)),('zero-denominator',dict(beta='2/0')),('bool',dict(alpha=True))]:add('gasket-'+name,G,dict(g,**kw),'guard-rejected')
add('trace-classical',T,t,'checked');add('trace-matrix',T,dict(t,receiver='matrix',t=dict(real='2',imag='1/7')),'checked')
for name,kw in [('pole',dict(t=dict(real='1/2',imag='0'))),('bits-bool',dict(absolute_bits=True)),('bits-low',dict(absolute_bits=19)),('float',dict(t=dict(real=1.5,imag='0'))),('receiver',dict(receiver='original-geometric-trace')),('extra',dict(original_trace_identified=True)),('compact',dict(t=dict(real='11',imag='0')))]:add('trace-'+name,T,dict(t,**kw),'guard-rejected')
raw=[]
for sid,prefix,payload in [(G,'gasket',g),(T,'trace',t)]:
 for name,content in [('duplicate',json.dumps(payload)[:-1]+',"receiver":"'+payload['receiver']+'"}'),('malformed','{"schema":'),('non-json-number',json.dumps(payload)[:-1]+',"unexpected":NaN}')]:
  p=D/'inputs'/(prefix+'-'+name+'-raw.json');p.write_text(content);raw.append(dict(case=prefix+'-'+name,service=sid,input=pin(p),expected='strict-parser-rejected'))
questions=[
 dict(case='finite-transfer',question='Compute the second order transferred differential of a rational changed boundary and retain the cycle.',interface='Theory394GasketPerturbationInput-v1',input_case='gasket-positive',family='finite-homological-perturbation',expected='validated'),
 dict(case='changed-parameters',question='Transport a cycle through two rational perturbation coefficients with exact chain identities.',interface='Theory394GasketPerturbationInput-v1',input_case='gasket-changed',family='finite-homological-perturbation',expected='validated'),
 dict(case='metric-conflict',question='Keep the transferred chain projector and original Euclidean metric simultaneously.',interface='Theory394GasketPerturbationInput-v1',input_case='gasket-positive',family='finite-homological-perturbation',expected='useful-partial'),
 dict(case='wrong-attachment',question='Use a perturbation calculation to realize an unspecified original attachment.',interface='Theory394GasketPerturbationInput-v1',input_case='gasket-original',family='finite-homological-perturbation',expected='invalid'),
 dict(case='complex-trace',question='Enclose the classical hierarchical heat trace at rational complex time.',interface='Theory394TraceRequest-v1',input_case='trace-classical',family='triangular-complex-trace',expected='validated'),
 dict(case='matrix-trace',question='Enclose the matrix multiplicity heat trace with a controlled infinite tail.',interface='Theory394TraceRequest-v1',input_case='trace-matrix',family='triangular-complex-trace',expected='validated'),
 dict(case='pole',question='Evaluate the trace at its exact first real pole.',interface='Theory394TraceRequest-v1',input_case='trace-pole',family='triangular-complex-trace',expected='invalid'),
 dict(case='geometric-trace-missing',question='Identify the original geometric normalized trace with the Hilbert heat trace.',interface='OriginalGeometricTraceMap-v1',input_case=None,family='original-receiver-map',expected='bounded-no-path'),
 dict(case='beta-family',question='Execute a shared beta ratio and total Gamma producer without discarding dependence.',interface='SharedBetaRatioGammaLaw-v1',input_case=None,family='shared-beta-ratio-law',expected='bounded-no-path'),
 dict(case='masked-transfer-family',question='Compute finite transferred differential with the whole perturbation family withheld.',interface='Theory394GasketPerturbationInput-v1',input_case='gasket-changed',family='finite-homological-perturbation',withheld_family='finite-homological-perturbation',expected='bounded-no-path')]
reg=read('campaign-code/theory394/root/proposed-service-registry-v1.json')
actions=[dict(action_id=row['id'],source_interface=row['input_schema'],target_interface=row['output_schema'],statement=row['name']+' '+' '.join(row['guards']),family='finite-homological-perturbation' if row['id']==G else 'triangular-complex-trace',contract=pin('campaign-code/theory394/root/proposed-service-registry-v1.json'),native=False)for row in reg['services'][-2:]]
save('trajectory/frozen-suite-v1.json',dict(schema='Theory394RuntimeProspectiveSuite-v1',cases=cases,raw_cases=raw,questions=questions,actions=actions,ranking_policies=['typed-literal-overlap','statement-idf'],checker_budget_per_case=1,context_informed=True,blind=False,expected_labels_excluded_from_ranking=True,automatic_promotions=0))
save('trajectory/baseline-v1.json',dict(schema='Theory394RuntimeBaseline-v1',commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),configuration=pin('search-current.json'),atlas=pin('atlas-deltas/theory393/atlas/manifest.json'),grammar=pin('atlas-deltas/theory393/grammar-manifest.json'),coordinates=pin('theory393-coordinate-delta.json'),candidate_registry=pin('campaign-code/theory394/root/proposed-service-registry-v1.json'),common_dispatch=pin('apoly/checked_source_service.py'),strict_frontend=pin('apoly/checked_source_service_qualified.py'),current_policy_wrapper=pin('apoly/policy_bound_search_393.py'),current_entrypoint=pin('apoly/current_atlas_search_389.py'),frozen_suite=pin(D/'trajectory/frozen-suite-v1.json'),automatic_promotions=0))
print('frozen',len(cases),'object cases',len(raw),'raw cases',len(questions),'trajectory questions')
