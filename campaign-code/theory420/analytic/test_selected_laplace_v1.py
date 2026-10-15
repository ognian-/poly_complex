from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('l',D/'selected_laplace_v1.py');l=importlib.util.module_from_spec(sp);sp.loader.exec_module(l)
rows=[]
for a in ['2','3']:
 vals=[]
 for s in ['1/4','1/2','1','2']:
  req=dict(schema='Theory420SelectedLaplaceRequest-v1',receiver='original-k1-r2-Gamma-selected-law',u='6',a=a,s_real=s,s_imag='0',absolute_error='1/100000000')
  z=l.evaluate(req);rows.append(z);vals.append(l.R(z['value'].split(' + ')[0])if False else l.QQ(z['real_interval'][0]))
 assert all(vals[j]>vals[j+1]for j in range(3))
req['s_real']='1/2';req['s_imag']='1/3';rows.append(l.evaluate(req))
host=[]
for key,val in [('a','3/2'),('s_real','-1/4'),('receiver','original-k2-four-observers'),('s_imag','2'),('absolute_error','1/100000000000')]:
 r=dict(req);r[key]=val
 try:l.evaluate(r)
 except ValueError as e:host.append(dict(field=key,reason=str(e)))
 else:raise AssertionError('hostile accepted')
(D/'selected-laplace-output-v1.json').write_text(json.dumps(dict(schema='Theory420SelectedLaplaceChecks-v1',status='PASS',changed_valid=rows,hostile=host,automatic_promotions=0),indent=2)+'\n');print('PASS9changed selected Laplace values and5hostiles')
