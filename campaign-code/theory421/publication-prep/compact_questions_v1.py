"""Lossless compact questions plus exact, append-only campaign annotations.

Historical nested objects are read-only shared values. This module never writes
them and never replaces an original field with a newer campaign interpretation.
Publication PLAN pins work before installation; filesystem pins are rechecked.
"""
from hashlib import sha256
import json
import publication_io_v1 as io

CORE = ('commitment_id','question','completion_test','dependencies','watch_lines','watch_inputs','lines','status')
STORAGE = 'pinned-complete-records-with-exact-core-projection'
_CACHE = {}

def pinned(ref):
    expected = {k:ref[k] for k in ('path','bytes','sha256')}
    raw = io.raw_bytes(ref['path'])
    io.require(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'], 'Changed compact question input: '+ref['path'])
    key = tuple(expected[k] for k in ('path','bytes','sha256'))
    if key not in _CACHE:
        _CACHE[key] = json.loads(raw)
    return _CACHE[key]

def semantic_ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)

def resolve_questions(scope, include_addenda=True):
    if scope.get('question_storage') != STORAGE:
        io.require(not scope.get('question_addenda'), 'Addenda require compact question storage')
        return scope['questions']
    source = pinned(scope['inherited_complete_scope'])
    originals = resolve_questions(source)
    io.require(len(originals)==len(scope['questions']), 'Question count changed')
    for i,(shown,original) in enumerate(zip(scope['questions'],originals)):
        io.require(set(shown)==set(CORE)|{'full_question_ref','full_question_canonical_sha256'}, 'Unexpected compact question projection field')
        io.require(shown['full_question_ref']==semantic_ref(scope['inherited_complete_scope'],'/questions/'+str(i)), 'Question reference changed')
        io.require({k:shown[k] for k in CORE}=={k:original[k] for k in CORE}, 'Original question/completion/core changed')
        io.require(shown['full_question_canonical_sha256']==sha256(io.canon(original)).hexdigest(), 'Original question history changed')
    if not include_addenda:
        return originals
    resolved = [dict(q) for q in originals]
    refs = scope.get('question_addenda', [])
    io.require(len({r['path'] for r in refs})==len(refs), 'Duplicate question addendum')
    for ordinal,ref in enumerate(refs):
        addon = pinned(ref)
        io.require(addon.get('schema')=='AppendOnlyQuestionAddenda-v1' and addon.get('root_adjudicated') is True and type(addon.get('automatic_promotions')) is int and addon['automatic_promotions']==0, 'Question addendum authority differs')
        io.require(addon['original_complete_scope']==scope['inherited_complete_scope'] and addon['prior_addenda']==refs[:ordinal], 'Question addendum ancestry differs')
        rows=addon['rows']
        io.require(len(rows)==len(resolved), 'Question addendum omitted parent')
        for question,row in zip(resolved,rows):
            io.require(row['commitment_id']==question['commitment_id'], 'Question addendum identity/order differs')
            additions=row['additions']
            io.require(type(additions) is dict and additions and not(set(additions)&set(question)), 'Question addendum overwrites history')
            io.require(all(k.startswith('root_theory'+str(addon['campaign'])+'_') or k=='actual_theory'+str(addon['campaign'])+'_receiver_passes' for k in additions), 'Unqualified question addendum field')
            question.update(additions)
    return resolved

def preserve_successor_history(opening, successor):
    io.require(successor['inherited_complete_scope']==opening['inherited_complete_scope'] and successor['questions']==opening['questions'], 'Successor changed original compact questions')
    previous=opening.get('question_addenda',[])
    io.require(successor.get('question_addenda',[])[:len(previous)]==previous, 'Successor rewrote earlier question addenda')
    old=resolve_questions(opening); new=resolve_questions(successor)
    for before,after in zip(old,new):
        io.require(all(k in after and after[k]==v for k,v in before.items()), 'Successor rewrote resolved question history')
    return new


"""Preserve every accepted discussion occurrence across campaign generations.

Executed in the compact-question module namespace after the unchanged, pinned
historical resolver. No source question, occurrence or authority is modified.
"""
import re

def discussion_keys(question):
    keys=[]
    for key in question:
        match=re.fullmatch(r'root_theory([1-9][0-9]*)_discussion_contexts',key)
        if match:
            io.require(int(match[1])<=421,'Future discussion annotation in Theory421 opening')
            keys.append((int(match[1]),key))
    return [key for _,key in sorted(keys)]

def current_contexts(question):
    rows=list(question['current_facet_receiver_interpretations'])
    for key in discussion_keys(question):
        added=question[key]
        io.require(type(added)is list and all(type(row)is dict and type(row.get('facet_id'))is str for row in added),'Malformed discussion occurrences')
        rows.extend(added)
    return rows

def context_inventory(scope,read_input=io.read):
    historical=read_input(scope['complete_inputs']['historical_contexts']['path'])
    rows=list(historical['contexts']);old_count=len(rows)
    # Historical occurrence_index fields may be parent-local. The array
    # position is the global identity; preserve every historical row verbatim.
    current=[];all_refs=[];seen_extensions=set()
    # A prior inventory may already contain exact earlier extension rows. Match
    # their full provenance and values; do not infer inclusion from counts.
    existing={(row.get('manifest',{}).get('path'),row.get('json_pointer')):row for row in rows if row.get('manifest') and row.get('json_pointer')}
    for ref in scope.get('question_addenda',[]):
        addon=pinned(ref);has_extension=False
        for qi,row in enumerate(addon['rows']):
            for key in discussion_keys(row['additions']):
                has_extension=True
                campaign=int(re.fullmatch(r'root_theory([1-9][0-9]*)_discussion_contexts',key)[1])
                for j,context in enumerate(row['additions'][key]):
                    pointer='/rows/'+str(qi)+'/additions/'+key+'/'+str(j)
                    identity=(ref['path'],pointer)
                    io.require(identity not in seen_extensions,'Repeated discussion occurrence provenance')
                    seen_extensions.add(identity)
                    item=dict(commitment_id=row['commitment_id'],facet_id=context['facet_id'],document='theory'+str(campaign)+'-discussion-context-addendum',manifest=ref,json_pointer=pointer,full_record_preserved=True,canonical_bytes=len(io.canon(context)),canonical_sha256=sha256(io.canon(context)).hexdigest())
                    if identity in existing:
                        previous=existing[identity]
                        io.require(all(previous.get(k)==v for k,v in item.items()),'Historical extension differs from exact addendum')
                    else:
                        item['occurrence_index']=len(rows);rows.append(item)
        if has_extension:
            all_refs.append(ref)
            if addon['campaign']==421:current.append(ref)
    io.require(len(current)<=1,'At most one adopted Theory421 discussion context addendum permitted')
    io.require(rows[:old_count]==historical['contexts'],'Historical occurrence prefix changed')
    expected=[(q['commitment_id'],c['facet_id'])for q in resolve_questions(scope)for c in current_contexts(q)]
    actual=[(r['commitment_id'],r['facet_id'])for r in rows]
    from collections import Counter
    io.require(Counter(expected)==Counter(actual),'Resolved discussion contexts differ from exact occurrence inventory')
    return dict(schema='Theory421ExactContextOccurrenceView-v1',contexts=rows,inherited_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=(current[0] if current else None),all_discussion_context_addenda=all_refs,automatic_promotions=0)
