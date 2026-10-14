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


def current_contexts(question):
    """Original occurrence prefix plus explicitly adopted403 discussion contexts."""
    old=question['current_facet_receiver_interpretations']
    added=question.get('root_theory403_discussion_contexts',[])
    io.require(type(added)is list,'Discussion context extension must be a list')
    io.require(all(type(row)is dict and type(row.get('facet_id'))is str for row in added),'Malformed discussion occurrence')
    return [*old,*added]


def context_inventory(scope, read_input=io.read):
    """Lossless old occurrence index prefix plus exact403 addendum occurrences.

The old inventory's indices remain stable. New indices are assigned in frozen
parent/addendum row order, independently of current research/test scheduling.
"""
    historical=read_input(scope['complete_inputs']['historical_contexts']['path'])
    rows=list(historical['contexts']);old_count=len(rows)
    candidates=[]
    for ref in scope.get('question_addenda',[]):
        addon=pinned(ref)
        if any('root_theory403_discussion_contexts'in row['additions']for row in addon['rows']):
            candidates.append((ref,addon))
    io.require(len(candidates)==1,'Exactly one root403 discussion context extension required')
    ref,addon=candidates[0]
    for qi,row in enumerate(addon['rows']):
        for j,context in enumerate(row['additions'].get('root_theory403_discussion_contexts',[])):
            rows.append(dict(commitment_id=row['commitment_id'],facet_id=context['facet_id'],occurrence_index=len(rows),document='theory403-discussion-context-addendum',manifest=ref,json_pointer='/rows/'+str(qi)+'/additions/root_theory403_discussion_contexts/'+str(j),full_record_preserved=True,canonical_bytes=len(io.canon(context)),canonical_sha256=sha256(io.canon(context)).hexdigest()))
    io.require(rows[:old_count]==historical['contexts'],'Historical occurrence index changed')
    return dict(schema='Theory403ExactContextOccurrenceView-v1',contexts=rows,inherited_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=ref,automatic_promotions=0)
