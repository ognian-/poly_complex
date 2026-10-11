import concurrent.futures,subprocess,time,json,pathlib,itertools
P=pathlib.Path(__file__).resolve().parent
jobs=list(itertools.combinations(range(6),3))
def run(piv):
 target=P/('cubic329-GF7-chart'+''.join(map(str,piv))+'-v1.json')
 if target.exists():return dict(pivots=piv,status='completed',result=json.load(open(target)))
 t=time.monotonic()
 try:
  r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(P/'cubic_finite_chart_v1.py'),'7',','.join(map(str,piv))],capture_output=True,text=True,timeout=30)
  return dict(pivots=piv,seconds=time.monotonic()-t,status='completed'if r.returncode==0 else'error',result=json.load(open(target))if target.exists()else None,stderr=r.stderr)
 except subprocess.TimeoutExpired:return dict(pivots=piv,seconds=time.monotonic()-t,status='budget-stop-no-ideal-conclusion')
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as ex:
 rows=[]
 for r in ex.map(run,jobs):rows.append(r);print(json.dumps({k:v for k,v in r.items()if k not in ['result','stderr']}),flush=True)
(P/'cubic329-all20-projective-GF7-v1.json').write_text(json.dumps(dict(prime=7,charts=rows,all20_unit=len(rows)==20 and all(x.get('result',{}).get('unit_ideal',False) for x in rows)),indent=2)+'\n')
