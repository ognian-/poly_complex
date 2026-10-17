from pathlib import Path
import json,hashlib,datetime,sys,subprocess
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'))
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,o):(D/n).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
qs=[('phase','parametric quadratic programming global sector dual support after active constraint release'),('localization','punctured complex torus integral cochain cup product localization mixed Hodge torsion extension averaging'),('coherence','cubical cup diagonal chain homotopy multiplicative defect higher A infinity transfer'),('homotopy','global twisted Postnikov k invariant wedge 3 spheres Steenrod square Whitehead quadratic refinement'),('building','projective p adic boundary quasi regular unitary transfer operator matrix coefficient clock'),('history','exact finite random bit rational joint distribution compiler register bounded instruction coupling'),('connection','thin homotopy transport nonflat holonomy curvature induced equivariant connection'),('metric','Cayley Menger Gram determinant exterior square product polarization integral map')]
write('search-freeze-v1.json',dict(schema='Theory430IntegralProspectiveSearch-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),config=pin('theory429-search-current-v2.json'),role=pin('campaign-code/theory430/opening-engineering/projection-v1/integral-history-view-v1.json'),questions=[dict(id=k,question=q)for k,q in qs],automatic_promotions=0,constructors_not_implemented=True))
from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(json.loads((R/'theory429-search-current-v2.json').read_text()));rows=[]
try:
 for k,q in qs:
  out=owner.query(q,4);write('search/'+k+'-reviewed.json',out)
  z=subprocess.run([sys.executable,'-B','apoly/corpus_card_search.py',q,'--limit','4'],cwd=R,capture_output=True,text=True);(D/'search'/f'{k}-corpus.json').write_text(z.stdout);(D/'search'/f'{k}-corpus.stderr').write_text(z.stderr);rows.append(dict(id=k,question=q,reviewed=pin(D/'search'/f'{k}-reviewed.json'),corpus=pin(D/'search'/f'{k}-corpus.json'),returncode=z.returncode));print(k,z.returncode,flush=True)
finally:owner.close()
write('search-execution-v1.json',dict(schema='Theory430IntegralSearch-v1',rows=rows,automatic_promotions=0))
