"""Execute the documented current CLI recipes in one interpreter, no substitution."""
import contextlib,io,json,hashlib,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'));OUT=R/'campaign-code/theory365/root/cli'
OUT.mkdir(exist_ok=True)
from theory365_search import main
examples='campaign-code/theory365/runtime-prep/examples/'
recipes=[['info'],['query','primitive CM7 graph surface divisor switch','--limit','4'],['query','1210.3921','--limit','4'],['query','2502.10483','--limit','4'],['coordinates','--id','coord-t365-native-twist-cohomology','--limit','2'],['grammar','--output-sort','OriginalClockVariationalArguments365','--limit','4'],['interfaces','--output-sort','MarkedGEMMapMetricArithmetic365','--given',examples+'t365-sampling-inputs.json','--limit','2']]
for label in ('sampling','metric','variational'):
 recipes.append(['native','--request',examples+'t365-'+label+'-request.json','--given',examples+'t365-'+label+'-inputs.json','--execute','--goal',examples+'t365-'+label+'-goal.json','--reviewer','root finite arithmetic validation','--evidence','independent literal rational input and full expected arithmetic result','--checker-budget','1'])
recipes.append(['mechanisms','--state','campaign-code/theory358/search/cli-state-pinned-v2.json','--round-id','T365.documented-recipe','--limit','2'])
rows=[]
for i,args in enumerate(recipes):
 target=OUT/(str(i)+'.json');assert not target.exists()
 stdout=io.StringIO();stderr=io.StringIO()
 with contextlib.redirect_stdout(stdout),contextlib.redirect_stderr(stderr):code=main(args)
 payload=dict(arguments=args,exit_code=code,stdout=stdout.getvalue(),stderr=stderr.getvalue());target.write_text(json.dumps(payload,indent=2,sort_keys=True)+'\n')
 assert code==0,(args,stderr.getvalue())
 value=json.loads(stdout.getvalue());assert value['automatic_promotions']==0
 if args[0]!='mechanisms':assert value['backend']=='theory365_live_search_current'
 if args[0]=='native':assert value['result']['result']['status']=='constructed'and value['result']['result']['checker_calls']==1
 rows.append(dict(arguments=args,exit_code=code,raw=dict(path=str(target.relative_to(R)),sha256=hashlib.sha256(target.read_bytes()).hexdigest()),automatic_promotions=0))
 print('PASS current CLI',i,args[0],flush=True)
p=OUT/'receipt-v1.json';assert not p.exists();p.write_text(json.dumps(dict(status='PASS',actual_documented_recipes=len(rows),rows=rows,configuration=dict(path='theory365-search-current-v2.json',sha256=hashlib.sha256((R/'theory365-search-current-v2.json').read_bytes()).hexdigest()),entrypoint=dict(path='apoly/theory365_search.py',sha256=hashlib.sha256((R/'apoly/theory365_search.py').read_bytes()).hexdigest()),substituted_dispatch=False,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
