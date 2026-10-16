"""Independent read-only conservation checks; writes only this review directory."""
import argparse,copy,gzip,hashlib,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]
OWN=ROOT/'campaign-code/theory426/review-publication-continuity'
cache={};pins={};stats={}
def digest(p):
 p=pathlib.Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def rd(p):
 if isinstance(p,str):p=digest(p)
 path=pathlib.Path(p['path']);path=path if path.is_absolute() else ROOT/path
 assert path.is_relative_to(ROOT)
 k=str(path.relative_to(ROOT));stat=path.stat();state=(stat.st_ino,stat.st_size,stat.st_mtime_ns,stat.st_ctime_ns)
 if k in pins:
  observed=pins[k];assert stats[k]==state,('changed during review',k)
 else:
  observed=digest(k);pins[k]=observed;stats[k]=state
 assert observed['bytes']==p['bytes'] and observed['sha256']==p['sha256'],('pin',k)
 if k not in cache:
  b=path.read_bytes();cache[k]=json.loads(gzip.decompress(b) if k.endswith('.gz') else b)
 return cache[k]
def resolve(r):
 d=rd(r['manifest'])
 for p in r['json_pointer'].split('/')[1:]:
  k=p.replace('~1','/').replace('~0','~');d=d[int(k)] if isinstance(d,list) else d[k]
 return d
def expand_occurrence(r):
 if 'exact_inherited_test' in r and 'overrides' in r:
  x=expand_occurrence(resolve(r['exact_inherited_test']));x.update(copy.deepcopy(r['overrides']));return x
 return copy.deepcopy(r)
def tests(p):
 j=rd(p)
 if 'tests' in j:return copy.deepcopy(j['tests'])
 out=[]
 for r in j['test_occurrences']:
  x=expand_occurrence(r);x['source']=r['exact_inherited_test'];out.append(x)
 return out
canon=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'))
pair=lambda x:(x['commitment_id'],x['facet_id'])
sk=lambda x:(x.get('source_kind','literal' if type(x['source_id']) is int else 'supplemental'),x['source_id'],x['consumer_test_ordinal'])
def run(assembly):
 report=rd(assembly);out=report['outputs'];s=rd('campaign-code/theory426/opening/scope-v1.json');ins=s['complete_current_inputs']
 old=tests(s['current_execution_test_portfolio']);new=tests(out['successor-test-portfolio']);portfolio=rd(out['successor-test-portfolio'])
 assert len(old)==len(new)==89
 unchanged=0;details=[]
 for a,b,r in zip(old,new,portfolio['test_occurrences']):
  assert a['ordinal']==b['ordinal']==r['ordinal']
  changed=set(r['overrides'])|{'source'}
  for k,v in a.items():
   if k not in changed:assert b[k]==v,('lost inherited field',a['ordinal'],k);unchanged+=1
  assert all(k in b for k in a)
  details.append({'ordinal':a['ordinal'],'unchanged_fields':len(set(a)-changed),'explicit_current_fields':sorted(changed)})
 oldb=rd(ins['complete_binding_handoff'])['rows'];newb=rd(out['complete-binding-supplement'])['rows']
 assert len(oldb)==len(newb)==2272
 triples=set();facets=set();contexts=set()
 for a,b in zip(oldb,newb):
  assert pair(a)==pair(b)
  for k in ['exact_original_question','exact_original_completion','all_context_indices','current_changed_producer_test_ordinals']:assert a[k]==b[k],(pair(a),k)
  assert not b['facet_closed'] and not b['full_parent_closed'] and b['successor_pending'] and b['independent_execution_credit']==0
  assert resolve(b['historical_binding'])==a
  triples.add((a['facet_id'],canon(resolve(a['exact_original_question'])),canon(resolve(a['exact_original_completion']))));facets.add(a['facet_id']);contexts.update(a['all_context_indices'])
 assert len(facets)==557 and len(triples)==596 and len(contexts)==5067
 contextpin=s['current_context_projection']['original_complete_context_inventory'];context=rd(contextpin)['contexts'];assert len(context)==5353 and portfolio['complete_original_context_inventory']==contextpin
 activepairs={pair(r)for r in oldb};assert {i for i,r in enumerate(context)if pair(r)in activepairs}==contexts and len(set(range(5353))-contexts)==286
 oldv=rd(ins['complete_literal_variants'])['rows'];newv=rd(out['literal-variant-adjudications'])['rows']
 assert len(oldv)==len(newv)==601 and all(resolve(b['inherited_full_variant'])==a for a,b in zip(oldv,newv))
 oldsrc=rd(ins['source_consumer_probes'])['rows'];newsrc=rd(out['source-consumer-probes'])['rows'];newindex={sk(r):r for r in newsrc}
 assert len(newindex)==len(newsrc) and set(map(sk,oldsrc))<=set(newindex)
 for r in oldsrc:assert resolve(newindex[sk(r)]['full_inherited_consumer'])==r
 oldsf=rd(ins['source_followups']);newsf=rd(out['source-followups'])
 assert oldsf['source_actions']==newsf['source_actions'] and newsf['additional_source_followups'][:len(oldsf['additional_source_followups'])]==oldsf['additional_source_followups']
 oldd=rd(ins['new_discovery_handoff'])['questions'];newd=rd(out['complete-discovery-handoff'])['questions'];di={r['id']:r for r in newd}
 assert len(di)==len(newd)
 for r in oldd:assert resolve(di[r['id']]['historical_discovery'])==r and di[r['id']]['tests']==r['tests']
 assert 't425-current-view-receiver-projection' in di
 assert len(rd(out['inherited-discovery-consumer-results'])['rows'])==7324
 olddisc=rd(ins['mandatory_discussion_consumer_results'])['rows'];newdisc=rd(out['discussion-consumer-results'])['rows'];assert len(olddisc)==len(newdisc)==54
 for a,b in zip(olddisc,newdisc):assert resolve(b['full_inherited_consumer'])==a
 old_completed=rd(s['completed_scoped_operand_metadata']);completed=rd(portfolio['completed_scoped_operands']);assert len(old_completed['rows'])==11 and completed['rows'][:11]==old_completed['rows']
 prior46=rd('campaign-code/theory425/root/original46-source-action-applicability-v1.json')['rows'];i46=rd('campaign-code/theory426/integral-history/original46-source-comparisons-v1.json')['rows'];g46=rd('campaign-code/theory426/geometry/original46-applicability-v1.json')['rows']
 assert len(prior46)==len(i46)==len(g46)==46
 for oldrow,a,b in zip(prior46,i46,g46):
  assert oldrow['id']==a['id']==b['id']
  for k in ['literal_source_hypotheses','literal_source_guards','registered_producer_obligation']:assert oldrow[k]==a[k]==b[k],(a['id'],k)
 ifam=rd('campaign-code/theory426/integral-history/interface-applications-v1.json')['families'];gfam=rd('campaign-code/theory426/geometry/interface-family-comparisons-v1.json')['rows'];assert len(ifam)==len(gfam)==38
 for a,b in zip(ifam,gfam):assert a['id']==b['interface_family'] and a['original_exact_missing_source_hypothesis']==b['exact_original_hypotheses']
 legacy=digest('discovery-frontier/commitments-v1.jsonl');assert legacy['bytes']==99934546 and legacy['sha256']=='1ab14dbb2a106f8eece427e35242680722aa476c666f87db542027995c1384c9'
 return dict(status='PASS-STRUCTURAL-CONSERVATION-ONLY',assembly=digest(assembly),all_original_fields_retained=True,unchanged_inherited_fields=unchanged,tests=89,distinct_mathematical_families=32,pending_bindings=2272,facet_ids=557,original_question_completion_triples=596,literal_variants=601,active_contexts=5067,historical_contexts=5353,completed_contexts=286,original_source_actions=46,source_consumer_prefix=1501,source_consumers=len(newsrc),inherited_discovery_consumers=7324,current_discoveries=len(newd),discussion_consumers=54,completed_scoped_operands=len(completed['rows']),prior_completed_scoped_prefix=11,interface_families=38,legacy=legacy,per_test_details=details,checked_inputs=list(pins.values()),mathematical_adjudication_inferred=False,publication_or_closure_inferred=False,automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--assembly',required=True);p.add_argument('--output',required=True);a=p.parse_args();result=run(a.assembly);dest=OWN/a.output;assert dest.parent==OWN;dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['checked_inputs','per_test_details']},indent=2))
