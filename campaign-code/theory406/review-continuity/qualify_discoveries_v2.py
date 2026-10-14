"""Append root-directed qualifications for two misbound discovery summaries.

No mathematics is recomputed. The exact selected records are unchanged, and
all historical author text, consumer identities and sealed v1 bytes survive.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import argparse,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
D='campaign-code/theory406/';P=str(O.relative_to(R))+'/'
plan={}
def raw(path):return plan[path]if path in plan else(R/path).read_bytes()
def pin(path):
 b=raw(path);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(ref):
 path=ref['path']if isinstance(ref,dict)else ref
 if isinstance(ref,dict):assert pin(path)==ref
 return json.loads(raw(path))
def ptr(ref,where=''):
 return dict(manifest=pin(ref)if isinstance(ref,str)else ref,json_pointer=where,full_record_preserved=True)
def save(name,value):
 path=P+name+'-v2.json';assert path not in plan
 plan[path]=(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
 return pin(path)
def rebind(value,old,new):
 if value==old:return deepcopy(new)
 if isinstance(value,dict):return {k:rebind(v,old,new)for k,v in value.items()}
 if isinstance(value,list):return [rebind(v,old,new)for v in value]
 return value
ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args()
oldp=pin(P+'advisory-packet-v1.json');A=read(oldp);C=read(A['root_selected'])['records'];by={r['ordinal']:r for r in C}
oldseal=pin(P+'seal-v1.json')
for r in read(oldseal)['files']:assert pin(r['path'])==r
authorpin=pin(D+'integral-history/new-discoveries-v1.json');author=read(authorpin)['questions']
specs=[dict(
 id='t406-integral-flat-root-Witt-annihilation',author_index=6,primary=48,secondary=42,
 actual_current_result='All nine actual ordinary W4 forms are annihilated after the faithfully flat R4 root base change. Ordinary differentials vanish while the negative cotangent information survives as R_infty[1]; this does not annihilate derived Witt or Nygaard data.',
 primary_question='Construct the PD/derived-de-Rham/Nygaard comparison retaining the degree-minus-one relation and 3-torsion; compare the finite original K_n receiver with the root colimit under the actual Galois and solid tensor/limit guards.',
 remaining_operand='PD and derived-de-Rham/Witt/Nygaard comparison retaining 3-torsion, the actual Galois action, and the original finite K_n versus root-colimit solid completed-tensor/limit comparison remain. The separate q_E0 crystalline lattice problem is retained as a secondary consumer.',
 secondary_question='Separately compute the embedded q_E0 pull/push Dieudonne matrices and actual 3-primary intersection defects. The degree-three integral correspondence bound does not replace the ordinary-W4 annihilation and derived comparison question.',
 evidence=pin(D+'integral-history/witt-root-annihilation-v1.json'),
 guard='Faithfully flat ring injectivity does not imply injectivity of ordinary differentials. VF=3 is used on degree-zero Witt elements before d; surviving degree-minus-one and 3-torsion data forbid inferring a derived/Nygaard vanishing theorem.'),dict(
 id='t406-integral-DPP-integral-state-obstruction',author_index=7,primary=72,secondary=75,
 actual_current_result='Each of the four actual partitions has original fine-point pairs with the same E0 average and different original next coarse laws. A positive integral bistochastic idempotent is the identity, so a nontrivial uniform-state average is not an original integral-lattice projection.',
 primary_question='Build a rational or retained-fine-state alternative preserving the original chain, cup and state guards, and compare its actual conditioned transition. Keep any changed lattice index or nonpositive alternative explicit; retain recorder normalization only as a secondary consumer.',
 remaining_operand='An actual rational or retained-fine-state conditional transition preserving the original chain/cup/state interface remains. Pointwise cup multiplicativity, physical full conditional history, changed-lattice indices and nonpositive alternatives are separate guards; the recorder normalization problem persists only as a secondary consumer.',
 secondary_question='Separately compile rational normalization on retained recorder tape and compare alphabet/primitive-branch realization. This secondary recorder construction does not recover the original fine conditional law or evade the positive integral bistochastic projection obstruction.',
 evidence=pin(D+'integral-history/dpp-integral-state-v1.json'),
 guard='Rational cochain homotopy does not reconstruct a lost fine conditional law. The original generator L and changed metric generator Lbar remain distinct; no source conditional graph-fibre law is transported without its actual degree hypotheses.')]
for s in specs:
 assert author[s['author_index']]['id']==s['id']
 s['full_original_author_discovery']=ptr(authorpin,'/questions/'+str(s['author_index']))
 s['root_selected_primary_record']=ptr(A['root_selected'],'/records/'+str(s['primary']-1))
 s['root_selected_secondary_record']=ptr(A['root_selected'],'/records/'+str(s['secondary']-1))
 s['preserved_consumer_test_ordinals']=author[s['author_index']]['consumers']
 s['selected_primary_statement']=by[s['primary']]['statement']
 s['selected_primary_guards']=by[s['primary']]['guards']
qualification=save('new-discovery-misbinding-qualification',dict(schema='Theory406RootDirectedDiscoverySummaryQualification-v2',status='PASS-ADVISORY',authority='Root manually directed this qualification after identifying two copied author summaries. Existing root-selected72 and48 provide the primary mathematics; no numerical replay or new promotion occurs.',root_selected=A['root_selected'],root_mathematical_adjudication=A['root_mathematical_adjudication'],previous_advisory=oldp,records=specs,historical_author_records_unchanged=True,discovery_ids_and_consumers_unchanged=True,root_adoption_required=True,automatic_promotions=0))
HD=read(A['new_discovery_handoff']);ND=deepcopy(HD);index={d['id']:i for i,d in enumerate(ND['questions'])}
for si,s in enumerate(specs):
 d=ND['questions'][index[s['id']]];assert d['full_new_question_and_guards']==author[s['author_index']]
 d['previous_unqualified_discovery']=ptr(A['new_discovery_handoff'],'/questions/'+str(index[s['id']]))
 d['historical_unqualified_primary_next_questions_by_consumer']=deepcopy(d['declared_primary_next_questions_by_consumer'])
 d['root_directed_summary_qualification']=ptr(qualification,'/records/'+str(si))
 d['current_root_qualified_result']=s['actual_current_result']
 d['current_root_qualified_remaining_operand']=s['remaining_operand']
 d['next_exact_test']=s['primary_question']
 d['current_primary_producer_test_ordinal']=s['primary']
 d['secondary_consumer_test_ordinals']=[s['secondary']]
 d['evidence'].extend([s['evidence'],s['root_selected_primary_record'],ptr(qualification,'/records/'+str(si))])
 d['guards'].append(s['guard'])
 for n in d['tests']:
  row=d['declared_primary_next_questions_by_consumer'][str(n)]
  row['historical_unqualified_literal_new_question']=row['literal_new_question']
  row['literal_new_question']=s['primary_question']
  row['root_qualified_primary_question']=s['primary_question']
  row['consumer_specific_question']=s['secondary_question']if n==s['secondary']else s['primary_question']
  row['consumer_role']='separate-secondary-producer'if n==s['secondary']else'primary-mechanism-or-receiver-consumer'
  row['primary_result_record']=s['root_selected_primary_record']
  row['root_directed_summary_qualification']=ptr(qualification,'/records/'+str(si))
ND.update(schema='Theory406CompleteDiscoveryConsumerHandoff-v2',previous_revision=A['new_discovery_handoff'],root_directed_summary_qualification=qualification,qualification_scope='Only the named two new-discovery summaries and current primary question maps change. All455 IDs,2341 consumer pairs, full authored records, literal questions and selected mathematics are preserved.')
newdisc=save('complete-discovery-handoff',ND)
T=rebind(read(A['successor_test_portfolio']),A['new_discovery_handoff'],newdisc)
for t in T['tests']:
 for row in t['additional_discovery_questions']:
  if row['id']not in {s['id']for s in specs}:continue
  s=next(s for s in specs if s['id']==row['id'])
  row['previous_unqualified_next_exact_test']=row['next_exact_test']
  row['next_exact_test']=s['primary_question']
  row['current_primary_question']=s['primary_question']
  row['consumer_specific_question']=s['secondary_question']if t['ordinal']==s['secondary']else s['primary_question']
  row['root_directed_summary_qualification']=qualification
T.update(schema='Theory406AdvisorySuccessorPortfolio-v2',previous_revision=A['successor_test_portfolio'],root_directed_summary_qualification=qualification)
newport=save('successor-test-portfolio',T)
SP=deepcopy(read(A['successor_preservation']));SP.update(schema='Theory406AdvisoryCompletePreservation-v2',previous_revision=A['successor_preservation'],successor_portfolio=newport,current_discovery_handoff=newdisc,root_directed_summary_qualification=qualification)
newpreserve=save('successor-preservation',SP)
V=deepcopy(read(A['validation']));V.update(schema='Theory406ContinuityValidation-v2',previous_revision=A['validation'],qualified_discovery_summary_count=2,all_discovery_ids_and_consumers_preserved=True,current_discovery_handoff=newdisc,current_successor_portfolio=newport,root_directed_summary_qualification=qualification)
newvalidation=save('validation',V)
B=deepcopy(A);B.update(schema='Theory406ContinuityFinalAdvisory-v2',previous_revision=oldp,validation=newvalidation,new_discovery_handoff=newdisc,successor_test_portfolio=newport,successor_preservation=newpreserve,root_directed_discovery_summary_qualification=qualification,qualification_precedence='The root-directed discovery summary qualification supersedes the two copied author summaries; exact author records and their original evidence remain immutable. Current primary questions address selected72 DPP and48 ordinary-W4/derived data; recorder75 and crystalline42 remain separate secondary consumers. All prior root mathematics, literal/source/discovery guards and pending decisions retain their authority.')
newadvisory=save('advisory-packet',B)
assert len(ND['questions'])==455 and sum(len(d['tests'])for d in ND['questions'])==2341 and len(T['tests'])==89
if a.apply:
 for path,b in plan.items():assert not(R/path).exists()or(R/path).read_bytes()==b
 for path,b in plan.items():(R/path).write_bytes(b)
print(json.dumps(dict(mode='APPLIED'if a.apply else'PREVIEW',advisory=newadvisory,qualification=qualification,changed_output_files=len(plan),original_v1_seal=oldseal),indent=2))
