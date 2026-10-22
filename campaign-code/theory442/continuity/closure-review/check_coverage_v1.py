#!/usr/bin/env python3
"""Second-path structural coverage audit; no installation or mathematical promotion.

Reprojects the complete canonical ledger and checks the actual staged suffix,
feedback conservation, inherited facets, watches and physical pins without
calling the campaign detour gate. A fresh independent human-readable structural
review must bind the same stage. Root alone decides and installs mathematics.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import json
import sys

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from detour_gate_v2 import load_canonical, read_pin, all_pins, need
from segmented_ledger_v1 import LedgerSnapshot, decode, encode, contained

BASE='campaign-code/theory442/'
C=BASE+'continuity/'
EXPECTED_UNFINISHED={'t442-feedback-'+s for s in ('k10','k11','k12','o09','o10','o11','m06','m07')}

def pin(name):
 raw=contained(ROOT,name).read_bytes()
 return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
def load(name):return decode(contained(ROOT,name).read_bytes())
def exact(value,wanted,label):
 need(type(value) is int and value==wanted,'Wrong exact '+label)
def affected(items,event):
 change=event['changes'];result=set()
 for cid,item in items.items():
  if item['status']=='closed':continue
  if (set(item['watch_lines'])&set(change['lines']) or
      ('all-lines' in item['watch_lines'] and (change['lines'] or change['inputs'])) or
      set(item['watch_inputs'])&set(change['inputs']) or
      set(item['dependencies'])&set(change['commitment_ids']) or cid in change['commitment_ids']):result.add(cid)
 return result

def run(stage_path,independent_path):
 stage=load(stage_path)
 need(stage.get('schema')=='Theory442ClosureStaging-v1' and stage.get('status')=='STAGED-CLOSURE-GATE-PASS','Exact staged closure required')
 overlay_prefix=stage['staged_publication_directory']+'/'
 overlay={ref['path'][len(overlay_prefix):]:read_pin(ROOT,ref) for ref in stage['artifacts'] if ref['path'].startswith(overlay_prefix)}
 need(overlay and all(name.startswith('discovery-frontier/commitment-segments/') for name in overlay),'Invalid staged overlay')
 all_pins(ROOT,stage,overlay)
 plan=decode(read_pin(ROOT,stage['root_plan']))
 need(plan.get('adjudicated_by')=='root' and plan.get('approved') is True and plan.get('template_only') is False,'Root-admitted actual closure plan required')
 all_pins(ROOT,plan,overlay)
 opening=decode(read_pin(ROOT,plan['opening_scope']))
 exact(opening['opening_event_count'],6078,'opening count')
 active=set(opening['active_commitment_ids']);deferred=set(opening['deferred_commitment_ids'])
 exact(len(active),3,'active');exact(len(deferred),275,'deferred')
 current=LedgerSnapshot(ROOT)
 need(current.manifest_ref==opening['opening_prefix']['manifest']==stage['baseline_manifest'],'Current canonical opening differs')
 canonical,cache,before=load_canonical()
 old_events=list(current.iter_events());exact(len(old_events),6078,'current events')
 old=canonical.project(old_events)
 staged=LedgerSnapshot(ROOT,stage['proposed_manifest'],overlay=overlay)
 staged.verify_prefix(opening['opening_prefix'],6078)
 events=list(staged.iter_events());exact(len(events),6082,'proposed events')
 need(events[:6078]==old_events,'Historical canonical events changed')
 suffix=events[6078:]
 need([e['sequence'] for e in suffix]==[6079,6080,6081,6082] and suffix[0]['event']=='change','Wrong closure suffix')
 need(all(e['event']=='attempt' and e['outcome']=='partial' and e['adjudicated_by']=='root' for e in suffix[1:]) and
      {e['commitment_id'] for e in suffix[1:]}==active,'Three exact root partial attempts required')
 need(all(e['scope_id']==opening['scope_id'] for e in suffix),'Wrong closure scope')
 for event in suffix:
  exact(event['automatic_promotions'],0,'event promotions')
  all_pins(ROOT,event,overlay)
 final=canonical.project(events)
 exact(len(old),492,'old commitments');exact(len(final),492,'final commitments')
 exact(sum(item['status']=='closed' for item in final.values()),214,'closed commitments')
 pending={cid for cid,item in final.items() if item['status']!='closed'}
 need(pending==active|deferred and not active&deferred,'Complete active/deferred partition lost')
 for cid in deferred:
  need({k:v for k,v in old[cid].items() if k!='revisit_after'}==
       {k:v for k,v in final[cid].items() if k!='revisit_after'},'Deferred mathematical record changed: '+cid)
 for cid in active:
  need(final[cid]['attempts'][-1]['sequence']>final[cid]['revisit_after'],'Stale actual attempt: '+cid)
  need(final[cid]['attempts'][-1]['question_addressed']==old[cid]['question'],'Parent question narrowed: '+cid)
 executed=decode(read_pin(ROOT,stage['executed_scope']))
 closure=executed['closure']
 exact(closure['deferred_execution_credit'],0,'deferred execution credit')
 successor=decode(read_pin(ROOT,stage['successor_execution_scope']))
 conservation=decode(read_pin(ROOT,stage['successor_conservation_scope']))
 need(set(successor['active_commitment_ids'])==active and set(successor['deferred_commitment_ids'])==deferred,
      'Successor changed active/deferred partition')
 need(set(conservation['carried_commitment_ids'])==pending and set(conservation['must_attempt_commitment_ids'])==pending,
      'Complete return frontier lost')
 exact(successor['opening_event_count'],6082,'successor prefix')
 staged.verify_prefix(successor['opening_prefix'],6082)
 fresh={}
 for event in suffix:
  for cid in sorted(affected(final,event)&deferred):fresh.setdefault(cid,[]).append(event['sequence'])
 watches={cid:list(sequences) for cid,sequences in opening['inherited_deferred_watch_changes'].items()}
 for cid,sequences in fresh.items():watches.setdefault(cid,[]).extend(sequences)
 need(closure['new_deferred_watch_changes']==fresh and closure['deferred_watch_changes']==watches and
      successor['inherited_deferred_watch_changes']==watches,'Deferred watch handoff mismatch')
 need(set(watches)==deferred,'Missing inherited deferred watch')
 need(successor['authorized_detour']==opening['authorized_detour'] and
      successor['inherited_complete_scope']==opening['inherited_complete_scope'] and
      successor['return_condition']==opening['return_condition'],'Detour return conditions changed')

 catalog=load(C+'feedback-question-supplement-v1.json')
 feedback=decode(read_pin(ROOT,plan['feedback_disposition']))
 handoff=decode(read_pin(ROOT,plan['successor_feedback_handoff']))
 need(feedback['adjudicated_by']=='root','Root feedback decisions required')
 rows=feedback['questions'];expected={q['question_id']:q for q in catalog['questions']}
 actual={q['question_id']:q for q in rows}
 exact(len(rows),35,'feedback rows');need(len(actual)==35 and set(actual)==set(expected),'Feedback question coverage lost')
 for qid,row in actual.items():
  need(all(row[k]==expected[qid][k] for k in ('commitment_id','facet','question','completion_test','disposition')),
       'Registered feedback predicate changed: '+qid)
  if expected[qid]['disposition']=='required-revision':need(row['status']=='addressed' and row['evidence'],'Required revision not addressed')
  if row['status']!='pending':need(row['evidence'],'Claimed feedback result lacks evidence')
  all_pins(ROOT,row,overlay)
 counts=Counter(row['status'] for row in rows)
 need(counts==Counter(addressed=27,partial=1,pending=7),'Feedback disposition counts changed')
 unfinished=[row for row in rows if row['status']!='addressed']
 need({row['question_id'] for row in unfinished}==EXPECTED_UNFINISHED,'Specific optional commitment was lost or reclassified')
 need(handoff['questions']==unfinished and successor['feedback_question_handoff']==plan['successor_feedback_handoff'],
      'Successor omitted or changed exact unfinished feedback')
 need(actual['t442-feedback-k10']['status']=='pending','General source-known Tate geometric application must remain pending')
 facets=decode(read_pin(ROOT,plan['facet_handoff']))
 prior=load('campaign-code/theory441/root/facet-handoff-v1.json')
 old_facets={(cid,row['facet']) for cid,values in prior['facets'].items() for row in values}
 new_facets={(cid,row['facet']) for cid,values in facets['facets'].items() for row in values}
 need(len(old_facets)==19 and new_facets==old_facets,'Inherited facet coverage changed')
 need(all(row['parent_closed'] is False and row['facet_closed'] is False for values in facets['facets'].values() for row in values),
      'A paper repair falsely closed a broader facet')
 all_pins(ROOT,facets,overlay);all_pins(ROOT,feedback,overlay);all_pins(ROOT,handoff,overlay)
 independent=load(independent_path)
 need(independent.get('status','').startswith('PASS') and pin(stage_path) in independent.get('input_pins',[]),
      'Independent structural reviewer must bind this actual stage')
 exact(independent.get('automatic_promotions'),0,'independent review promotions')
 all_pins(ROOT,independent,overlay)
 current.finish();staged.finish()
 need(cache.trail(cache.CHECKER)==before,'Historical checker changed')
 return dict(schema='Theory442IndependentClosureCoverage-v1',status='PASS-STRUCTURAL-COVERAGE',
  input_pins=[pin(stage_path),stage['root_plan'],plan['opening_scope'],plan['feedback_disposition'],
              plan['successor_feedback_handoff'],plan['facet_handoff'],pin(independent_path)],
  independent_structural_review=pin(independent_path),implementation=pin(str(Path(__file__).relative_to(ROOT))),
  events=6082,commitments=492,closed=214,pending=278,active=3,deferred=275,facets=19,
  new_change_sequence=6079,new_partial_attempts=[6080,6081,6082],new_registrations=0,new_parent_closures=0,
  feedback_questions=35,feedback_addressed=27,feedback_unfinished=8,required_revisions_addressed=26,
  inherited_watched_handoffs=275,newly_changed_deferred=len(fresh),conserved_watched_handoffs=len(watches),
  deferred_execution_credit=0,root_installation_permitted_within_authorized_campaign=True,
  qualification='Structural readiness conditional on the separately required final runtime review. This audit supplies no mathematical proof, promotion or new user authorization; root alone installs.',
  canonical_writes=0,automatic_promotions=0)

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--stage',default=C+'staged-v1/staging-manifest.json')
 parser.add_argument('--independent-review',required=True)
 parser.add_argument('--output',default=C+'closure-review/coverage-review-v1.json')
 args=parser.parse_args()
 try:
  result=run(args.stage,args.independent_review)
  target=contained(ROOT,args.output);need(target.is_relative_to(HERE),'Audit output must remain in closure-review')
  raw=encode(result);need(not target.exists() or target.read_bytes()==raw,'Choose additive audit version')
  target.parent.mkdir(parents=True,exist_ok=True)
  if not target.exists():target.write_bytes(raw)
  print(json.dumps({k:result[k] for k in ('status','events','active','deferred','facets','feedback_questions','feedback_unfinished','canonical_writes')},indent=2))
 except (ValueError,KeyError,TypeError,OSError) as error:parser.exit(2,str(error)+'\n')
