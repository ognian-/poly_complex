from pathlib import Path
import sys,runpy,json,hashlib,io,contextlib
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
service=sys.argv[1];input_path=sys.argv[2];opened=set()
def audit(event,args):
 if event=='open' and isinstance(args[0],str):
  p=Path(args[0])
  if not p.is_absolute():p=Path.cwd()/p
  try:p=p.resolve()
  except OSError:return
  if ROOT.parent in p.parents and p.is_file():
   if p.suffix=='.pyc' and '__pycache__'in p.parts:
    q=p.parent.parent/(p.name.split('.')[0]+'.py')
    if q.is_file():p=q
   opened.add(p)
sys.addaudithook(audit);sys.argv=[str(HERE/'checked_analytic_service_v1.py'),'--service',service,'--input',input_path];out=io.StringIO();code=0
try:
 with contextlib.redirect_stdout(out):runpy.run_path(str(HERE/'checked_analytic_service_v1.py'),run_name='__main__')
except SystemExit as ex:code=ex.code
sys.addaudithook(lambda *args:None)
result=json.loads(out.getvalue());assert code==0 and result['schema']=='Theory387ReviewedAnalyticServiceResult-v1'
files=[]
for p in sorted(list(opened)):
 if p==Path(input_path).resolve():continue
 b=p.read_bytes();files.append({'path':str(p.relative_to(ROOT))if ROOT in p.parents else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
print(json.dumps({'service':service,'status':result['status'],'output_schema':result['schema'],'files':files,'dependency_scope':'Actual recursively opened repository modules and data for the successful path; static implementation import/runpy review adds alternative paths below. Sage runtime is environmental.'}))
