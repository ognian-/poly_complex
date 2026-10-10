"""Pure draft exact-ID family extension. Root provides the binding evidence.

No regex, substring, semantic text inference, Source instance or native alias.
Not called by a live owner. Absence of a source ID is not a negative theorem.
"""
from copy import deepcopy


def append_exact_bindings(parent_map, binding_packet, actual_metadata_ids, exact_questions):
    if (binding_packet.get('adjudicated_by')!='root'
            or binding_packet.get('root_review_accepted') is not True
            or type(binding_packet.get('automatic_promotions')) is not int
            or binding_packet['automatic_promotions']!=0):
        raise ValueError('explicit root-reviewed exact display bindings required')
    result=deepcopy(parent_map)
    result['schema']='Theory368ExactMetadataDisplayFamilies-v1'
    result['families']=deepcopy(parent_map['families'])
    lookup={ident:family['family'] for family in result['families'] for ident in family['exact_metadata_ids']}
    families={family['family']:family for family in result['families']}
    for binding in binding_packet['bindings']:
        ident=binding['metadata_id'];cid=binding['commitment_id']
        family='registered-question:'+cid
        if (type(ident) is not str or ident not in actual_metadata_ids
                or cid not in exact_questions or binding['original_question']!=exact_questions[cid]
                or binding.get('family_is_mathematical_equivalence') is not False
                or not binding.get('exact_record_reference') or not binding.get('receiver_guard_reference')):
            raise ValueError('actual exact occurrence, original question and retained guard references required')
        if ident in lookup and lookup[ident]!=family:
            raise ValueError('exact occurrence has conflicting display family')
        if family not in families:
            row=dict(family=family,commitment_id=cid,original_question=exact_questions[cid],
                     exact_metadata_ids=[],meaning='Exact retained parent-question display only; no sibling guard/proof equivalence.')
            result['families'].append(row);families[family]=row
        if ident not in lookup:
            families[family]['exact_metadata_ids'].append(ident);lookup[ident]=family
        families[family].setdefault('new_exact_binding_evidence',[]).append(deepcopy(binding))
    result['adjudicated_by']='root';result['automatic_promotions']=0
    result['policy']=deepcopy(parent_map['policy'])
    result['new_binding_packet']=deepcopy(binding_packet)
    return result
