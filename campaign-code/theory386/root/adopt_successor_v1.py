"""Root adopts the personally reviewed complete successor and exact source qualifications."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/';P=D+'successor-prep/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode() if isinstance(x,str)else(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
  else:
   for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
verify(read(P+'seal-v1.json'));a=read(P+'next-tests-v1.json');q=read(P+'root-adoption-qualifications-v1.json')
assert pin(P+'next-tests-v1.json')==q['base_portfolio'];a.update(q['top_level_overrides'])
for t in a['tests']:
 if t['id'] in q['required_test_overrides']:t.update(q['required_test_overrides'][t['id']])
 t['root_adopted_experiment']=True
wa=read(P+'whole-view-assignment-v1.json');wa.update(root_adjudicated=True,adjudicated_by='root',advisory_input=pin(P+'whole-view-assignment-v1.json'),source_precision_qualifications=pin(P+'root-adoption-qualifications-v1.json'))
a.update(root_adjudicated=True,adjudicated_by='root',authority='Root-adopted sequencing within complete conserved frontier; no successor execution or automatic mathematical admission.',advisory_input=pin(P+'next-tests-v1.json'),advisory_qualifications=pin(P+'root-adoption-qualifications-v1.json'),advisory_seal=pin(P+'seal-v1.json'),root_adjudication=pin(O+'mathematical-adjudication-v1.md'),current_admitted_records=pin(O+'selected-records-input-v3.json'),current_residual_decisions=pin(O+'root-residual-decisions-v1.json'),current_receiver_coverage=pin(O+'complete-receiver-coverage-v1.json'),current_source_adjuncts=pin(O+'separately-scoped-source-adjuncts-v1.json'),current_peer_applications=pin(O+'postchange-peer-applications-v1.json'),current_coverage_precedence=pin(O+'coverage-field-precedence-v1.json'),independent_successor_review=pin(D+'review-publication/successor-review-v1.json'),all_advisory_reference_namespaces_preserved=True,current_authority_precedence='Use current admitted records/residual decisions and explicit source precision overrides. Advisory draft wording remains preparation history; all eight exact local completions, five separately scoped source adjuncts and postchange peer applications control; no unconstructed map is imported.')
a['counts']['root_adjudicated']=True;a['counts']['successor_execution_claimed']=False
a['whole_view_assignments']=freeze(O+'successor-whole-view-assignment-v1.json',wa)
assert len(a['tests'])==54 and len({r for t in a['tests']for r in t['consumes_record_ids']})==48
freeze(O+'successor-test-portfolio-v1.json',a)
roles=dict(selected_records='selected-records-input-v3.json',residual_decisions='root-residual-decisions-v1.json',residual_handoff='residual-handoff-v1.json',reviewed_mathematics='reviewed-mathematics-freeze-v3.json',local_debt_lifecycle='local-debt-lifecycle-v1.json',record_assembly='record-assembly-input-v1.json',successor_portfolio='successor-test-portfolio-v1.json')
freeze(O+'input-versions-v1.json',dict(schema='Theory386RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:pin(O+v)for k,v in roles.items()}))
frontier=read(P+'next-tests-v1.json')
assert len(read(O+'local-debt-lifecycle-v1.json')['completed_bindings'])==94
freeze(O+'successor-primary-frontier-v1.txt','Theory387 is the unopened successor to this single authorized Theory386 campaign. Execute all54 root-adopted changed tests consuming48 current clauses and all50 inherited test lineages. Preserve63 original parents,556 operative facets,2290 operative bindings,46 literal source actions,5307 historical contexts and94 completed whole inputs. Exactly eight Gamma-normalization bindings met their literal finite existential test and remain completed inputs; their broader native/law/CM questions are retained on existing live bindings. The complete successor design, source-action passes and whole-view assignments are mandatory, not a menu. Advance actual producer span and descent for CM11/CM15/CM19/K3; original metric, law, history, signed chain and Work2 receiver maps; and coefficient/domain-sensitive composition. New cross-line tests explicitly connect original object Jacobians/metrics with Gamma/RDIC, fold and retained history with poly higher relations, integral retraction transport with derived maps, and the C5 generated-lattice obstruction with outside-lattice curve producers. Preserve all165 additive analytic qualifications, independently scoped source adjuncts and root postchange receiver applications. The originalPsi sector, full weight11 image, three CM11 integral blocks and repaired finite normalizer are proved inputs rather than stale pending tasks. Actual common-cover rationalH1 maps, numerical geometric minorization, arbitrary finite-entropy production, full K3 object/graph and analytic solid completion remain distinct obligations. Future planned paper implementation is26/72 substantive units, subject to actual minimum25percent reconciliation. Fresh blind four-client sentinels precede conditioned exact-source/adapter/surprise readers; independent skeptical reconstruction and verifier-constrained trajectory evaluation remain mandatory. Root-adjudicate all mathematics, retain full evidence/guards, test actual public recipes, conserve the complete successor and commit/push coherent phases. No Theory387 execution or opening is authorized by this handoff. Automatic promotions remain zero.\n')
print(json.dumps(dict(status='ROOT-SUCCESSOR-AND-ROLE-MAP-FROZEN',tests=54,clauses=48)))
