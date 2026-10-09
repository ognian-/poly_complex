"""Root activation with complete inherited expected-pin union, before live calls."""
import json
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[3]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,v):
    with (ROOT/p).open('x')as f:json.dump(v,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
def main():
    previous=read('theory366-search-revision-dependencies.json');pins={r['path']:r for r in previous['pins']+previous['parent_manifests']}
    def add(p):
        r=pin(p)
        if p in pins:assert pins[p]['sha256']==r['sha256'],p
        pins[p]=r
    for p in ('theory366-search-revision-dependencies.json','apoly/theory366_live_search_current.py','theory365-search-revision-dependencies.json','apoly/theory365_live_search_current.py','theory365-runtime-dependencies.json','apoly/theory365_services.py','theory367-runtime-dependencies-v2.json','apoly/theory367_services.py',
      'apoly/theory367_ports.py','apoly/theory367_interfaces.py','apoly/theory367_source.py','apoly/theory367_search_extension.py','apoly/theory367_search.py','theory367-reviewed-author-port-contract-v1.json','theory367-operational-contract-v2.json',
      'theory367-question-context-v1.json','theory367-commitment-adjudication-v1.json','theory367-source-context-manifest-v1.json','theory367-external-sourcecards-v1.json','theory367-mechanism-contracts-v1.json','theory367-metadata-family-map-v1.json','theory367-main-integration.md','theory367-scientific-admissions-v1.json','theory367-publication.json','theory367-publication-spec.json','halo-deltas/theory367/manifest.json'):add(p)
    for r in read('theory367-runtime-dependencies-v2.json')['pins']:add(r['path'])
    for r in read('theory367-source-context-manifest-v1.json')['selected_sources']:add(r['path'])
    # Current append-only data parents and all physical deltas are explicitly authorized.
    for p in (ROOT/'atlas-deltas/theory367').rglob('*'):
        if p.is_file():add(str(p.relative_to(ROOT)))
    for p in ('theory367-coordinate-delta.json','theory367-coordinate-delta.jsonl'):add(p)
    for c in read('theory367-scientific-admissions-v1.json')['components']:
        add(c['proof'])
        for r in c['evidence']:add(r['path'])
    for p in ('campaign-code/theory367/review/math-geometry-root/advisory-packet-v2.json','campaign-code/theory367/review/math-higher-clock/advisory-packet-v2.json','campaign-code/theory367/review/runtime-fresh/advisory-packet-v1.json','campaign-code/theory367/review/runtime-fresh/family-seal-candidate-probe-v2.json','campaign-code/theory367/root/family-memory-seal-adoption-v2.json','campaign-code/theory367/orthogonal/projective-higher-Nygaard-naturality-refinement-v2.md','campaign-code/theory367/orthogonal/root-receiver-applications-v1.json','campaign-code/theory367/orthogonal/current-cross-author-reconstructions-v1.json'):add(p)
    manifest=dict(schema='Theory367SearchRevisionDependencies-v1',automatic_promotions=0,root_review_accepted=True,finite_arithmetic_only=True,
       native_rules=427,native_interfaces=439,new_native_rules=4,new_native_interfaces=4,
       literal_ports=read('theory367-runtime-dependencies-v2.json')['literal_ports'],
       pins=list(pins.values()),parent_manifests=[pin('theory366-search-revision-dependencies.json'),pin('theory365-search-revision-dependencies.json')],
       runtime_dependency=pin('theory367-runtime-dependencies-v2.json'),reviewed_unactivated_backend=pin('apoly/theory367_live_search_current.py'),
       current=read('theory367-publication.json')['current'],full_original_question_count=63,current_scientific_admissions=32,
       source_card_cast=False,root_review_evidence=[pin('theory367-main-integration.md'),pin('campaign-code/theory367/review/runtime-fresh/advisory-packet-v1.json')],
       authority_boundary='Full initial expected SHA authorization; trusted local Linux metadata reuse/fail-stop; complete raw scored metadata arm before exact reviewed display cap; no native input inferred from written source or recipe.')
    ep='theory367-search-revision-dependencies.json';write(ep,manifest)
    backend=ROOT/'apoly/theory367_live_search_current.py';text=backend.read_text();assert text.count("\nEXTENSION_SHA='PENDING'\n")==1
    backend.write_text(text.replace("\nEXTENSION_SHA='PENDING'\n","\nEXTENSION_SHA='"+pin(ep)['sha256']+"'\n",1))
    cfg=read('theory366-search-current-v2.json');cfg.update(schema='Theory367CurrentSearch-v1',backend='theory367_live_search_current',entrypoint='apoly/theory367_search.py',data=manifest['current'],
       current_root_adjudication='theory367-commitment-adjudication-v1.json',retained_question_context='theory367-question-context-v1.json',source_context_manifest='theory367-source-context-manifest-v1.json',
       status='Actual root-reviewed Theory367 backend/data. Actual operator, current watch and seal results are separate required closure evidence.',
       immutable_configuration='theory367-search-current-v1.json',immutable_manual='theory367-search-manual-v1.md')
    cfg['runtime_revision']=dict(path=ep,sha256=pin(ep)['sha256'],native_rules=427,native_interfaces=439,inherited_native_rules=423,inherited_native_interfaces=435,new_native_rules=4,new_native_interfaces=4,
       inherited_rules_unchanged=True,operational_contract='theory367-operational-contract-v2.json',authority=manifest['authority_boundary'])
    cfg['reviewed_written_mechanism_branch']=dict(manifest='theory367-mechanism-contracts-v1.json',contracts=32,semantic_executable=False,automatic_promotions=0,native_input_inferred=False,result_arm='reviewed_portable_native_contracts',backend_method='Source.query')
    cfg['reviewed_external_source_branch']=dict(manifest='theory367-external-sourcecards-v1.json',cards=15,authority='Selected guarded primary foundations; no native inputs',mirrored_corpus_counts_changed=False)
    cfg['reviewed_metadata_family_branch']=dict(manifest='theory367-metadata-family-map-v1.json',result_arm='reviewed_metadata_families',complete_eligible_metadata_pool=True,preserve_top1=True,family_equivalence_is_mathematical=False,automatic_promotions=0,native_checker_calls=0)
    cfg['explicit_literal_finite_ports']=manifest['literal_ports']
    # Registry is data, not an atlas publication metadata field.
    cfg['data']={k:cfg['data'][k]for k in ('atlas','grammar','coordinates','registry')}
    write('theory367-search-current-v1.json',cfg)
    (ROOT/'search-current.json').write_bytes((ROOT/'theory367-search-current-v1.json').read_bytes())
    (ROOT/'search-manual.md').write_bytes((ROOT/'theory367-search-manual-v1.md').read_bytes())
    ready=dict(schema='Theory367RootCurrentSearchReady-v1',adjudicated_by='root',automatic_promotions=0,actual_CURRENT367_ready=True,
       current_backend=cfg['backend'],authority='Root authorization of actual installed current code/data and initial seal; execution receipts must demonstrate results separately.',
       first_live_initialization_tested=False,pins=[pin(p)for p in ('theory367-search-current-v1.json','theory367-search-manual-v1.md','apoly/theory367_live_search_current.py',ep,'theory367-publication.json','campaign-code/theory367/root/current_watch_v1.py')])
    write('theory367-current-ready-v1.json',ready)
    print('PASS actual367 code/data activated',len(pins),'expected pins; first live verification remains required')
if __name__=='__main__':main()
