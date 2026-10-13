import sys,time,json,os
from pathlib import Path
root=Path(sys.argv[1]); view=Path(sys.argv[2]); sys.path.insert(0,str(root/'apoly'))
import policy_bound_search_393 as wrapper
start=time.monotonic(); wrapper.verify(view); print(json.dumps(dict(stage="wrapper-verified",elapsed=time.monotonic()-start)),flush=True)
sys.path[0]=str(view/'apoly'); os.chdir(view)
seen=set()
def profile(frame,event,arg):
 if event!='call':return
 f=frame.f_code; name=f.co_name; path=f.co_filename
 key=(path,name)
 if '/apoly/'in path and key not in seen and (name in ['__init__','verify','_verify','load_backend','load_config','dispatch','query','load','_load','_load_data','info','close'] or 'verify' in name):
  seen.add(key);print(json.dumps(dict(stage="enter",module=Path(path).name,function=name,line=f.co_firstlineno,elapsed=time.monotonic()-start)),flush=True)
sys.setprofile(profile)
import current_atlas_search_389 as front
front.main(['--config','theory394-search-current-v1.json','query','integral incoming transgression Gamma5 finite Borel saturated homology','--limit','2','--reviewed-only'])
sys.setprofile(None); wrapper.verify(view)
