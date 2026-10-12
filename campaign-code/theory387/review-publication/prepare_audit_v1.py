"""Read-only independent evidence/conservation checks; no admission or publication."""
from pathlib import Path
import gzip,hashlib,json
R=Path(__file__).resolve().parents[3];B=R/'campaign-code/theory387';O=B/'review-publication'
def read(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,x):
 p=O/n;b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,('immutable audit',n)
 else:p.write_bytes(b)
def pair(r):return r['commitment_id'],r['facet_id']
allbindings=set();allactions=set();lanes=[];checked_pins=0
for lane,name in [('geometry','geometry'),('integral','integral-history'),('analytic','analytic')]:
 ap=B/f'continuity-prep/assignment-{name}-v1.json';a=read(ap)
 sp=B/f'review-{lane}/seal-v1.json';s=read(sp)
 for p in s['files']:
  actual=pin(p['path']);assert (actual['bytes'],actual['sha256'])==(p['bytes'],p['sha256']),p
  checked_pins+=1
 bp=B/f'review-{lane}/binding-reviews-v1.json.gz';d=read(bp);rows=d.get('bindings',d.get('rows'))
 expected=[pair(x)for x in a['original_binding_assignments']];actual=[pair(x)for x in rows]
 assert len(actual)==len(set(actual)) and set(actual)==set(expected)
 assert not allbindings.intersection(actual);allbindings.update(actual)
 for x in rows:
  if lane=='geometry':assert x['reviewed_mathematical_application'] and x['receiver_local_composition_test'] and x['literal_remaining_operand']
  elif lane=='integral':
   q=x['independent_review'];assert q['necessary_receiver_equation_and_actual_obstruction'] and q['literal_operand_compared'];assert q['historical_context_refs_unchanged'] and q['completed_scoped_inputs_remain_completed']
  else:assert x['reviewed_parent_local_pass'] and x['reviewed_family_statement'] and x['retained_residual']
 srp=B/f'review-{lane}'/('source-action-reviews-v1.json'if lane=='analytic'else'source-reviews-v1.json');d=read(srp);sr=d.get('source_actions',d.get('actions',d.get('rows')))
 ex={(x['inventory_ordinal'],x['commitment_id'])for x in a['original_literal_source_action_assignments']}
 ac={(x.get('ordinal',x.get('inventory_ordinal')),x['commitment_id'])for x in sr}
 assert ex==ac and len(sr)==len(ac) and not allactions.intersection(ac);allactions.update(ac)
 lanes.append(dict(lane=lane,bindings=len(rows),literal_source_actions=len(sr),assignment=pin(ap),reviewed_bindings=pin(bp),reviewed_sources=pin(srp),review_seal=pin(sp)))
assert len(allbindings)==2290 and len({f for _,f in allbindings})==556 and len({p for p,_ in allbindings})==63
assert len(allactions)==46 and {n for n,_ in allactions}==set(range(46))
qp=B/'review-analytic/binding-source-qualifications-v1.json';q=read(qp);qs=q['qualifications'];assert len(qs)==165 and q['counts']=={'source6':97,'source39':68}
assert len({(x['commitment_id'],x['facet_id'],x['retained_source_action_ordinal'])for x in qs})==165
for x in qs:
 assert x['original_qualification'] and x['independent_source_guard'] and x['reviewed_append_only'] and not x['whole_binding_closed'] and x['automatic_promotions']==0
oldp=R/'campaign-code/theory386/root/local-debt-lifecycle-v1.json';newp=B/'root/local-debt-lifecycle-v1.json';old,new=read(oldp),read(newp)
assert len(old['completed_bindings'])==94 and new['completed_bindings']==old['completed_bindings']
assert new['new_exact_local_discharges']==0 and new['new_completed_scoped_clauses']==63 and new['all_broad_original_parents_pending']
put('local-binding-closure-review-v1.json',dict(schema='Theory387IndependentLocalBindingClosureReview-v1',recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',bindings=[],new_producers=[],record_ids=[],new_whole_binding_closures=0,broad_parent_closures=0,old_completed_inputs=94,total_completed_inputs=94,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,completed_prefix_exactly_preserved=True,previous_lifecycle=pin(oldp),reviewed_lifecycle=pin(newp),basis='All 63 new clauses are bounded producer/obstruction inputs. Their broader marked receiver completion tests remain pending; none is an exact whole-binding discharge.',automatic_promotions=0))
put('preparatory-review-v1.json',dict(schema='Theory387IndependentPreparatoryPublicationReview-v1',status='PREPARATORY-CONSERVATION-PASS-PUBLICATION-PENDING',lanes=lanes,review_seal_file_pins_verified=checked_pins,bindings=2290,facets=556,parents=63,literal_source_actions=46,additive_analytic_qualifications=165,qualifications=pin(qp),completed_inputs_exactly_preserved=94,new_whole_binding_closures=0,corrections_requested=['Clarify critical-log versus power entropy families and historical all-Lp logarithmic input.','Treat new CM11 rank25 curves as completed input in the earlier rank15 residual.'],publication_review_complete=False,automatic_promotions=0))
print(json.dumps(dict(status='PREPARATORY-PASS',bindings=2290,source_actions=46,qualifications=165,sealed_file_pins=checked_pins,completed_prefix=94)))
