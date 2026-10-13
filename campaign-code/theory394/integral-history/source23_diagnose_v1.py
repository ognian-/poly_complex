from pathlib import Path
import subprocess,json,time,os,signal,hashlib
D=Path(__file__).parent;ROOT=Path.cwd();VIEW=Path('/home/ogi-agent/github/poly-complex-theory393-public-review-fe9f3b4f5ec5');LAUNCH=ROOT/'campaign-code/theory361/run-python.sh'
def run(name,args,budget,cwd=ROOT):
 start=time.monotonic();p=subprocess.Popen(args,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1'))
 try:out,err=p.communicate(timeout=budget);st='completed'
 except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGTERM);out,err=p.communicate(timeout=10);st='bounded-stop'
 (D/(name+'-stdout.txt')).write_text(out);(D/(name+'-stderr.txt')).write_text(err)
 r=dict(stage=name,argv=list(map(str,args)),budget_seconds=budget,elapsed_seconds=time.monotonic()-start,returncode=p.returncode,status=st,stdout_bytes=len(out),stderr_bytes=len(err),automatic_promotions=0);print(json.dumps(r),flush=True);return r
rows=[]
for k,q in enumerate(json.load(open(D/'question-freeze-v1.json'))['ordinary_queries'][:3]):
 rows.append(run('ordinary-reviewed-'+str(k),[str(LAUNCH),'apoly/current_atlas_search_389.py','--config','theory393-search-current-v2.json','query',q,'--reviewed-only','--limit','4'],60))
rows.append(run('ordinary-corpus',[str(LAUNCH),'apoly/corpus_card_search.py','conditional cylinder signed chain arithmetic section','--limit','4'],30))
rows.append(run('corrected-wrapper-source-owner',[str(LAUNCH),'apoly/policy_bound_search_393.py','run','--directory',str(VIEW),'--','query','weighted minimax periods strict dual sector classification','--limit','2'],60))
# External diagnostic invokes the untouched qualified frontend after wrapper verification.
# sys.setprofile only emits stage receipts; it never changes functions or verifier results.
driver=D/'source23_stage_driver_v1.py'
driver.write_text('''import sys,time,json,os\nfrom pathlib import Path\nroot=Path(sys.argv[1]); view=Path(sys.argv[2]); sys.path.insert(0,str(root/'apoly'))\nimport policy_bound_search_393 as wrapper\nstart=time.monotonic(); wrapper.verify(view); print(json.dumps(dict(stage="wrapper-verified",elapsed=time.monotonic()-start)),flush=True)\nsys.path[0]=str(view/'apoly'); os.chdir(view)\nseen=set()\ndef profile(frame,event,arg):\n if event!='call':return\n f=frame.f_code; name=f.co_name; path=f.co_filename\n key=(path,name)\n if '/apoly/'in path and key not in seen and (name in ['__init__','verify','_verify','load_backend','load_config','dispatch','query','load','_load','_load_data','info','close'] or 'verify' in name):\n  seen.add(key);print(json.dumps(dict(stage="enter",module=Path(path).name,function=name,line=f.co_firstlineno,elapsed=time.monotonic()-start)),flush=True)\nsys.setprofile(profile)\nimport current_atlas_search_389 as front\nfront.main(['--config','theory393-search-current-v2.json','query','weighted minimax periods strict dual sector classification','--limit','2'])\nsys.setprofile(None); wrapper.verify(view)\n''')
rows.append(run('source-owner-stage-profile',[str(LAUNCH),str(driver.resolve()),str(ROOT),str(VIEW)],60))
(D/'source23-stage-diagnosis-v1.json').write_text(json.dumps(dict(schema='Theory394Source23StageDiagnosis-v1',rows=rows,diagnostic_changes_no_pinned_module=True,stop_is_no_path_theorem=False,automatic_promotions=0),indent=2)+'\n')
