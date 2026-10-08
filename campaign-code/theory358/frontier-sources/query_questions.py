"""Run all frozen receiver-derived questions against the actual current backend."""
from pathlib import Path
import argparse,json,hashlib,datetime,time,sys
ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from theory357_live_search_current import AtlasObjectBoundSearch

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def pin(path):return {'path':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':sha(path)}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--blind-freeze',required=True);args=ap.parse_args()
 blind=ROOT/args.blind_freeze
 if not blind.is_file():raise ValueError('actual frozen blind packet required')
 qpath=ROOT/'campaign-code/theory358/questions/prospective-questions.json'
 mpath=ROOT/'campaign-code/theory358/questions/manifest.json'
 manifest=json.loads(mpath.read_text())
 assert sha(qpath)==manifest['question_file']['sha256']
 questions=json.loads(qpath.read_text())['questions']
 reopened=json.loads((ROOT/'campaign-code/theory358/questions/arrangement-inherited-boundary.json').read_text())
 queries=[dict(commitment_id=q['commitment_id'],query=q['query']) for q in questions]+[dict(commitment_id='historical-arrangement-reopening',query=reopened['query'])]
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 search=AtlasObjectBoundSearch();source=search.source
 results=[]
 (D/'query-results').mkdir(exist_ok=True)
 for n,q in enumerate(queries,1):
  t=time.monotonic()
  outcome=source.query(q['query'],limit=3)
  file=D/'query-results'/f"{q['commitment_id']}.json"
  file.write_text(json.dumps({'schema':'Theory358ActualProspectiveQuery-v1','question_id':q['commitment_id'],'question':q['query'],'began_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'seconds':time.monotonic()-t,'backend':'theory357_live_search_current.AtlasObjectBoundSearch.source.query','constructor_selected_by_this_reader_before_query':False,'authority':'advisory-source retrieval and atlas pointers; no automatic promotion','automatic_promotions':0,'native_checker_calls':0,'result':outcome},indent=2,sort_keys=True)+'\n')
  results.append(dict(question_id=q['commitment_id'],query=q['query'],receipt=pin(file)))
  if n%10==0:print(f'{n}/{len(queries)} actual prospective source queries frozen',flush=True)
 packet={'schema':'Theory358ProspectiveQueryFreeze-v1','started_utc':started,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blind_packet':pin(blind),'question_freeze':pin(qpath),'question_manifest':pin(mpath),'runner':pin(Path(__file__).resolve()),'actual_backend':'theory357_live_search_current','carried_questions_queried':62,'historical_reopening_queries':1,'per_library_card_limit':3,'original_slot_limit':3,'automatic_promotions':0,'native_checker_calls':0,'queries':results}
 (D/'query-manifest.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
 print('All62+historical receiver questions queried through actual currentsource backend',flush=True)
if __name__=='__main__':main()
