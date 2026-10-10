#!/usr/bin/env python3
"""Inactive, explicitly gated append-only Theory368 record serializer.

Adapted from campaign-code/theory367/root/publish.py. This is an engineering
serializer, never a theorem checker or automatic promoter. The default mode
performs read-only static checks. A full data-only dry run constructs bytes in
memory. Only root's explicit --apply with an exact --adjudication binding may
install global artifacts. This file never changes a default, corpus, ledger,
frontier pointer, benchmark record, roadmap or Git state, and never imports a
live Source/search owner or a native constructor.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CHILD = 'campaign-code/theory368/postchange/'
PREFIX = 'publication-draft-publisher-'
COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
DEFAULT_SPEC = CHILD + PREFIX + 'spec-v2.json'


def canonical(v): return json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
def digest(v): return hashlib.sha256(canonical(v).encode()).hexdigest()
def json_data(v): return (json.dumps(v, indent=2, sort_keys=True, ensure_ascii=True) + '\n').encode()
def read(p): return json.loads((ROOT / p).read_text())
def sha_file(p):
    h = hashlib.sha256()
    with (ROOT / p).open('rb') as f:
        for b in iter(lambda:f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def pin(p): return {'path':p, 'bytes':(ROOT / p).stat().st_size, 'sha256':sha_file(p)}
def unique(xs):
    seen, out = set(), []
    for x in xs:
        k = canonical(x)
        if k not in seen: seen.add(k); out.append(x)
    return out
def walk(v):
    if isinstance(v,dict):
        yield v
        for x in v.values(): yield from walk(x)
    elif isinstance(v,list):
        for x in v: yield from walk(x)


def validate_inputs(spec, adjudication):
    if not adjudication:
        raise ValueError('An explicit --adjudication argument is required; no root decision is inferred or created.')
    expected = spec['required_root_scientific_adjudication']
    if pin(adjudication) != expected:
        raise ValueError('The root adjudication differs from the frozen specification pin.')
    adj = read(adjudication)
    assert adj['schema'] == spec['required_root_scientific_schema'] == 'Theory368RootScientificAdjudication-v2'
    assert adj['adjudicated_by'] == 'root' and adj['automatic_promotions'] == 0
    assert adj['mathematical_admission_completed'] is True
    assert adj['main_review'] == spec['main_review'] == pin(spec['main_review']['path'])
    science = [c for c in spec['components'] if not c['slug'].startswith('question-')]
    questions = [c for c in spec['components'] if c['slug'].startswith('question-')]
    assert science == adj['components'] and len(science) == 44 and len(questions) == 63
    assert len({c['slug'] for c in spec['components']}) == 107
    assert spec['automatic_promotions'] == 0 and spec['campaign'] == 368
    assert all(c['adjudicated_by'] == 'root' and c['automatic_promotions'] == 0 for c in science)
    assert all(c['metadata']['authority_class'] == 'pending-research-question' and not c['metadata']['semantic_executable'] for c in questions)
    assert all(c['metadata']['full_original_parent_closed'] is False for c in questions)
    by_slug = {c['slug']:c for c in spec['components']}
    assert len(spec['schemas']) == 44 and len(spec['coordinates']) == 20 and len(spec['links']) == 26
    for s in spec['schemas']:
        c = by_slug[s['component_slug']]
        assert s['proof'] == c['proof'] and s['executor'] is None and not s['semantic_executable']
        assert all(g in s['guards'] for g in c['guards'])
    strong = by_slug['enriched-angular-and-compressed-form-receiver']
    strong_guards = [g for g in strong['guards'] if 'equal-theta1' in g]
    assert strong_guards
    for cid in strong['original_question_ids']:
        assert all(g in by_slug['question-'+cid]['guards'] for g in strong_guards)
    for l in spec['links']: assert l['source'] in by_slug and l['target'] in by_slug
    for c in spec['coordinates']:
        shape=[len(c['values'])]
        if c['values'] and isinstance(c['values'][0],list):
            shape.append(len(c['values'][0])); assert all(len(r)==shape[1] for r in c['values'])
        assert [len(a['labels']) for a in c['axes']] == shape
        assert c['proof'] == by_slug[c['component_slug']]['proof']
    owned = {c['slug'] for c in science}
    all_work = [slug for w in spec['works'] for slug in w['component_slugs']]
    assert len(all_work) == len(set(all_work)) == 107 and set(all_work)==set(by_slug)
    assert 20 <= len(spec['works']) <= 25 and spec['first_work']==41872
    math_works=[w for w in spec['works'] if any(s in owned for s in w['component_slugs'])]
    contact_set={'contact-normalized-nilpotent-loop-connection','actual-contact-nilmanifold-gamma-heat-exact-gap','same-nilmanifold-volume-periods-different-gamma-gap','actual-contact-ricci-gamma-spectral-trajectory'}
    assert sum(bool(contact_set.intersection(w['component_slugs'])) for w in math_works)==1

    validated={}
    def validate_pin(p):
        key=(p['path'],p['sha256'])
        if key not in validated:
            actual=pin(p['path'])
            assert actual['sha256']==p['sha256'],p['path']
            if 'bytes' in p: assert actual['bytes']==p['bytes'],p['path']
            validated[key]=actual
    for row in walk(spec):
        if isinstance(row.get('path'),str) and isinstance(row.get('sha256'),str) and len(row['sha256'])==64:
            validate_pin(row)
    for destination, source in spec['artifact_copies'].items():
        assert destination in ['theory368-question-context-v1.json','theory368-source-context-manifest-v1.json','theory368-external-sourcecards-v1.json','theory368-mechanism-contracts-v1.json']
        validate_pin(source)
        for row in walk(read(source['path'])):
            if isinstance(row.get('path'),str) and isinstance(row.get('sha256'),str) and len(row['sha256'])==64:
                validate_pin(row)
    for c in spec['components']:
        assert isinstance(c['proof'],str)
        assert (ROOT/c['proof']).is_file() or c['proof'] in spec['artifact_copies']
    context=read(spec['artifact_copies']['theory368-question-context-v1.json']['path'])
    assert context['counts']['parents']==63 and context['counts']['inherited_operative_contexts']==804
    assert context['counts']['new_facet_parent_bindings']==183 and context['counts']['total_contexts']==987
    originals={q['commitment_id']:q for q in read(context['whole_historical_scope']['path'])['questions']}
    for row in context['rows']:
        original=originals[row['commitment_id']]
        assert row['question']==original['question'] and row['completion_test']==original['completion_test']
    source=read(spec['artifact_copies']['theory368-external-sourcecards-v1.json']['path'])
    old_source=read(source['parent_inventory']['path'])
    assert len(source['cards'])==35 and source['cards'][:15]==old_source['cards']
    source_context=read(spec['artifact_copies']['theory368-source-context-manifest-v1.json']['path'])
    assert source_context['fresh_primary_count']==len(source_context['fresh_primaries'])==17
    assert len({(r['primary']['path'],r['primary']['sha256']) for r in source_context['fresh_primaries']})==17
    mechanism=read(spec['artifact_copies']['theory368-mechanism-contracts-v1.json']['path'])
    old_mechanism=read(mechanism['parent_inventory']['path'])
    assert len(mechanism['contracts'])==76 and mechanism['contracts'][:32]==old_mechanism['contracts']
    assert all(c['semantic_executable'] is False and c.get('executor') is None and c['native_input_inferred'] is False for c in mechanism['contracts'][32:])
    schema_map={s['component_slug']:s for s in spec['schemas']}
    for c in mechanism['contracts'][32:]:
        assert all(g in c['guards'] for g in schema_map[c['component_slug']]['guards'])
    baseline=read(spec['baseline']['path'])
    for key in ['atlas','grammar','coordinates','current_configuration','registry']:
        validate_pin(baseline[key])
    parent_counts={k:read(baseline['atlas']['path'])['collections'][k]['target_length'] for k in COLS}
    return {'status':'PASS-static-data-only','science':44,'questions':63,'schemas':44,'links':26,'coordinates':20,'contexts':987,'source_cards':35,'written_contracts':76,'new_native_ports':0,'preserved_native_rules':427,'preserved_native_interfaces':439,'evidence_pins_checked':len(validated),'work_records':len(spec['works']),'first_work':41872,'last_work':41872+len(spec['works'])-1,'parent_counts':parent_counts,'planned_new_counts':{'nodes':128,'edges':240,'higher_cells':0,'proof_routes':107,'residual_signatures':107},'authoritative_publication':False,'global_writes':0,'Source_owner_instances':0,'native_constructor_calls':0}


def materialize_atlas(latest):
    # Pure digest-checked file readers only, imported lazily after static checks.
    # federated_atlas has no live search Source or native constructor imports.
    sys.path.insert(0,str(ROOT/'apoly'))
    from federated_atlas import manifest_chain,base_objects,delta_objects
    chain,base=manifest_chain(ROOT,latest)
    out={k:v for k,v in chain[-1]['data']['top_level_overlay'].items() if k not in COLS}
    for collection in COLS:
        rows=[payload for _offset,_length,payload in base_objects(base,collection)]
        for item in chain:
            segment=item['data']['deltas'][collection]
            if sha_file(segment['path'])!=segment['file_sha256']: raise ValueError('atlas delta digest')
            for _offset,_length,ordinal,payload in delta_objects(ROOT/segment['path'],collection):
                if ordinal!=len(rows): raise ValueError('atlas delta ordinal')
                rows.append(payload)
        out[collection]=rows
    if digest(out)!=chain[-1]['data']['target_semantic_digest']: raise ValueError('atlas parent semantic digest')
    return out


def reconstruct_grammar(path):
    # Same canonical digest semantics as theory111_closure; no native imports.
    m=read(path)
    if 'parent_manifest' in m:
        assert sha_file(m['parent_manifest'])==m['parent_manifest_sha256']
        rows=reconstruct_grammar(m['parent_manifest'])
        assert digest(rows)==m['parent_target_digest']
    else:
        p=read(m['parent']); assert digest(p)==m['parent_digest']; rows=list(p['productions'])
    assert len(rows)==m['parent_length'] and sha_file(m['delta_path'])==m['delta_sha256']
    for line in (ROOT/m['delta_path']).read_text().splitlines():
        r=json.loads(line); assert r['ordinal']==len(rows); rows.append(r['payload'])
    assert len(rows)==m['target_length'] and digest(rows)==m['target_digest']
    return rows


def build_plan(spec,spec_path,adjudication):
    """Build every canonical artifact in memory; no filesystem mutation."""
    report=validate_inputs(spec,adjudication)
    baseline=read(spec['baseline']['path'])
    parent={k:baseline[k]['path'] for k in ['atlas','grammar','coordinates']}
    parent['registry']=baseline['registry']['path']
    current={**parent,'atlas':'atlas-deltas/theory368/atlas/manifest.json','grammar':'atlas-deltas/theory368/grammar-manifest.json','coordinates':'theory368-coordinate-delta.json'}
    old=materialize_atlas(parent['atlas']); grammar_old=reconstruct_grammar(parent['grammar'])
    out={}; new={k:[] for k in COLS}; guards=spec['guards']; review=spec['main_review']['path']
    final_spec=copy.deepcopy(spec)
    final_spec.update(schema='Theory368RootPublicationSpec-v1',inactive=False,adjudicated_by='root',requires_root_adoption=False,root_execution_adjudication=pin(adjudication),inactive_proposal=pin(spec_path))
    for destination, source in spec['artifact_copies'].items():
        payload=read(source['path'])
        payload.update(adjudicated_by='root',authoritative=True,root_publication_adoption=pin(adjudication),inactive_proposal=source,automatic_promotions=0)
        if 'activation_review_pending' in payload: payload['activation_review_pending']=False
        if 'requires_root_publication_adoption' in payload: payload['requires_root_publication_adoption']=False
        out[destination]=json_data(payload)
    # Freeze original question evidence before the supplement replaces the
    # canonical current context. This alias is part of the unpublished plan.
    context_path='theory368-question-context-v1.json'
    primary_context='theory368-question-context-v1-primary.json'
    assert primary_context not in out
    out[primary_context]=out[context_path]
    question_components=[c for c in final_spec['components'] if c['slug'].startswith('question-')]
    assert len(question_components)==63
    for c in question_components:
        assert c['proof']==context_path
        c['proof']=primary_context
    def evidence(p):
        if p in out: return {'path':p,'sha256':hashlib.sha256(out[p]).hexdigest()}
        return {'path':p,'sha256':sha_file(p)}
    for c in final_spec['components']:
        if c['slug'].startswith('question-'):
            c['adjudicated_by']='root'
            c['metadata']['context_adoption_authority']='Root adopts the exact question/context publication; the broader research question remains pending.'
    out['theory368-publication-spec.json']=json_data(final_spec)

    def node(slug,proof,title,metadata=None):
        rid='t368-'+slug
        row={'id':rid,'name':title,'rank':1,'lineage':'theory368','carrier':proof,'evidence':evidence(proof),'status':'root-adjudicated scoped written record','semantic_executable':False,'automatic_promotions':0}
        row.update(metadata or {}); new['nodes'].append(row); return rid
    center=node('theory',review,spec['title'])
    old_ids={r['id'] for r in old['nodes']}
    for c in final_spec['components']:
        assert c['adjudicated_by']=='root' and c['automatic_promotions']==0
        rid=node(c['slug'],c['proof'],c['title'],c.get('metadata'))
        new['edges'].append({'id':'t368-e-'+c['slug'],'source':rid,'target':center,'kind':c.get('relation_kind','reviewed-receiver-construction'),'evidence':evidence(c['proof']),'guards':unique(guards+c.get('guards',[])),'automatic_promotions':0})
        predecessor='t367-'+c['parent_slug']
        if predecessor not in old_ids: raise ValueError('Missing exact parent question node: '+predecessor)
        new['edges'].append({'id':'t368-e-parent-'+c['slug'],'source':predecessor,'target':rid,'kind':'scoped-frontier-continuation','evidence':evidence(review),'guards':unique(guards+c.get('guards',[])),'automatic_promotions':0})
        new['proof_routes'].append({'id':'T368-ROUTE-'+c['slug'],'carrier':c['proof'],'evidence':evidence(c['proof']),'alternate_routes_retained':True,'additional_evidence':c.get('additional_evidence',[]),'main_review':evidence(review),'automatic_promotions':0})
        new['residual_signatures'].append({'id':'T368-RESIDUAL-'+c['slug'],'carrier':rid,'observer':'actual receiver remaining obligation','kernel':c['debt'],'status':'open','guards':unique(guards+c.get('guards',[])),'original_question_contexts':c.get('metadata',{}).get('full_original_question_contexts',c.get('metadata',{}).get('context_ref')),'automatic_promotions':0})
    for l in spec['links']:
        new['edges'].append({'id':'t368-e-cross-'+l['source']+'-'+l['target'],'source':'t368-'+l['source'],'target':'t368-'+l['target'],'kind':l['authority_kind'],'description':l['meaning'],'evidence':evidence(review),'guards':guards,'automatic_promotions':0})
    assert not spec['coherences'], 'Nonempty new coherences need explicit serializer/review extension.'
    grammar=[]
    for s in spec['schemas']:
        assert s['executor'] is None
        grammar.append({'id':'P'+str(len(grammar_old)+len(grammar)+1),'name':'Theory368['+s['name']+']','arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],'guards':unique(guards+s['guards']),'semantic_executable':False,'executor':None,'evidence':s['proof'],'receipt':evidence(s['proof']),'native_binding':'none; written proof schema','status':'reviewed scoped written instance','component_slug':s['component_slug'],'automatic_promotions':0})
    coords=[]
    for c in spec['coordinates']:
        typed={'carrier':c['carrier'],'coefficient':c['coefficient'],'coordinate_type':c['kind'],'values':c['values'],'axes':c['axes'],'receiver_scope':c['scope']}
        shape=[len(c['values'])]
        if c['values'] and isinstance(c['values'][0],list): shape.append(len(c['values'][0]))
        assert [len(a['labels']) for a in c['axes']]==shape
        row={'schema':'Theory368Coordinate-v1','id':'coord-t368-'+c['slug'],**typed,'shape':shape,'exact':True,'observer':c['kind'],'guards':unique(guards+c.get('guards',[])),'authority':'root-adjudicated exact scoped coordinate; symbolic strings are exact proof expressions, not numerical evaluators','additional_evidence':c.get('evidence',[]),'provenance':{**evidence(c['proof']),'adjudication':evidence(review)},'automatic_promotions':0,'raw_value_hash':digest(c['values']),'shape_hash':digest(shape),'typed_value_hash':digest(typed)}
        row['semantic_hash']=digest(row); coords.append(row)
        node('coord-'+c['slug'],c['proof'],c['kind'],{'guards':row['guards']})
    parent_coords=read(parent['coordinates']); cp='theory368-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode(); out[cp]=raw
    cm={'schema':'Theory368CoordinateDelta-v1','parent_manifest':evidence(parent['coordinates']),'parent_delta':parent_coords['jsonl'],'parent_delta_sha256':sha_file(parent_coords['jsonl']),'parent_count':parent_coords['target_count'],'new_count':20,'target_count':parent_coords['target_count']+20,'jsonl':cp,'jsonl_sha256':hashlib.sha256(raw).hexdigest(),'records':coords,'main_adjudicated':True,'automatic_promotions':0}
    cm['digest']=digest(cm); out[current['coordinates']]=json_data(cm)
    gp='atlas-deltas/theory368/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(grammar_old)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();out[gp]=raw
    out[current['grammar']]=json_data({'format_version':2,'kind':'grammar-delta','parent_manifest':parent['grammar'],'parent_manifest_sha256':sha_file(parent['grammar']),'parent_length':len(grammar_old),'parent_target_digest':digest(grammar_old),'delta_path':gp,'delta_sha256':hashlib.sha256(raw).hexdigest(),'delta_length':44,'target_length':len(grammar_old)+44,'target_digest':digest(grammar_old+grammar)})
    works=[]
    for i,w in enumerate(spec['works'],spec['first_work']):
        ep='evidence/Theory368-work-'+str(i)+'-v1.json'; wp='work-'+str(i)+'.md'
        out[ep]=json_data({'schema':'Theory368WorkEvidence-v1','work':i,'title':w['title'],'source':evidence(w['proof']),'component_slugs':w['component_slugs'],'parent_question_ids':w['parent_question_ids'],'additional_evidence':w['additional_evidence'],'main_review':evidence(review),'authority':'recovery group; not an independent theorem/training family','automatic_promotions':0})
        text=['# Work '+str(i)+' — '+w['title'],'','This is a recovery group for the scoped results or pending question records below. Retain the full guards, choices, alternate derivations and residual obligations.','','[Evidence]('+ep+'). Main review: ['+review+']('+review+').','']
        cs={c['slug']:c for c in final_spec['components']}
        text += ['- ['+cs[s]['title']+']('+cs[s]['proof']+').' for s in w['component_slugs']]
        text += ['','All broader questions remain pending. These recovery addresses do not create additional independent results.','']
        out[wp]='\n'.join(text).encode()
        works.append({'work':i,'path':wp,'sha256':hashlib.sha256(out[wp]).hexdigest(),'evidence':{'path':ep,'sha256':hashlib.sha256(out[ep]).hexdigest()}})
    ids=old_ids|{r['id'] for r in new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for col in COLS: assert len({r['id'] for r in old[col]+new[col]})==len(old[col])+len(new[col]),col
    overlay=copy.deepcopy(read(parent['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory368-native-frontier/v1',parent=parent['atlas'],work=works[-1]['work'],grammar=current['grammar'],halo='halo-deltas/theory368/manifest.json',main_mathematics=evidence(review),active_search=spec['active_search'],coordinate_registry={'metadata':current['coordinates'],'delta':cp,'count':cm['target_count']},phase_grouped_work_records={'first':spec['first_work'],'last':works[-1]['work'],'count':len(works),'records':works,'not_additional_theorems':True},global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},final_validation={'path':'theory368-validation.json','pin_deferred_to_closure':True},source_context_manifest='theory368-source-context-manifest-v1.json',question_context=primary_context,mechanism_contracts='theory368-mechanism-contracts-v1.json')
    assert overlay['new_counts']==report['planned_new_counts']
    target={**overlay,**{c:old[c]+new[c] for c in COLS}}
    ds={}; collections={}
    for col in COLS:
        raw=''.join(canonical({'collection':col,'ordinal':len(old[col])+i,'payload':r})+'\n' for i,r in enumerate(new[col])).encode()
        path='atlas-deltas/theory368/atlas/'+col+'.jsonl';out[path]=raw
        ds[col]={'path':path,'file_sha256':hashlib.sha256(raw).hexdigest(),'record_count':len(new[col])}
        collections[col]={'parent_length':len(old[col]),'delta_length':len(new[col]),'target_length':len(target[col]),'target_collection_digest':digest(target[col])}
    out[current['atlas']]=json_data({'format_version':2,'parent_manifest':parent['atlas'],'parent_manifest_sha256':sha_file(parent['atlas']),'parent_semantic_digest':digest(old),'top_level_overlay':overlay,'deltas':ds,'collections':collections,'target_semantic_digest':digest(target)})
    out['theory368-publication.json']=json_data({'schema':'Theory368Publication-v1','specification':evidence('theory368-publication-spec.json'),'publisher':pin(str(Path(__file__).relative_to(ROOT))),'parent':parent,'current':current,'root_scientific_adjudication':pin(adjudication),'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],'grammar_added':44,'grammar_total':len(grammar_old)+44,'coordinates_added':20,'coordinate_total':cm['target_count'],'work_addresses':len(works),'source_cards':35,'written_contracts':76,'new_native_ports':0,'automatic_promotions':0})
    # Preflight every destination before any root installation. Equal existing
    # bytes are allowed; an unequal collision rejects the entire plan first.
    for path,data in out.items():
        destination=ROOT/path
        if destination.exists() and destination.read_bytes()!=data: raise ValueError('append-only artifact collision: '+path)
    report.update(status='PASS-full-data-only-plan',planned_outputs=len(out),planned_output_pins=[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p,b in out.items()],global_counts=overlay['global_counts'],target_semantic_digest=digest(target),grammar_target_digest=digest(grammar_old+grammar),largest_new_artifact_bytes=max(map(len,out.values())),explicit_apply_still_required=True)
    return out,report,current,target


def install_plan(out):
    for path,data in out.items():
        destination=ROOT/path
        destination.parent.mkdir(parents=True,exist_ok=True)
        if destination.exists():
            if destination.read_bytes()!=data: raise ValueError('append-only artifact collision: '+path)
        else:
            with destination.open('xb') as f: f.write(data)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--spec',default=DEFAULT_SPEC)
    p.add_argument('--adjudication',required=True)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--full-dry-run',action='store_true')
    mode.add_argument('--apply',action='store_true')
    p.add_argument('--receipt',help='Optional immutable receipt under this child publication-draft-publisher-* prefix only.')
    args=p.parse_args(); spec=read(args.spec)
    if args.full_dry_run or args.apply:
        out,report,current,target=build_plan(spec,args.spec,args.adjudication)
        if args.apply:
            install_plan(out)
            assert digest(materialize_atlas(current['atlas']))==digest(target)
            assert read(current['grammar'])['target_digest']==digest(reconstruct_grammar(current['grammar']))
            report.update(status='PASS-root-explicit-publication',authoritative_publication=True,global_writes=len(out),explicit_apply_still_required=False)
    else:
        report=validate_inputs(spec,args.adjudication)
    report['spec']=pin(args.spec);report['root_adjudication']=pin(args.adjudication)
    report['serializer']=pin(str(Path(__file__).relative_to(ROOT)));report['automatic_promotions']=0
    if args.receipt:
        path=Path(args.receipt)
        assert path.parent.as_posix()==CHILD.rstrip('/') and path.name.startswith(PREFIX)
        data=json_data(report);destination=ROOT/path
        if destination.exists(): assert destination.read_bytes()==data,'Use a successor receipt version'
        else:
            with destination.open('xb') as f:f.write(data)
    print(canonical({k:v for k,v in report.items() if k not in ['planned_output_pins']}))


if __name__=='__main__': main()
