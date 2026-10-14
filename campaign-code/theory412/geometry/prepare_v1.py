from pathlib import Path
import json,hashlib,subprocess,datetime
D=Path(__file__).parent
qs=[('atlas-W',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','punctured normalization reflexive Ext Cech local cohomology Atiyah obstruction','--reviewed-only','--limit','6']),('corpus-W',['python3','apoly/corpus_card_search.py','normalization conductor Atiyah semiregularity','--limit','8']),('corpus-CM',['python3','apoly/corpus_card_search.py','cyclic cover four branch CM type monodromy Weil determinant nonproduct','--limit','8']),('corpus-octic',['python3','apoly/corpus_card_search.py','blowup normal cone refined intersection Segre','--limit','8']),('corpus-descent',['python3','apoly/corpus_card_search.py','Atiyah bundle cusp collision universal holonomy derived specialization','--limit','8']),('historical-nonCI',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','cubic fourfold non-CI surface excess liaison exceptional support','--reviewed-only','--limit','6'])]
freeze={'schema':'Theory412GeometryProspectiveFreeze-v1','time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'07182a66fcb5303cf1746ae851e5e5b76b43e08d','blind':'campaign-code/theory412/halo/blind','queries':qs,'planned_substantive_units':90,'protected_paper_execution_units':32,'constructors_selected_after_results':True,'automatic_promotions':0}
(D/'prospective-freeze-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
from concurrent.futures import ThreadPoolExecutor

def run(q):
 name,cmd=q;p=subprocess.run(cmd,capture_output=True,text=True);out={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr};(D/(name+'-search-v1.json')).write_text(json.dumps(out,indent=2)+'\n');return name,p.returncode,len(p.stdout)
with ThreadPoolExecutor(max_workers=3) as pool:
 for x in pool.map(run,qs): print(x)
