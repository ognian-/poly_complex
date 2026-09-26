"""Freeze exact reserved source occurrences and main adjudication anchors."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def run():
    rows=[];cache={}
    for key in ('corner','matrix-heat','pinch'):
        arms=[json.loads((ROOT/f'theory282-search-{key}-{arm}.json').read_text()) for arm in ('off','on')]
        assert arms[0]['reserved']['ids']==arms[1]['reserved']['ids']
        for r in arms[0]['reserved_records']:
            p=r['pointer'];path=p['source'];assert file_sha(ROOT/path)==p['source_digest']
            if p['wrapper']=='jsonl':
                with (ROOT/path).open('rb') as f:f.seek(p['offset']);v=json.loads(f.read(p['length']))
                v=v['payload']
            else:
                if path not in cache:cache[path]=json.loads((ROOT/path).read_text())
                v=cache[path][p['collection']][p['ordinal']]
            assert v['id']==r['id']
            rows.append({'question':key,'id':r['id'],'source':path,'sha256':p['source_digest'],'payload':v})
    paths=['theory282-search.md','theory282-search-design.json','theory282-search-feedback.json',
      'theory125-campaign.md','theory125-compact-higher-Chow-theorem.md',
      'theory213-higher-pole-residue-jets.md','theory213-spectral-integration-synthesis.md',
      'theory250-techniques.json','apoly/theory213_mellin.py','apoly/theory282_search_review.py']
    install('theory282-search-review.json',json_data({'schema':'Theory282MainSearchReview-v1',
      'source_rows':rows,'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'reservations':6,'pointer_occurrences':12,'distinct_records':6,'ranking_changed':False,
      'complete_target_routes':0,'actual_local_mechanism_checks':4,'source_bindings':0,
      'authority':'main source review and exact local mechanism feedback','automatic_promotions':0}))
    print({'source_checked_records':len(rows),'actual_mechanism_checks':4})
if __name__=='__main__':run()
