"""Additive interpretation layer; never edits the canonical atlas payload."""
from copy import deepcopy

def apply_clarifications(source,packet):
    if packet.get('schema')!='Theory269SourceInterpretationSupplement-v1' or packet.get('automatic_promotions')!=0:
        raise ValueError('invalid interpretation supplement')
    seen=set()
    for row in packet['clarifications']:
        if row['id'] in seen:raise ValueError('duplicate interpretation record')
        seen.add(row['id'])
        for index in (source.metadata,source.reviewed):
            if row['id'] not in index.rows:continue
            index.rows[row['id']]['source_interpretation_warning']={
              'decision':row['kind'],'reason':row['reason'],
              'evidence':'theory269-source-clarifications.json','original_payload_preserved':True}
            if 'coordinate_binding_supplement' in row:
                index.rows[row['id']]['coordinate_binding_supplement']=deepcopy(row['coordinate_binding_supplement'])
