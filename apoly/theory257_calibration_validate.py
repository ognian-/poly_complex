"""Independent allocation, occurrence and provenance checks for 208 reviews.

Passing these checks confirms the records behind authored judgments, not the
truth of their underlying mathematics. Main-agent review is separately named.
"""
import json
from collections import Counter
from theory257_adjudication import ROOT, selected, file_sha, digest, install, json_data
from theory257_interfaces import json_pointer


PACKETS=['theory257-main-calibration.jsonl','theory257-calibration-incidence.jsonl',
         'theory257-calibration-observers.jsonl']


def validate():
    frame={r['record_id']:r for r in selected()}
    target=set(json.loads((ROOT/'adjudication/theory257/selection-manifest-v1.json').read_text())['calibration_ids'])
    ids=set(); counts=Counter(); pins={}; parsed={}; judgments=[]
    for name in PACKETS:
        for line in (ROOT/name).read_text().splitlines():
            row=json.loads(line); rid=row['record_id']; sample=frame[rid]
            assert rid in target and rid not in ids
            ids.add(rid); counts[sample['collection']]+=1
            path=sample['source_address']['path']
            if path not in parsed:
                raw=(ROOT/path).read_bytes(); pins[path]=file_sha(ROOT/path)
                parsed[path]=[json.loads(x) for x in raw.splitlines()] if path.endswith('.jsonl') else json.loads(raw)
            assert pins[path]==sample['source_address']['sha256']
            obj=parsed[path]; loc=sample['source_locator']
            if 'line' in loc: obj=obj[loc['line']-1]
            obj=json_pointer(obj,loc.get('json_pointer',''))
            assert obj['id']==rid and digest(obj)==sample['payload_sha256']==row['payload_sha256']
            references=row.get('source_refs',row.get('source_references',row.get('evidence',[])))
            for ref in references:
                if isinstance(ref,dict) and 'sha256' in ref:
                    assert (ROOT/ref['path']).is_file()
                    if ref['path'] not in pins: pins[ref['path']]=file_sha(ROOT/ref['path'])
                    assert pins[ref['path']]==ref['sha256'],ref['path']
            assert row['automatic_promotions']==0
            judgments.append({'record_id':rid,'source_packet':name,
               'source_packet_sha256':file_sha(ROOT/name),
               'judgment':row.get('operative_claim',row.get('reviewed_claim')),
               'integration_authority':'main-reviewed source meaning/scope; no automatic theorem upgrade'})
    assert ids==target and len(ids)==208
    result={'schema':'Theory257CalibrationValidation-v1','records':len(ids),
      'by_collection':dict(counts),'source_pins':pins,
      'packet_pins':{x:file_sha(ROOT/x) for x in PACKETS},
      'main_review':'source scopes, exceptions and arguments read; portable claims independently checked where specified',
      'mathematical_claims_proved_by_this_validator':0,'automatic_promotions':0,
      'judgments':judgments}
    install('adjudication/theory257/calibration-validation-v1.json',json_data(result))
    print({'records':len(ids),'by_collection':dict(counts),'pins':len(pins)})


if __name__=='__main__': validate()
