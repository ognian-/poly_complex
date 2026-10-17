from pathlib import Path
import json,hashlib,datetime,sys,subprocess
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'))
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,o):(D/n).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
qs=[('phase','Work2 parametric quadratic active set degeneracy lexicographic full integer sector phase fan'),('regular','integral finite group cohomology Shapiro regular module equivariant splitting puncture residue'),('rounding','2609.31389 hollow quadratic sign rounding positive Gram metric'),('coherence','PBW signed unit contraction higher homotopies cup diagonal module linear'),('homotopy','Hilton Milnor wedge sphere Whitehead product twisted Postnikov'),('building','p adic lattice building boundary coefficients panel operator Haar normal state'),('history','retained coupling finite bit exact discrete inverse sampler conditional history'),('connection','equivariant induced connection stabilizer curvature rank reduction')]
write('search-freeze-v1.json',dict(schema='Theory429IntegralProspectiveSearch-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),config=pin('theory428-search-current-v1.json'),role=pin('campaign-code/theory429/opening-engineering/projection-v1/integral-history-view-v1.json'),questions=[dict(id=k,question=q)for k,q in qs],automatic_promotions=0,constructors_not_implemented=True))
from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(json.loads((R/'theory428-search-current-v1.json').read_text()));rows=[]
try:
 for k,q in qs:
  out=owner.query(q,4);write('search/'+k+'-reviewed.json',out)
  z=subprocess.run([sys.executable,'-B','apoly/corpus_card_search.py',q,'--limit','4'],cwd=R,capture_output=True,text=True);(D/'search'/f'{k}-corpus.json').write_text(z.stdout);(D/'search'/f'{k}-corpus.stderr').write_text(z.stderr);rows.append(dict(id=k,question=q,reviewed=pin(D/'search'/f'{k}-reviewed.json'),corpus=pin(D/'search'/f'{k}-corpus.json'),returncode=z.returncode));print(k,z.returncode,flush=True)
finally:owner.close()
write('search-execution-v1.json',dict(schema='Theory429IntegralSearch-v1',rows=rows,automatic_promotions=0))
