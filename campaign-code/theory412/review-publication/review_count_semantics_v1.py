"""Read-only independent occurrence and source-consumer count reconstruction."""
from pathlib import Path
from hashlib import sha256
import sys,json,gzip
R=Path(__file__).resolve().parents[3];C='campaign-code/theory412/';D=R/C/'review-publication';sys.path[:0]=[str(R/C/'publication-prep'),str(R/C/'publication-engineering')]
from compact_questions_v1 import context_inventory
from derive_context_counts_v1 import derive_counts
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
qp=C+'root/count-semantics-qualification-v1.json';q=read(qp);scope=read(C+'root/execution-scope-v1.json');cov=read(q['coverage']['path']);life=read(q['local_debt_lifecycle']['path']);opening=read(q['opening_operative_view']['path']);hist=context_inventory(scope)
actual=derive_counts(hist,cov,opening,None,life);assert actual==q['derived_counts'],'actual context counts';assert q['coverage']==q['qualified_coverage']and q['header_correction_required']is False,'coverage equality'
sp=q['source_consumer_count_semantics']['actual_current_view'];assert pin(sp['path'])==sp
src=read(sp['path']);rows=src['rows'];oldref=read(C+'opening-continuity/inventory-v1.json')['complete_inputs']['source_consumer_probes'];old=read(oldref['path'])['rows'];key=lambda r:(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
assert len(rows)==len({key(r)for r in rows})==599 and len(old)==539
assert [key(r)for r in rows[:539]]==[key(r)for r in old],'ordered inherited identity prefix'
for i,r in enumerate(rows[:539]):
 ref=r['full_inherited_source_consumer'];assert ref['manifest']==oldref and ref['json_pointer']=='/rows/'+str(i)and ref['full_record_preserved']is True
 assert r['original_source_predicate_closed']is False and r['independent_execution_credit']==0
assert len({key(r)for r in rows}-{key(r)for r in old})==60
pub=read('theory412-source-context-manifest-v1.json');assert pub['source_consumer_pairs']==599 and pub['literal_source_actions']==46 and pub['inherited_supplemental_prefix']==86 and pub['additional_source_followups']==89 and len(pub['new_supplemental_sources'])==3
exact=read(read(C+'opening-continuity/inventory-v1.json')['complete_inputs']['complete_context_inventory']['path'])['contexts'];assert hist['contexts']==exact,'full actual context reconstruction differs'
out=dict(schema='Theory412IndependentCountSemanticsReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,qualification=pin(qp),derivation_implementation=pin(C+'publication-engineering/derive_context_counts_v1.py'),root_qualifier_implementation=pin(C+'root/qualify_counts_v1.py'),derived_counts=actual,coverage_rows_unchanged=True,current_source_view=sp,inherited_source_view=oldref,inherited_source_consumer_pairs=539,new_source_consumer_pairs=60,current_source_consumer_pairs=599,ordered_inherited_identity_prefix_preserved=True,all539_full_original_consumer_refs_preserved=True,published_source_context=pin('theory412-source-context-manifest-v1.json'),published_source_context_count=599,source_identities=dict(literal=46,inherited_supplemental=86,new_supplemental=3,total=135),new_source_ids=pub['new_supplemental_sources'],qualification_scope='599 and539 count source-consumer triples, not papers or independent experiments. Existing539 current rows retain ordered identities and exact full historical references; updated mathematics is a current view, not a claim that row bytes equal the old rows. Every original source predicate remains open unless separately proved. No authority or coverage rows changed by this review.',preliminary_reviewer_shape_correction='The source manifest stores new_supplemental_sources as the exact three-ID list, not an integer count; the reviewer compares its length and preserves its IDs.')
(D/'count-semantics-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS exact context counts and599=539+60source-consumer pairs;135source identities')
