"""Root finalization after actual canonical installation and independent review."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_text())
def put(p,x):
 p=Path(p);assert not p.exists();p.write_text(json.dumps(x,indent=2)+'\n');return pin(p)
def main():
 canonical=D/'canonical-closure-install-v1.json';cc=json.loads(canonical.read_text());assert cc['status']=='INSTALLED-CANONICAL-CLOSURE-PASS';assert cc['canonical_closure']['status']=='PASS'
 review='campaign-code/theory431/review-publication/closure-review-v2.json';rv=read(review);assert rv['status']=='PASS' and rv['installed'] is True
 for alias,target in [('search-current.json','theory431-search-current-v1.json'),('search-manual.md','theory431-search-manual-v1.md')]:assert (R/alias).read_bytes()==(R/target).read_bytes()
 er='campaign-code/theory431/review-publication/effort-closure-v1.json';re=read(er)
 # Explicit reviewer increment is independently recorded, never inferred from waiting.
 units=re.get('substantive_units',re.get('substantive_effort_units'))
 assert isinstance(units,(int,float)) and units>=0
 e=read('campaign-code/theory431/root/effort-final-v1.json')
 e['rows'].extend([dict(role='Independent staged and actual closure review increment',substantive_units=units,protected_implementation_units=0,evidence=pin(er)),dict(role='Root final closure preparation, exact stage installation and finalization',substantive_units=3,protected_implementation_units=0,evidence=pin(canonical),accounting='Retrospective active attention estimate; waiting and future432 work excluded.')])
 e.update(previous_estimate=pin(D/'effort-final-v1.json'),total_substantive_units=sum(x['substantive_units'] for x in e['rows']),actual_effort_reconciled=True,final_reconciliation_pending=False,includes='Actual substantive431 work through canonical closure and independent installed-byte review.432 preparation and aggregate batch review are separately accounted.')
 e['fraction']=e['protected_implementation_units']/e['total_substantive_units'];assert e['fraction']>=.25
 effort=put(D/'effort-final-v2.json',e)
 paths=set(subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=R).decode().split('\0'))|set(subprocess.check_output(['git','diff','--name-only','-z'],cwd=R).decode().split('\0'))
 sizes=sorted([(R/p).stat().st_size,p] for p in paths if p and (R/p).is_file());assert all(n<100000000 for n,p in sizes)
 close=dict(schema='Theory431CampaignClosure-v1',status='CAMPAIGN-CLOSED-SIX-CAMPAIGN-GOAL-STILL-ACTIVE',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,canonical_closure=pin(canonical),independent_closure_review=pin('campaign-code/theory431/review-publication/closure-review-v1.json'),independent_installed_byte_review=pin(review),public_execution=pin(D/'public-execution-complete-v1.json'),protected_effort=effort,complete_unopened_successor=pin('planning/after-theory431/scope-v1.json'),legacy_immutable=pin('discovery-frontier/commitments-v1.jsonl'),current_scope_index=4,completed_campaigns=[428,429,430,431],authorized_campaigns=list(range(428,434)),goal_complete=False,remaining_authorized_campaigns=[432,433],remaining=['Commit and push431 closure; execute432–433 with complete continuity.','Independent aggregate428–433 review, complete unopened434 and final clean synchronized state.'],recurrent_lanes=dict(blind_four_clients='ran; original preclosure exposure and subsequent unchanged-dependency rebase retained explicitly',conditioned_four_clients='ran;0/15 broad hard gates closed',corpus='31 source application rows,27 canonical identities,28 executed rows representing25 distinct executed source identities;3 comparison-only rows earn0 protected credit',trajectory='Actual DGR flex-to-CM composition, useful one-call partials, exact hostiles and equal2-checker symbolic baseline; temporal and whole-lineage abstention; one family, no training or new native port',selective_Lean='evaluated; no new kernel-checked theorem claimed'),artifact_size_audit=dict(changed_files_checked=len(sizes),all_below_decimal100MB=True,largest=sorted(sizes,reverse=True)[:5]))
 cp=put(D/'campaign-close-v1.json',close)
 old=R/'research-frontier-current.json';hist=D/'preclosure-frontier-pointer-v1.json';assert not hist.exists();hist.write_bytes(old.read_bytes());f=json.loads(old.read_text());scope=pin('planning/after-theory431/scope-v1.json');manifest=read('discovery-frontier/commitments-current-v1.json')['manifest']
 f.update(status='Theory431 closed and published; complete Theory432 successor frozen unopened. Six-campaign goal remains active; commit/push then432 opening required.',last_published_campaign=431,active_campaign=None,active_campaign_status='unopened-successor',active_publication=pin('theory431-scoped-math-publication-v1.json'),last_published_closure=cp,current_execution_scope=None,commitment_scope=scope,complete_successor_scope=scope,scope=pin('next-campaign-after-theory431-v1.md'),current_manual=pin('theory431-search-manual-v1.md'),operational_search=pin('theory431-search-current-v1.json'),completed_campaigns_in_batch=[428,429,430,431],remaining_authorized_campaigns=[432,433],campaign_index=4,next_campaign=432,next_campaign_opened=False,frontier_manifest=pin('theory431-discovery-backlog-v1.json'),current_logical_commitment_manifest=manifest,goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=True,enclosing_goal_still_active=True,protected_effort=effort,historical_prior_pointer=pin(hist),validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope planning/after-theory431/scope-v1.json',complete_successor_freeze_pending=False)
 f['current_goal'].update(completed_campaigns=[428,429,430,431],campaign=None,campaign_index=4,goal_complete=False,scope='Same active authorized six-campaign goal.428–431 closed;432–433 and aggregate review remain.')
 old.write_text(json.dumps(f,indent=2)+'\n');print(json.dumps(dict(close=cp,effort=effort,fraction=e['fraction'],successor=scope),indent=2))
if __name__=='__main__':main()
