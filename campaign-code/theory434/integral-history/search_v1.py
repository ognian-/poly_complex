from common_v1 import *
import datetime,sys,subprocess,importlib.util
Q={'interval':'integral interval DGA homotopy Gysin cochains polynomial denominator filtered Schur contraction', 'work2':'Work2 secondary active multiplier wall constrained metric complete Euclidean squared stress', 'marking':'integral original ribbon Nielsen deck action cyclotomic Smith intersection lattice marking', 'arithmetic':'finite alphabet reversible recorder arithmetic scheduling rational recurrence equivariant finite generation', 'globalization':'local presentations integral Postnikov globalization Milnor Witt cluster contraction signed orientation'}
write('prospective-questions-v1.json',dict(questions=Q,frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_constructors=True,automatic_promotions=0))
s=importlib.util.spec_from_file_location('frontier',R/'apoly/reviewed_frontier_qualified_433.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);b=m.QualifiedReviewedFrontier(read('theory433-search-current-v1.json'))
try:
 for k,q in Q.items():
  write('search/'+k+'-atlas-v1.json',b.query(q,limit=4));p=subprocess.run([sys.executable,'-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','5'],cwd=R,capture_output=True,text=True);write('search/'+k+'-corpus-v1.json',dict(stdout=p.stdout,stderr=p.stderr,returncode=p.returncode));assert p.returncode==0;print(k,flush=True)
finally:b.close()
