"""Correct exact UTF-8 canonical hashes to the current search receiver contract."""
from independent_probe_v1 import *
from reviewed_frontier_qualified import canonical

def main():
 old=read(D/'historical-npt-qualification-proposals-v1.json');new=copy.deepcopy(old);new.update(previous=pin(D/'historical-npt-qualification-proposals-v1.json'),implementation=pin(__file__),encoding_qualification='Current reviewed_frontier_qualified canonical uses ensure_ascii=False UTF-8 bytes. Two historical45 row hashes differ from ASCII-escaped JSON. Statements and evidence are unchanged; exact expected historical_record_manifest role is added.')
 changed=[]
 for row in new['qualifications']:
  row['historical_record_manifest']=row['historical_source'];source=read(row['historical_source']['path']);record=next(r for r in source['records']if r['id']==row['record_id']);actual=hashlib.sha256(canonical(record)).hexdigest()
  if row['historical_record_sha256']!=actual:changed.append(row['record_id'])
  row['historical_record_sha256']=actual
 assert changed==['t414-analytic-45','t415-analytic-45'];new['corrected_digest_record_ids']=changed
 print(json.dumps(put('historical-npt-qualification-proposals-v2.json',new)))
if __name__=='__main__':main()
