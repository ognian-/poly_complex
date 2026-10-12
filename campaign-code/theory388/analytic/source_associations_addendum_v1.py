from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,v):(P/n).write_text(json.dumps(v,indent=2)+'\n')
a=json.load(open(P/'proposed-records-v1.json'));tests=json.load(open(ROOT/'campaign-code/theory388/continuity-prep/complete-assignment-v1.json'))['tests'];T={x['ordinal']:x for x in tests};local=json.load(open(P/'source-action-applications-v1.json'))['rows'];L={r['inventory_ordinal']:(i,r)for i,r in enumerate(local)};peerpath=ROOT/'campaign-code/theory388/integral-history/per-source-action-results-v2.json';peer=json.load(open(peerpath))['source_actions'];I={r['source_action_ordinal']:(i,r)for i,r in enumerate(peer)};links=[]
for r in a['records']:
 n=int(r['id'].split('-')[2]);out=[]
 for ordinal in T[n]['source_action_ordinals']:
  if ordinal in L:
   i,s=L[ordinal];v=dict(source_action_ordinal=ordinal,commitment_id=s['commitment_id'],literal_source_ref=s['all_original_source_action'],source_specific_guard=s['current_source_specific_guard'],exact_literal_next_action=s['original_literal_next_action'],actual_changed_application=s['source_mechanism_pass'],residual=s['remaining_source_operand'],source_result_ref=dict(manifest=pin(P/'source-action-applications-v1.json'),json_pointer='/rows/'+str(i)),source_read_packet=s['source_read_pins'],evidence=s['actual_evidence'],status='candidate-receiver-local-application-with-all-qualifications',parent_pending=True,automatic_promotions=0)
  elif ordinal in I:
   i,s=I[ordinal];v=dict(s,source_result_ref=dict(manifest=pin(peerpath),json_pointer='/source_actions/'+str(i)),cross_lane_input=True,scope='integral source application retained; analytic result does not discharge its missing original force/history/core map')
  else:raise ValueError('Missing explicit source result '+str(ordinal))
  out.append(v)
 r['source_action_results']=out;r['all_literal_source_associations_present_at_first_publication']=True;r['source_result_indexing_does_not_promote']=True
 links.append(dict(record_id=r['id'],source_action_ordinals=[x['source_action_ordinal']for x in out]))
a.update(schema='Theory388AnalyticProposedRecords-v2',historical_sealed_v1=pin(P/'proposed-records-v1.json'),source_association_addition_only=True,automatic_promotions=0);dump('proposed-records-v2.json',a);dump('source-association-index-v1.json',dict(records=links,automatic_promotions=0));(P/'publication-addendum-v1.md').write_text('The candidate statements and residuals from sealedv1 are unchanged. proposed-records-v2.json adds literal source_action_results directly to every relevant candidate, including peer-owned17/33 with pinned integral results. Empty source-action lists remain explicit for independent local constructions. This is an append-only searchable association proposal, not mathematical promotion.\n')
files=[pin(p)for p in sorted(P.rglob('*'))if p.is_file()and p.name not in ['seal-v2.json']and'__pycache__'not in p.parts];dump('seal-v2.json',dict(schema='Theory388AnalyticSeal-v2',preserved_previous_seal=pin(P/'seal-v1.json'),artifacts=files,root_adjudicated=False,automatic_promotions=0));print('v2 source associations',sum(len(r['source_action_results'])for r in a['records']),'records',len(a['records']))
