from pathlib import Path
import json,hashlib,subprocess,datetime
D=Path(__file__).parent
qs=[('atlas-W',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','global normalization pushforward Atiyah Cech extension first jets','--reviewed-only','--limit','6']),('corpus-W',['python3','apoly/corpus_card_search.py','normalization conductor Atiyah semiregularity','--limit','8']),('corpus-CM',['python3','apoly/corpus_card_search.py','CM mixed Hodge lattice rank one cyclic cover monodromy kernel polarization','--limit','8']),('corpus-octic',['python3','apoly/corpus_card_search.py','blowup normal cone refined intersection Segre','--limit','8']),('corpus-descent',['python3','apoly/corpus_card_search.py','Poincare universal jet bundle tensor local system Floer endomorphism','--limit','8']),('historical-nonCI',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','cubic fourfold non-CI surface excess liaison exceptional support','--reviewed-only','--limit','6'])]
freeze={'schema':'Theory413GeometryProspectiveFreeze-v1','time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'68e71f243d6690684fee9d886e5c0594790f048a','blind':'campaign-code/theory413/halo/blind','queries':qs,'planned_substantive_units':100,'protected_paper_execution_units':42,'constructors_selected_after_results':True,'automatic_promotions':0}
(D/'prospective-freeze-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
from concurrent.futures import ThreadPoolExecutor

def run(q):
 name,cmd=q;p=subprocess.run(cmd,capture_output=True,text=True);out={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr};(D/(name+'-search-v1.json')).write_text(json.dumps(out,indent=2)+'\n');return name,p.returncode,len(p.stdout)
with ThreadPoolExecutor(max_workers=3) as pool:
 for x in pool.map(run,qs): print(x)
