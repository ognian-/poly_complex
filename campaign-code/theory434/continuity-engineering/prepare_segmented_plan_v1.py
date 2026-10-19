"""Root-admitted suffix -> reviewable Theory424 append plan. No installation path.
The root must materialize and review successor/executed scopes before this gate.
"""
from common_v1 import *
import argparse,sys
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def prepare(path,version):
 s=Store();a=s.read(path)
 need(a.get('schema')=='Theory434SegmentedClosurePlanAdmission-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root'and a.get('automatic_promotions')==0,'Root exact-suffix admission required')
 need(a['implementation']==pin(OWN+'prepare_segmented_plan_v1.py'),'Helper digest changed')
 scope=s.checked(a['opening_scope']);successor=s.checked(a['successor_scope']);executed=s.checked(a['executed_scope'])
 need(successor.get('campaign')=='Theory435'and successor.get('campaign_opened')is False and successor.get('successor_requires_new_authorization')is True,'435 must remain unopened and unauthorized')
 need(a['new_whole_binding_closures']==0 and a['all_original_parents_pending']is True,'Whole parent/binding closure unsupported')
 for k in ['continuity_assembly','paper_facet_gate','root_continuity_admission']:s.observe(a[k])
 need(s.checked(a['continuity_assembly'])['status']=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED','Incomplete assembly')
 need(s.checked(a['paper_facet_gate'])['status']=='PASS','Additional paper coverage gate failed')
 suffixpin=s.observe(a['event_suffix']);suffix=(ROOT/suffixpin['path']).read_bytes();events=[parse(line)for line in suffix.splitlines()if line]
 snapshot=L.LedgerSnapshot(ROOT);snapshot.verify_prefix(scope['opening_prefix'],scope['opening_event_count']);old=list(snapshot.iter_events())
 need(len(old)==scope['opening_event_count'],'Unexpected postopening events require root reconciliation')
 canonical,cache,_=C.load_canonical();items=canonical.project(old);pending={cid for cid,item in items.items()if item['status']!='closed'}
 need(pending==set(scope['carried_commitment_ids'])and len(pending)>=314,'Full opening pending set required')
 attempts=[e for e in events if e['event']=='attempt'];need(pending<={e['commitment_id']for e in attempts},'Every broad parent AND new paper child needs distinct canonical attempt')
 need(all(e.get('adjudicated_by')=='root'and e.get('automatic_promotions')==0 for e in attempts),'Unadmitted canonical attempts')
 new=old+events;projected=canonical.project(new);canonical.validate_scope(new,successor);canonical.validate_scope(new,executed)
 paper_inventory=s.checked(scope['wave46_registration']['inventory']);paper_children={f['commitment_id']for f in paper_inventory['facets']};broad=pending-paper_children
 need(len(broad)==63 and all(projected[cid]['status']!='closed'for cid in broad),'Local source results cannot close any original broad parent')
 need(successor['opening_event_count']==len(new),'Successor omits latest discoveries/events')
 need(set(successor['carried_commitment_ids'])=={cid for cid,item in projected.items()if item['status']!='closed'},'Successor loses pending original/new questions')
 # The canonical closure checker includes source/search evidence and successor refs.
 evidence_cache=cache.EvidenceCache(canonical)
 with evidence_cache.installed():
  canonical.project(new,ROOT)
  for refs in executed.get('closure_evidence',{}).values():
   for evidence in refs:canonical.check_ref(ROOT,evidence)
  predicates=canonical.closure_check(new,executed,None);evidence_cache.finish()
 plan=L.prepare_append(snapshot,suffix);out=OWN+f'segmented-plan-v{version}/';outputs=[]
 for destination,raw in plan.outputs.items():
  staged=write_owned(out+destination,raw,True);outputs.append(dict(destination=destination,staged=staged))
 report=dict(schema='Theory434ReviewedSegmentedPlan-v1',status='PREPARED-NOT-INSTALLED',root_admission=pin(path),base_manifest=snapshot.manifest_ref,closing_manifest=plan.manifest_ref,outputs=outputs,new_alias=plan.alias.decode(),expected_alias_sha256=sha256(plan.expected_alias).hexdigest(),canonical_predicates=predicates,attempt_count=len(attempts),opening_pending_count=len(pending),legacy_immutable=pin(L.LEGACY),successor_scope=a['successor_scope'],successor_opened=False,successor_requires_new_authorization=True,root_only_installation_required=True,automatic_promotions=0)
 snapshot.finish();s.finish();return write_owned(out+'plan.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--admission',required=True);p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.admission,a.version),indent=2))
