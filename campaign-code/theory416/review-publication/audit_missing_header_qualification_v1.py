"""Independent administrative review of explicit missing count-header qualification."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import importlib.util,json,gzip,sys
sys.dont_write_bytecode=True
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file())
D='campaign-code/theory416/'
O=D+'review-publication/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,d,compress=False):
 b=(json.dumps(d,sort_keys=True,indent=None if compress else 2,separators=(',',':')if compress else None)+'\n').encode()
 if compress:b=gzip.compress(b,mtime=0)
 t=R/p;assert not t.exists();t.write_bytes(b);return pin(p)
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,R/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
before=D+'publication-engineering/finish_campaign_v6.py';after=O+'finish_campaign_v7.py'
a=(R/before).read_text();b=(R/after).read_text();old="old_header={k:coverage[k]for k in ('active_contexts','completed_input_contexts')}";new="old_header={k:coverage.get(k)for k in ('active_contexts','completed_input_contexts')}"
assert a.count(old)==1 and a.replace(old,new)==b
f=module('reviewed_finish_header',after)
s=read(D+'root/execution-scope-v1.json');history=f.context_inventory(s);opening=read(s['operative_binding_view']['path'])
coverage_path=D+'root/complete-receiver-coverage-v1.json.gz';coverage=read(coverage_path)
life_path=D+'root/local-debt-lifecycle-v1.json';lifecycle=read(life_path)
assert 'active_contexts' not in coverage and 'completed_input_contexts' not in coverage
c=f.derive_counts(history,coverage,opening,None,lifecycle)
corrected=dict(active_contexts=c['opening_investigated_contexts'],completed_input_contexts=c['inherited_completed_contexts'])
qualified=dict(coverage)
qualified.update(corrected)
qualified.update(root_adoption_required=False,original_coverage=pin(coverage_path),count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=c['inherited_completed_contexts'],newly_completed_contexts=c['new_completed_contexts'],opening_investigation_bindings=c['opening_investigated_bindings'],opening_investigation_contexts=c['opening_investigated_contexts'],completed_local_bindings=c['successor_completed_bindings'],successor_completed_contexts=c['successor_completed_contexts'],successor_pending_bindings=c['successor_pending_bindings'],successor_pending_contexts=c['successor_active_contexts'])
qualified_pin=write(O+'qualified-coverage-proposal-v1.json.gz',qualified,True)
mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
q=dict(schema='Theory416CoverageCountSemanticsQualification-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,coverage=pin(coverage_path),qualified_coverage=qualified_pin,original_investigation_header=dict(active_contexts=None,completed_input_contexts=None),qualified_investigation_header=corrected,header_correction_required=True,**{k:c[v]for k,v in mapping.items()})
# q is a clearly labeled in-memory fixture of a future root admission. No root
# qualification is written or authority inferred from this pure function call.
tests=[]
def call(q0=q,c0=coverage,z0=qualified):return f.qualified_coverage_counts(q0,c0,z0,history,opening,lifecycle,None)
assert call()==c;tests.append(dict(name='actual root rows with explicitly synthetic root count-qualification metadata',accepted=True))
def rejects(name,mutate):
 qq,cc,zz=deepcopy(q),deepcopy(coverage),deepcopy(qualified);mutate(qq,cc,zz)
 try:call(qq,cc,zz)
 except (ValueError,AssertionError,KeyError,TypeError)as e:tests.append(dict(name=name,rejected=True,reason=str(e)))
 else:raise AssertionError(name)
for name,mutate in [
 ('hide missing header correction',lambda q,c,z:q.update(header_correction_required=False)),
 ('replace 283 contexts with155bindings',lambda q,c,z:q.update(completed_contexts=155)),
 ('invent old header5070',lambda q,c,z:q['original_investigation_header'].update(active_contexts=5070)),
 ('wrong corrected header2275',lambda q,c,z:q['qualified_investigation_header'].update(active_contexts=2275)),
 ('drop a mathematical row',lambda q,c,z:z['rows'].pop()),
 ('alter mathematical row',lambda q,c,z:z['rows'][0].update(hostile_extra=True)),
 ('omit qualified authority',lambda q,c,z:z.update(root_adjudicated=False)),
 ('omit root qualification authority',lambda q,c,z:q.update(root_adjudicated=False)),
 ('pretend original and qualified paths match',lambda q,c,z:q.update(qualified_coverage=q['coverage'])),
 ('add unannounced qualified metadata',lambda q,c,z:z.update(hostile_extra=True)),
 ('boolean promotion counter',lambda q,c,z:q.update(automatic_promotions=False)),
]:rejects(name,mutate)
assert f.APPLY is False and f.PLANNED=={}
result=dict(schema='Theory416IndependentMissingCoverageHeaderReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,independent_of_primary=True,original_helper=pin(before),candidate_helper=pin(after),exact_single_replacement=dict(before=old,after=new),actual_coverage=pin(coverage_path),actual_lifecycle=pin(life_path),opening=s['operative_binding_view'],historical_inventory=s['complete_inputs']['historical_contexts'],actual_missing_original_headers=q['original_investigation_header'],qualified_coverage_proposal=qualified_pin,qualified_rows_equal_original=True,corrected_header=corrected,derived_counts=c,positive_checks=1,hostile_checks=len(tests)-1,tests=tests,fixture_authority='The root authority fields in the in-memory q fixture test the installed guard. No root count qualification was written or adopted by this review. Qualified rows inherit existing root authority; the new metadata remains a proposal until root adopts it.',proposed_root_qualification_fields=q,substantive_research_effort=0,protected_paper_to_execution_effort=0,full_publication_or_official_checker_executed=False)
print(json.dumps(write(O+'missing-header-qualification-review-v1.json',result)))
