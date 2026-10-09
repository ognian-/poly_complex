"""Root reviewed append-only data/context serializer; no automatic promotion."""
import json,gzip
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[3]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
    raw=(ROOT/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
def digest(v):return sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def write(p,v):
    with (ROOT/p).open('x') as f:json.dump(v,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
def reference(p,j,v):return dict(manifest=pin(p),json_pointer=j,canonical_sha256=digest(v),full_record_preserved=True)
def walk(v):
    if isinstance(v,dict):
        yield v
        for x in v.values():yield from walk(x)
    elif isinstance(v,list):
        for x in v:yield from walk(x)

def data(science_path):
    a=read('campaign-code/theory367/scope-design/assignment-view-v1.json');s=read('campaign-code/theory367/execution-scope-v1.json');science=read(science_path)
    if isinstance(science,dict):science=science['components']
    original={q['commitment_id']:q for q in s['questions']}
    byparent={cid:[]for cid in original}; parents={}
    packets=[('campaign-code/theory367/geometry/full-coverage-applications-v2.json','receiver_facet_applications','parents'),
       ('campaign-code/theory367/clock-object/full-coverage-v1.json','parent_facet_incidence_results','parents'),
       ('campaign-code/theory367/higher-history/full-receiver-incidence-attempts-v1.json','records',None),
       ('campaign-code/theory367/orthogonal/root-receiver-applications-v1.json','receiver_facet_applications','parents')]
    shadows='campaign-code/theory367/orthogonal/current-cross-author-reconstructions-v1.json'
    sr=read(shadows);shadow={(r['parent'],r['facet_id']):(i,r)for i,r in enumerate(sr['records'])}
    for path,key,pk in packets:
        d=read(path)
        for i,r in enumerate(d[key]):
            cid=r['parent'];fid=r['facet_id'];rp=path;j='/'+key+'/'+str(i)
            if (cid,fid)in shadow:
                ii,r=shadow[(cid,fid)];rp=shadows;j='/records/'+str(ii)
            byparent[cid].append(dict(facet_id=fid,root_reviewed_application=reference(rp,j,r),
              authority='root scoped receiver review; full written derivation and independent reconstruction separately pinned',
              old_draft_citation_admitted=False if rp==shadows else None,automatic_promotions=0))
        for i,r in enumerate(d.get(pk,[])if pk else []):parents[r.get('parent',r.get('commitment_id'))]=reference(path,'/'+pk+'/'+str(i),r)
    hp='campaign-code/theory367/higher-history/parent-attempts-v1.json'
    for i,r in enumerate(read(hp)['records']):parents[r['parent']]=reference(hp,'/records/'+str(i),r)
    rows=[]
    for cid,q in original.items():
        expected=set(a['parents'][cid]['current_operative_facet_ids']);got={r['facet_id']for r in byparent[cid]};assert got==expected,(cid,expected-got)
        rows.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],
          entire_original_parent=a['parents'][cid]['full_parent'],current_operational_status='partial; broader registered parent remains pending',
          actual_new_parent_pass=parents[cid],receiver_facet_applications=byparent[cid],
          remaining_full_question=q.get('remaining_full_question',q.get('current_parent_remaining_operand',q.get('next_action'))),
          original_registered_next_action=q['original_registered_next_action'],
          exact_missing_operand=q.get('current_parent_remaining_operand',q.get('exact_missing_operand',q.get('next_action'))),
          source_context_manifest='theory367-source-context-manifest-v1.json',
          root_evidence_review='theory367-main-integration.md',automatic_promotions=0,parent_closed=False,
          current_watch_record='theory367-current-watch-receipt-v1.json',current_watch_requirement='Actual postpublication watch required; retrospective first-origin forbidden'))
    context=dict(schema='Theory367ExactQuestionContext-v1',automatic_promotions=0,adjudicated_by='root',
       scopes=a['scopes'],whole_historical_scope=pin('campaign-code/theory367/execution-scope-v1.json'),
       counts=a['counts'],rows=rows,full_original_questions_and_all_guards_preserved=True,
       authority='Exact original questions plus scoped root receiver review references; no inferred native inputs')
    write('theory367-question-context-v1.json',context)
    adjudication=dict(schema='Theory367RootCommitmentAdjudication-v1',automatic_promotions=0,adjudicated_by='root',
       whole_scope=context['whole_historical_scope'],scopes=a['scopes'],rows=rows,counts=a['counts'],
       scientific_admissions=[dict(slug=c['slug'],title=c['title'],proof=pin(c['proof']),guards=c.get('guards',[]),debt=c['debt'],authority=c.get('metadata',{}).get('authority','root scoped written mathematics'),automatic_promotions=0)for c in science],
       fresh_reviews=[pin('campaign-code/theory367/review/math-geometry-root/advisory-packet-v2.json'),pin('campaign-code/theory367/review/math-higher-clock/advisory-packet-v2.json')],
       unavailable_draft_citations_verified=False,root_final_proof_reconstructions=pin(shadows),
       mathematical_boundary='Local proofs and exact bounded controls do not close original broader parents. Four finite native computations remain distinct from written geometry/analysis and newly written Milnor construction.',
       current_runtime_tests_and_watches_required_separately=True)
    write('theory367-commitment-adjudication-v1.json',adjudication)
    cards=[]
    for c in science:
        cards.append(dict(id='mechanism-t367-'+c['slug'],name=c['title'],text=c['title']+' '+str(c.get('metadata',{}).get('statement',''))+' '+str(c['debt']),
           input_sort='LiteralReceiverAndRetainedGuards367',output_sort='ScopedWrittenReceiverRecipe367',
           guards=c.get('guards',[]),falsifier=c['debt'],root_written_proof=pin(c['proof']),
           authority=c.get('metadata',{}).get('authority','root scoped written mathematics'),semantic_executable=False,native_input_inferred=False,automatic_promotions=0))
    write('theory367-mechanism-contracts-v1.json',dict(schema='Theory367WrittenMechanisms-v1',adjudicated_by='root',automatic_promotions=0,contracts=cards,
       authority_boundary='Reviewed written results and bounded research recipes; all four actual native ports require separately typed literal operands. Written contract retrieval is not execution.'))
    # Full selected-source receipts, with physical source pins and contained excerpts retained.
    docs=[]
    for folder in ('geometry','clock-object','higher-history','orthogonal'):
        for f in sorted((ROOT/'campaign-code/theory367'/folder).glob('*.json')):
            if ('source' in f.name or f.name.startswith('Milnor-'))and 'receipt'not in f.name:docs.append(str(f.relative_to(ROOT)))
    sourcepins={}
    for path in docs:
        for row in walk(read(path)):
            pairs=[(row.get('path'),row.get('sha256')),(row.get('source'),row.get('sha256')),
               (row.get('canonical_path'),row.get('sha256')),(row.get('physical_path'),row.get('source_sha256')),
               (row.get('selected_span'),row.get('selected_sha256'))]
            for pp,ss in pairs:
                if isinstance(pp,str)and isinstance(ss,str)and len(ss)==64 and (ROOT/pp).is_file():
                    p=Path(pp);canonical=str(p.relative_to(ROOT))if p.is_absolute()and p.is_relative_to(ROOT)else pp
                    actual=pin(canonical);assert actual['sha256']==ss,canonical
                    sourcepins[canonical]=actual
    write('theory367-source-context-manifest-v1.json',dict(schema='Theory367SelectedSourceContext-v1',adjudicated_by='root',automatic_promotions=0,
       parent_manifest=pin('theory366-source-context-manifest-v2.json'),mirrors_read_only=True,selected_source_documents=[pin(p)for p in docs],
       current_selected_source_entries=len(sourcepins),selected_sources=list(sourcepins.values()),
       source_paper_theorems_are_not_receiver_maps=True,root_receiver_review=pin('theory367-main-integration.md')))
    external=read('theory366-external-sourcecards-v2.json');new=external['cards'].copy()
    for ident,title,pp,url,guard in [
      ('2604.03062v1','Projective-space de Rham-Witt Raynaud decomposition','campaign-code/theory367/orthogonal/primary-2604.03062v1.html','https://arxiv.org/html/2604.03062v1','Example3.55 Raynaud degrees and F/V retained; actual Nygaard geometry additionally requires the specified complete algebraically closed nonarchimedean Qp residue carrier.'),
      ('OAI-Bogomolov-Pop-2026-09-23-Milnor','Actual Milnor symbol definition and valuation receiver','campaign-code/theory367/orthogonal/Milnor-source-30-88-v1.tex','../openai/math/preprints/The-Bogomolov-Pop-reconstruction-theorem-September-23-2026/build/local-theory.tex','Import definition and tame symbols only; Galois reconstruction, roots-of-unity and algebraically closed constant hypotheses are not transferred to F2(t0,t1,t2,t3).')]:
        new.append(dict(id='source-t367-'+ident,paper_id=ident,title=title,name=title,text=title+' '+guard,source=pin(pp),url=url,
           input_sort='SourceCard',executable=False,automatic_promotions=0,domain_guard=guard,authority='selected primary source foundation; receiver mathematics requires root local proof'))
    write('theory367-external-sourcecards-v1.json',dict(schema='Theory367ExternalSelectedSources-v1',adjudicated_by='root',activation_review_pending=False,
       automatic_promotions=0,mirrored_corpus_counts_changed=False,parent_inventory=pin('theory366-external-sourcecards-v2.json'),card_count=len(new),cards=new,
       selected_source_manifest='theory367-source-context-manifest-v1.json',new_native_rules=4,source_card_cast=False))
    print('PASS root context63/704, scientific admissions',len(science),'source pins',len(sourcepins),'written contracts',len(cards))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('science');data(p.parse_args().science)
