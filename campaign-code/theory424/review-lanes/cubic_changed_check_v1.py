from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('cubic424','campaign-code/theory424/geometry/cubic_inverse_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
b=[3,-2,1,1,-1,2,0,4];U=matrix(QQ,[[0,2,0,1],[1,0,0,0],[0,0,-1,2],[0,0,0,1]])
assert U.det()!=0
ans=m.inverse(U*m.forward(b));assert ans['status']=='PASS' and list(map(QQ,ans['parameters']))==b
ans['fresh_changed_basis']=[list(map(str,r))for r in U]
ans['guard']='Fresh separately callable instance; not a global Hilbert or Hodge inverse.'
(D/'cubic-changed-check-output-v1.json').write_text(json.dumps(ans,indent=2)+'\n');print('PASS fresh cubic changed input')
