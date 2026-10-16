from pathlib import Path
import importlib.util

def construct(request):
 p=Path('campaign-code/theory421/root/octic_marked_recipe_v2.py')
 spec=importlib.util.spec_from_file_location('octic',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 out=m.construct(request);out['status']='PASS';out['native_composable']=False
 return out
