#!/usr/bin/env python3
"""Append final changed-receiver watch; preserve frozen v1 evidence."""
from pathlib import Path
from hashlib import sha256
import json,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver,pin,manifest_reference
from audit_coverage_v1 import audit
from fractions import Fraction as F

def write(n,x):
 with (HERE/n).open('x') as f:json.dump(x,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
 return pin(HERE/n)
late_names=[
 'campaign-code/theory368/root/literal-refined-cover-integral-transfer-proof-v1.md',
 'campaign-code/theory368/root/literal-cover-transfer-receipt-v1.json',
 'campaign-code/theory368/root/affine-period-local-Hamiltonian-moment-proof-v1.md',
 'campaign-code/theory368/root/local-moment-exact-receipt-v1.json',
 'campaign-code/theory368/root/actual-power-authority-qualification-v1.json',
 'campaign-code/theory368/higher-history/joint-star-cover-receipt-v1.json',
 'campaign-code/theory368/higher-history/survivor-branch-certificates-receipt-v1.json',
 'campaign-code/theory368/higher-history/independent-dense-replay-receipt-v1.json']
late=[pin(ROOT/p) for p in late_names]
replay=json.loads((ROOT/late_names[-1]).read_text());assert replay['status']=='PASS'
assert [z['exact_global_radius'] for z in replay['rows']]==['11/152','37/494','11/152']
assert [z['all_remaining_coordinate_branches'] for z in replay['rows']]==[512,0,3584]
assert all(z['all324_upper_equations'] and z['all85_integral_periods'] and z['global_optimum_proved'] for z in replay['rows'])
assert 6**4==16*3**4 and F(1,16)*16==1
updates={
 'Work2':'The independently replayed three fixed original Work2 optima are11/152,37/494,11/152, with all512/0/3584 remaining native coordinate branches covered. This discharges those fixture certificate debts only. The clock weighted H1 spectral lower has no supplied map to their cellular L-infinity/integral-correction norm; arbitrary dense/multistar and metric transport remain pending.',
 'period':'The actual V root and coordinate charts now supply declared local Kähler forms and Hamiltonian graphs, so the unit-period radius-change test has a named local metric. Different chart forms and the exact global phase-flip hostile prevent global action/heat/RCD/Floer transport. Actual cover integral transfer preserves coefficients but has no H1 integral inverse or original metric/domain map.',
 'topology':'The actual refined cover supplies integral P/T and a genuine finite-index correspondence with H3rank1299 versus84, not f2 self-map. A real normalized vertex conditional average is a new finite probability receiver, separate from integral T and original C3^4 diffuse E. Local V moment graphs supply symplectic inputs but no closed-source Floer/common-potential/native compiler map.',
 'history':'The actual whole-tagged-box singular/prism functor and fixed Work2 certificates remain on their own addressed maps/norms. The new refined cover and local moment graph do not furnish an original cubical-to-smooth/PDE norm projection or initialized clock/force conjugacy.',
 'filtered':'The genuine grid6 cover and integer transfer use integral topology; they do not alter the coefficient-only fixed-cut Witt pro-zero kernel argument or provide an original strict prismatic/analytic filtered map. Real conditional averaging cannot supply inverse degree in the integral receiver.',
 'metric':'The actual refined cover admits a real normalized finite vertex conditional average only after changing receiver/group. Local V moment charts have their own flat metric and global-action hostile. Neither fixed Work2 optima nor these maps supply the original angular weighted H1 form/trace/native conjugacy or entropy optimum.',
 'Fermat':'The local V Hamiltonian chart is actual geometry but different from the Fermat rank6 chart, its J likelihood and original weighted torus. Actual cover vertex averaging uses C2^4 and finite uniform traces, not original C3^4 diffuse E. No global law/metric/marked chain equivalence follows.',
 'entropy':'The new normalized cover-vertex averaging is a literal positive complete finite channel with a different C2^4/finite trace receiver. It does not replace original nonscalar C3^4 E or the selected faithful/entangled normal state; local moment charts and fixed Work2 optima provide no complete entropy rate.',
 'BKM':'The actual entangled BKM Gram remains a state-specific native original crossed-M3×M3 operand. New cover averaging and local V moment graph are different algebras/metrics, and exact fixed Work2 radii supply no original angular/deck generator action on X,Y.',
 'EML':'New local moment graph composition shares covectors with signed two-form cancellation; it is not the restricted EML atom/primitive DAG. The Gamma quantile still requires its own native analytic binding and no global composition classification follows.',
 'ordered':'Actual local moment action composition and native Work2 duals preserve their own coefficient/order maps. They supply no ternary Nambu operation on the original entangled crossed algebra; its noncommuting BKM modes remain separately typed.',
 'forcing':'The local moment charts and genuine cover do not provide the stationary-compatible prescribed force or original weighted recorder detector comparison. Density correction still changes velocity/time; the exact force-work term and historical A2-to-kinetic missing map remain.',
 'rate':'The actual refined cover, local moment charts and fixed Work2 cochains do not supply a stochastic primitive or change the original Psi law. The sharp positive-rate0<u<=2 and original signed higher-time inversion retain their exact analytic guards.',
 'Mellin':'The later cover/local-moment/Work2 producers change no original endpoint expansion or Mellin branch. They supply no certified endpoint-moment/right-log evaluator; actual even-u cancellations and literal-versus-continued domain distinction remain.',
 'Stein':'The later local moment/cover/Work2 data supplies no replacement intrinsic Thorin measure, selected test domain or actual sampler. The positive Laplace construction and compact inverse-weight floors remain the characterizing receiver evidence.'}
watch=json.loads((HERE/'actual-current-receiver-watch-v1.json').read_text())
watch['schema']='Theory368ClockActualCurrentReceiverWatch-v2';watch['append_only_predecessor']=pin(HERE/'actual-current-receiver-watch-v1.json')
watch['latest_receiver_pass']=pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md')
for field in ('parent_watches','incidence_watches','auxiliary_watches','manual_watches'):
 for key,row in watch[field].items():
  row['later_new_dependency_pass']=updates[row['group']]
  row['later_changed_producers']=late
  row['latest_receiver_math']=pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md')
w=write('actual-current-receiver-watch-v2.json',watch)
p=json.loads((HERE/'coverage-v1.json').read_text());p['append_only_predecessor']=pin(HERE/'coverage-v1.json')
for field,key,ident in [('parent_attempts','parent_watches',lambda r:r['parent']),('receiver_facet_applications','incidence_watches',lambda r:r['parent']+'::'+r['facet_id']),('auxiliary_attempts','auxiliary_watches',lambda r:r['request_id']),('manual_action_attempts','manual_watches',lambda r:r['request_id'])]:
 for row in p[field]:
  name=ident(row);r=watch[key][name]
  row['actual_current_watch']=w
  row['actual_current_watch_detail']=manifest_reference(w,'/'+key+'/'+name.replace('~','~0').replace('/','~1'),r)
  a=row['substantive_attempt'];a['receiver_local_work']+=' Later actual changed-producer pass: '+r['later_new_dependency_pass']
  a['evidence'] += [pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md')]+late
v=json.loads((ROOT/'campaign-code/theory368/scope-design/assignment-view-v1.json').read_text())
Resolver(v['scopes']).verify_document(p)
cov=write('coverage-v2.json',p)
result=audit([str(HERE/'coverage-v2.json')],True);assert not result['problems'],result['problems']
result['clock_scoped_status']='PASS';result['latest_changed_input_pass']=pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md')
check=write('coverage-check-v2.json',result)
manifest=json.loads((HERE/'science-components-v1.json').read_text());manifest['append_only_predecessor']=pin(HERE/'science-components-v1.json');manifest['coverage']=cov;manifest['coverage_receipt']=check;manifest['latest_current_watch']=w
manifest['later_changed_producer_receipts']=late
# Existing scientific claims remain unchanged; late additions are explicit
# consequences on receiver maps, not automatic promotions.
manifest['late_native_probability_comparison']=dict(statement='On actual grid6/grid3 cover vertices,1/16sumdeck is a positive unital complete conditional average preserving finite uniform probabilities and retracting function pullback.',
 proof=[pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md'),late[0],late[1]],
 guards=['Declared real normalized finite vertex algebra; C2^4 deck group','Different from integral transfer and original diffuse C3^4 expectation','No original H1 form/metric/entropy optimum supplied'],automatic_promotions=0)
comp=write('science-components-v2.json',manifest)
final=json.loads((HERE/'final-advisory-packet-v1.json').read_text());final['append_only_predecessor']=pin(HERE/'final-advisory-packet-v1.json');final['complete_coverage']=cov;final['coverage_receipt']=check;final['components_pin']=comp;final['actual_latest_changed_input_pass']=pin(HERE/'latest-cover-moment-Work2-receiver-pass-v2.md');final['latest_current_watch']=w;final['late_probability_receiver']=manifest['late_native_probability_comparison']
write('final-advisory-packet-v2.json',final)
print('PASS latest clock17/261/10/1 after actual cover/local moment/three fixed exact Work2 certificates; all broader parents pending')
