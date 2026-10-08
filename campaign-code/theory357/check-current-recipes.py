"""Actual maintained backend recipes beyond the independent query/native pass."""
from pathlib import Path
from hashlib import sha256
import contextlib,io,json
import theory357_search as cli
R=Path(__file__).resolve().parents[2]
commands=[['info'],['grammar','--output-sort','Theory357EMLFoldConstruction','--limit','2'],['coordinates','--id','coord-t357-snc-weights','--limit','2'],['interfaces','--output-sort','Theory357EMLFoldConstruction','--given','search-examples/t357-computation-recorder-routing-inputs.json','--limit','2'],['mechanisms','--state','campaign-code/theory357/mechanisms/cli-state.json','--round-id','T357.documented-recipe','--limit','2'],['--config','theory357-search-current.json','info']]
logs=[]
for args in commands:
 out=io.StringIO();err=io.StringIO()
 with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):code=cli.main(args)
 assert code==0,err.getvalue();p=json.loads(out.getvalue());assert p.get('automatic_promotions',0)==0
 logs.append(dict(args=args,status=code,result=p,stderr=err.getvalue()));print('PASS',args,flush=True)
(R/'theory357-search-recipes.json').write_text(json.dumps(dict(schema='Theory357ActualMaintainedRecipes-v1',automatic_promotions=0,configuration_sha256=sha256((R/'search-current.json').read_bytes()).hexdigest(),manual_sha256=sha256((R/'search-manual.md').read_bytes()).hexdigest(),commands=logs,native_and_default_query_review='campaign-code/theory357/review/runtime-review.json'),indent=2)+'\n')
