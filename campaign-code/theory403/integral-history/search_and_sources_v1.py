from pathlib import Path
import subprocess,json,gzip,hashlib
D=Path(__file__).parent
queries=[('reviewed','Witt polynomial Verschiebung homogeneous'),('reviewed','Q8 coefficient transgression'),('reviewed','signed cycle quartic reconstruction'),('reviewed','compact Betti de Rham cup'),('corpus','Schreyer LiftTree'),('corpus','de Rham Witt polynomial'),('corpus','S integer amalgam')]
runs=[]
for mode,q in queries:
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query',q,'--reviewed-only','--limit','3']if mode=='reviewed'else['python3','apoly/corpus_card_search.py',q,'--limit','3']
 p=subprocess.run(cmd,capture_output=True,text=True);runs.append({'mode':mode,'query':q,'command':cmd,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr});assert p.returncode==0
(D/'discovery-search-v1.json.gz').write_bytes(gzip.compress((json.dumps({'schema':'Theory403IntegralDiscoverySearch-v1','timing':'Research-stagecrosslinequeriesafterinitialliteralconstructionselection;notretrospectivelyclaimedprospective.','runs':runs,'automatic_promotions':0},sort_keys=True)+'\n').encode(),mtime=0))
print('PASS7actualbackend/corpusqueries')
