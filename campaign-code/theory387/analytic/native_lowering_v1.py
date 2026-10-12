"""Audit the CURRENT reviewed rounded DAG against installed native sorts/evaluators."""
from common_v1 import *
import runpy,collections,inspect
sys.path.insert(0,str(ROOT/'apoly'))
import theory128_eml_dag as eml
import theory285_native as ng

def run(d):
 strict(d,'schema a b n bits relative_tolerance operation_budget common_event_eta source_law','Theory387NativeLowering-v1')
 current=ROOT/'campaign-code/theory386/review-analytic/normalization_dag_v2.py';request=dict(d,schema='Theory386NormalizationDAG-v1');out=runpy.run_path(str(current))['run'](request)
 audit=json.load(open(P/'native-signature-audit-v1.json'));rules=audit['rules'];numeric_sorts={'OutwardRealInterval','RoundedRealInterval','RealInterval'}
 exact=[r for r in rules if r['output'] in numeric_sorts];trace=out['node_trace'];attempts=[]
 for idx,(op,enc0) in enumerate(trace):
  q0,q1=map(Q,enc0);on_grid=all((q*2**d['bits']).denominator==1 for q in(q0,q1));assert on_grid and q0<=q1
  attempts.append(dict(node=idx,operation=op,rounded_interval=enc0,required_output_sort='OutwardRealInterval',matching_installed_rules=[r['name']for r in exact],status='no-compatible-installed-output-sort'))
 try:ng.gamma([request]);native_gamma={'unexpected_accept':True}
 except Exception as e:native_gamma={'rejected':True,'type':type(e).__name__,'reason':str(e)}
 floating=eml.jet(eml.E(eml.X(0),eml.X(1)),[1,2])[0]
 try:eml.jet(eml.E(eml.X(0),eml.X(1)),[(1,1),(2,2)]);interval={'unexpected_accept':True}
 except Exception as e:interval={'rejected':True,'type':type(e).__name__,'reason':str(e)}
 assert not exact and native_gamma.get('rejected')and interval.get('rejected')and out['final_reciprocal_counted_and_grid_rounded']
 return dict(status='native-lowering-obstructed-on-frozen-installed-signatures',current_implementation=str(current.relative_to(ROOT)),current_implementation_sha256=hashlib.sha256(current.read_bytes()).hexdigest(),current_revision=2,current_receiver_output=out,native_rules_checked=len(rules),native_interfaces_checked=len(audit['interfaces']),all_node_attempts=attempts,primitive_counts=dict(collections.Counter(r[0]for r in trace)),final_reciprocal_attempt=attempts[-1],actual_native_gamma_rule_attempt=native_gamma,actual_EML_floating_test={'value':[floating.real,floating.imag],'branch_sheet':0,'directed_interval_guarantee':False},actual_EML_interval_input_attempt=interval,native_source_law_producer_installed=False,required_port_map={'input':'declared independent bit source plus exact rational a,b and event eta','intermediate':'positive outward real interval with binary-grid rounding and operation-cost trace','output':'Gamma/Beta/Dirichlet enclosure plus independent-law coupling receipt'},local_normalizer_is_separately_callable=True,reciprocal_repair_is_prior_Theory386_input=True,no_new_repair_credit=True,completion_scope='No compatible composed native receiver in the pinned427-rule grammar; formal EML expressibility and separately executed numerical DAG stay distinct',automatic_promotions=0)
if __name__=='__main__':cli(run)
