"""Reused known-question source-role contrast; no constructor or promotion.

Only the operational registry changes. The optional explicit-native-family
portfolio is separately reported and cannot change the primary arm.
"""
import gc
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory260_search import ConfiguredQuestionSearch

DECK='theory264-source-questions.json'
REGISTRIES={'before':'adjudication/theory263/operational-records-v1.jsonl.gz',
            'after':'adjudication/theory264/operational-records-v1.jsonl.gz'}


def family_portfolio(engine, question, cap):
    """Suppress repeats only for an actual native_payload.family declaration.

    Top-level classifier family='work' is deliberately not used. Unlabelled
    records remain ungrouped, rather than receiving invented lineage labels.
    """
    pool=engine.reviewed.search(question,limit=16)['portfolio']
    selected=[];suppressed=[];seen=set();annotations=[]
    for row in pool:
        family=None
        try:
            native=json.loads(row['text']).get('native_payload',{})
            label=native.get('family') if isinstance(native,dict) else None
            if isinstance(label,str) and label.strip():family=label
        except (ValueError,TypeError,AttributeError):pass
        annotations.append({'id':row['id'],'native_family':family,
            'label_source':'operative_claim#/native_payload/family' if family is not None else None})
        if family is not None and family in seen:
            suppressed.append({'id':row['id'],'native_family':family});continue
        if len(selected)<cap:
            selected.append(row)
            if family is not None:seen.add(family)
    return {'portfolio':selected,'suppressed':suppressed,'pool_annotations':annotations,
        'candidate_pool_cap':16,'review_cap':cap,'family_labels_in_pool':sum(x['native_family'] is not None for x in annotations),
        'policy':'one per explicit native_payload.family among top16; unlabelled records stay ungrouped',
        'nonclaim':'native declared family need not be a complete mathematical lineage; no inferred labels',
        'primary_contrast_unchanged':True,'automatic_promotions':0}


def run():
    deck=json.loads((ROOT/DECK).read_text());parent=deck['parent_deck']
    assert file_sha(ROOT/parent['path'])==parent['sha256']
    old=json.loads((ROOT/parent['path']).read_text())
    assert deck['questions']==old['questions'] and deck['review_cap_per_arm']==old['review_cap_per_arm']
    cap=deck['review_cap_per_arm'];assert len(deck['questions'])==12 and cap==4
    fixed=deck['fixed_snapshot'];fixed_pins={p:file_sha(ROOT/p) for p in fixed.values()}
    code_pins={p:file_sha(ROOT/p) for p in ('apoly/theory264_source_search.py',
        'apoly/theory260_search.py','apoly/theory258_search.py','apoly/theory258_lowering.py',
        'apoly/theory253_global_index.py')}
    arms={};family_arms={}
    for label,registry in REGISTRIES.items():
        config={**fixed,'registry':registry};engine=ConfiguredQuestionSearch(config)
        try:
            rows=[];family_rows=[]
            for q in deck['questions']:
                rows.append({'id':q['id'],'result':engine.query(q['question'],limit=cap)})
                family_rows.append({'id':q['id'],'result':family_portfolio(engine,q['question'],cap)})
                print(label,q['id'],flush=True)
            arms[label]={'config':config,'pins':engine.pins,'initialization_seconds':engine.initialization_seconds,'questions':rows}
            family_arms[label]={'config':config,'questions':family_rows}
        finally:
            engine.close();del engine;gc.collect()
    differences=[];contacts=[]
    for a,b in zip(arms['before']['questions'],arms['after']['questions']):
        assert a['id']==b['id'] and a['result']['metadata']==b['result']['metadata']
        assert a['result']['global_coverage']==b['result']['global_coverage']
        before=a['result']['reviewed_roles']['portfolio'];after=b['result']['reviewed_roles']['portfolio']
        left=[r['id'] for r in before];right=[r['id'] for r in after]
        new=[r for r in after if r['id'] not in left]
        differences.append({'id':a['id'],'before':left,'after':right,
            'new_to_review_cap':[r['id'] for r in new],
            'displaced_from_review_cap':[rid for rid in left if rid not in right],
            'changed':left!=right})
        contacts.extend({'question_id':a['id'],'contact':r} for r in new)
    assert all(file_sha(ROOT/p)==sha for p,sha in {**fixed_pins,**code_pins}.items())
    pins={'question_pin':{'path':DECK,'sha256':file_sha(ROOT/DECK)},'parent_deck':parent,'fixed_snapshot_pins':fixed_pins,'code_pins':code_pins}
    install('theory264-source-search-runs.json',json_data({
        'schema':'Theory264SourceContrast-v1',**pins,'arms':arms,'differences':differences,
        'changed_questions':sum(d['changed'] for d in differences),
        'new_to_cap_occurrences':len(contacts),'unique_new_to_cap_records':len({r['contact']['id'] for r in contacts}),
        'new_to_cap_contacts':contacts,'review_cap':cap,'automatic_promotions':0,
        'authority':'advisory contacts only; main review separate',
        'scope':'exact reused known-question deck, not blind/new-question discovery or whole-atlas recall',
        'fixed_metadata_and_global_coverage_verified':True}))
    install('theory264-source-family-portfolio.json',json_data({
        'schema':'Theory264SeparateExplicitNativeFamilyPortfolio-v1',**pins,'arms':family_arms,
        'authority':'separate exploratory portfolio; not the primary equal-cap contrast',
        'automatic_promotions':0,'no_invented_family_labels':True}))
    print({'changed_questions':sum(d['changed'] for d in differences),'new_to_cap_occurrences':len(contacts)},flush=True)


if __name__=='__main__':run()
