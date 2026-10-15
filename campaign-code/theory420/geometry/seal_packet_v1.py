from pathlib import Path
import json,hashlib,datetime,gzip
D=Path(__file__).parent
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
cases=[];prior=read(D/'hyperelliptic-adaptive-output-v1.json')['rows']
for name,g,prec in [('valid-g2',2,6),('valid-g3',3,10)]:
 x=read(D/f'public-output-{name}-v1.json');old=next(r for r in prior if r['genus']==g and r['precision']==5)
 assert x['genus']==g and x['precision']==prec and x['status']=='PASS'
 assert all(x[k][i][j]%243==old[k][i][j]for k in ['F','V']for i in range(2*g)for j in range(2*g))
 cases.append(dict(request=pin(D/f'public-request-{name}-v1.json'),response=pin(D/f'public-output-{name}-v1.json'),stderr=pin(D/f'public-stderr-{name}-v1.txt'),exit=0,changed_valid_request=True,compatible_original_basis_mod243=True))
assert 'Original marking required' in (D/'public-stderr-hostile-marking-v1.txt').read_text()
assert (D/'public-output-hostile-marking-v1.json').stat().st_size==0
cases.append(dict(request=pin(D/'public-request-hostile-marking-v1.json'),response=pin(D/'public-output-hostile-marking-v1.json'),stderr=pin(D/'public-stderr-hostile-marking-v1.txt'),exit=1,hostile_rejected=True,reason='Original marking required'))
save('public-service-validation-v1.json',dict(schema='Theory420GeometryPublicServiceValidation-v1',status='PASS',command=['bash','campaign-code/theory361/run-python.sh',str(D/'hyperelliptic_cech_service_v1.py'),'<request.json>'],cases=cases,additional_import_probe=pin(D/'hyperelliptic-adaptive-output-v1.json'),native_composable=False,automatic_promotions=0))
save('service-candidates-v1.json',dict(schema='Theory420GeometryCallableCandidates-v1',services=[dict(id='original-a5-j7-adaptive-cech-fv',program=pin(D/'hyperelliptic_cech_service_v1.py'),public_invocations=pin(D/'public-service-validation-v1.json'),source=pin(D/'source-read-addendum-v1.json'),receiver='Original A5/J7 Cech crystalline basis at prime3',input_contract=dict(genus=[2,3],precision='integer1..32; all positive precisions proved mathematically',prime=3,basis='original-cech'),output_contract='Integral matrices F,V modulo3^precision, F^t J F=3J and FV=VF=3I, cup=-2J in retained basis',guard='No arbitrary curve, prime, marking or actual AS3/PD/Nygaard/solid map.',authority='Separately callable guarded exact computation; written tail proof requires root review.',native_composable=False,native_ports=[],root_adoption_required=True,automatic_promotions=0)],automatic_promotions=0))
e=read(D/'effort-ledger-v1.json');e['schema']='Theory420GeometryEffort-v2';e['previous_version']=pin(D/'effort-ledger-v1.json')
e['rows'] += [dict(task='Changed public source-based precision service requests and guard compatibility',substantive_minutes=0.3,paper_implementation_minutes=0.3),dict(task='Late root corrected octic and actual Cartier donor mathematical comparison',substantive_minutes=0.4,paper_implementation_minutes=0)]
e['total_substantive_minutes']=round(sum(r['substantive_minutes']for r in e['rows']),2);e['protected_implementation_minutes']=round(sum(r['paper_implementation_minutes']for r in e['rows']),2);e['protected_fraction']=e['protected_implementation_minutes']/e['total_substantive_minutes'];e['excluded_reading_admin_wait_minutes_estimate']=15;e['uncertainty_minutes']=5
save('effort-ledger-v2.json',e)
# Audit all immediate current proof/data pins. Historic nested references remain immutable
# provenance and are checked only at their boundary rather than replayed mathematically.
files=['proposed-records-v2.json','post-donor-consumer-passes-v1.json','peer-current-consumer-passes-v1.json','per-test-passes-v2.json','complete-literal-passes-v1.json','discussion-consumer-passes-v1.json','current-qualification-consumer-passes-v1.json','source-consumer-current-addenda-v1.json','discovery-consumer-current-addenda-v1.json','execution-v1.json','public-service-validation-v1.json','service-candidates-v1.json','successor-tests-v2.json']
pins={}
def collect(x):
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=set(x):pins[(x['path'],x['sha256'])]=x
  for y in x.values():collect(y)
 elif isinstance(x,list):
  for y in x:collect(y)
for n in files:collect(read(D/n))
bad=[]
for p in pins.values():
 try:q=pin(p['path'])
 except OSError as e:bad.append(dict(pin=p,error=str(e)));continue
 if q['sha256']!=p['sha256']or q['bytes']!=p['bytes']:bad.append(dict(expected=p,actual=q))
save('pin-validation-v1.json',dict(schema='Theory420GeometryPinValidation-v1',status='PASS'if not bad else'FAIL',unique_exact_pins=len(pins),failures=bad,scope='Every immediate pin recursively present in current own records, consumer joins, current peer records and execution boundary files; no mathematical replay inferred.',automatic_promotions=0))
assert not bad,bad[:3]
v=read(D/'validation-v1.json')
assert v['assigned_tests']==v['per_test_rows']==26 and v['literal_rows']==1028 and v['historical_owned_peer_only_rows']==28 and v['peer_only_pending_rows']==0
assert all(v[k]for k in ['all_assigned_tests_covered','all_discovery_consumers_retained','all_literal_indices_consumed','all_peer_only_rows_have_actual_current_peers'])
packet=dict(schema='Theory420GeometryAdvisoryPacket-v1',role='exact-source/atlas-adapter geometric categorical arithmetic attacker and cross-paper surprise reader',baseline_commit='191b700b93f7664efd79846b702bb1d4b70f29a7',scope='All26 assigned tests and every1028 literal owned-or-watched binding, including28 peer-only owned rows; source/discovery/discussion and current qualification consumers retained.',current_records=pin(D/'proposed-records-v2.json'),derivations=pin(D/'geometry-derivations-v1.md'),late_donor_mathematical_comparisons=pin(D/'post-donor-consumer-passes-v1.json'),coverage=pin(D/'validation-v1.json'),pin_validation=pin(D/'pin-validation-v1.json'),execution=pin(D/'execution-v1.json'),source_before_implementation=[pin(D/'source-read-pins-v1.json'),pin(D/'source-read-addendum-v1.json'),pin(D/'source-constructor-freeze-v1.json')],source_mechanisms=pin(D/'source-mechanism-bindings-v1.json'),chronology=pin(D/'question-proposal-probe-feedback-v1.json'),query_repairs=pin(D/'query-repair-addendum-v1.json'),effort=pin(D/'effort-ledger-v2.json'),services=pin(D/'service-candidates-v1.json'),new_discoveries=pin(D/'new-discoveries-v1.json'),successor_tests=pin(D/'successor-tests-v2.json'),consumer_artifacts=[pin(D/n)for n in files if 'consumer'in n or 'literal'in n or 'per-test'in n],trajectory_evaluation=pin(D/'trajectory-candidates-v1.json'),authority='Advisory written mathematical arguments and exact computational receipts; root independent review/adjudication required. No formal proof, native port or broad parent closure.',strongest_discovery='Actual original cubic81-parameter system has an exact18-dimensional closed slice, nonlinear image in its rank10 linear image, a smooth algebraic8-germ and a written flat Hilbert-family argument; independent direct symbolic substitution passes and outside-slice hostile retained.',principal_residuals=['Global algebraic Cech/Ext/d2 for the same nonzero W, including six nonfree stalks, nodes and reduced semiregularity.','Original marked comparisons among mixed P15, K3/Work2, NS and octic; two octic oriented signs and projective Prym/torsion/period equations.','CM15 nonproduct beyond the excluded double-cover ansatz, CM19 correspondences beyond the dihedral algebra, all55 CM11 actual cochain localization/Gysin/nullhomotopies and detector.','Actual nontrivial AS3 target O action/coefficient map and positive de Rham-Witt/PD/Nygaard/solid maps.','Original Floer higher groupoid/brane/Novikov maps and global conductor boundary/translation/gerbe data.'],automatic_promotions=0,root_adjudicated=False,root_adoption_required=True)
save('advisory-packet-v1.json',packet)
seal=[pin(p)for p in sorted(D.iterdir())if p.is_file() and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory420GeometrySeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=seal,automatic_promotions=0,root_adjudicated=False))
print('Sealed',len(seal),'files;',len(pins),'pins;',v['source_consumer_rows'],'source;',v['discovery_consumer_rows'],'discovery;',v['discussion_consumer_rows'],'discussion; effort',e['total_substantive_minutes'],e['protected_implementation_minutes'],e['protected_fraction'])
