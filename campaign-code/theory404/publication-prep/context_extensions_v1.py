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
            io.require(int(match[1])<=404,'Future discussion annotation in Theory404 opening')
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
            if addon['campaign']==404:current.append(ref)
    io.require(len(current)==1,'Exactly one adopted Theory404 discussion context addendum required')
    io.require(rows[:old_count]==historical['contexts'],'Historical occurrence prefix changed')
    expected=[(q['commitment_id'],c['facet_id'])for q in resolve_questions(scope)for c in current_contexts(q)]
    actual=[(r['commitment_id'],r['facet_id'])for r in rows]
    from collections import Counter
    io.require(Counter(expected)==Counter(actual),'Resolved discussion contexts differ from exact occurrence inventory')
    return dict(schema='Theory404ExactContextOccurrenceView-v1',contexts=rows,inherited_inventory=scope['complete_inputs']['historical_contexts'],discussion_context_addendum=current[0],all_discussion_context_addenda=all_refs,automatic_promotions=0)
