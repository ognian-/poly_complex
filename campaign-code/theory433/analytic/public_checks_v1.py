from pathlib import Path
import json,subprocess,hashlib,copy
D=Path(__file__).parent
S={'cm':'dgr_theta_v1.py','period':'period_equivariance_v1.py','entropy':'entropy_modular_v1.py','af':'cable_nearzero_v1.py','gamma':'fisher_readout_v1.py','pd':'frobenius_tower_v1.py','physical':'physical_power_v1.py','bits':'unary_tm_v1.py','npt':'npt_nonproduct_v1.py'}
CH={'cm':{'point':['1/3','-1/5'],'cutoff':10},'period':{'parameter':'2'},'entropy':{'tail':'double-exponent','head_pair':[1,40],'regularization':'1/1000'},'af':{'vertex':40,'horizon':'1/64','cutoff':'1000000'},'gamma':{'alpha':'7/4','selection_shape':'3/2'},'pd':{'extension':3,'height':4,'reduction_level':2},'physical':{'amplitude':2,'translation':-1},'bits':{'operation_index':1},'npt':{'coherence_ratio':'-2','delta':'1/100','weight':'49/100'}}
BAD={'cm':{'semicharacter':'unrigidified'},'period':{'parameter':'-1'},'entropy':{'head_pair':[0,0]},'af':{'cutoff':'0'},'gamma':{'alpha':'3/2','selection_shape':'1/4'},'pd':{'extension':2},'physical':{'amplitude':0},'bits':{'operation_index':999},'npt':{'coherence_ratio':'1'}}
BO={'cm':'cutoff','period':'parameter','entropy':'levels','af':'vertex','gamma':'outcomes','pd':'height','physical':'amplitude','bits':'operation_index','npt':'weight'}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
deps=set(['campaign-code/theory432/analytic/cm-public-original-output-v2.json','campaign-code/theory414/analytic/cable-labels-output-v1.json','campaign-code/theory432/analytic/entropy_logdomain_v1.py','campaign-code/theory416/analytic/quantum_haar_v1.py','campaign-code/theory432/analytic/erlang_machine_v1.py','campaign-code/theory432/analytic/bits-request-v1.json','campaign-code/theory432/analytic/gamma-public-original-output-v2.json','campaign-code/theory432/analytic/npt-public-original-output-v2.json','campaign-code/theory428/analytic/derivations-v1.md','campaign-code/theory431/analytic/period_complex_v1.py','campaign-code/theory424/analytic/physical_gaussian_jet_v1.py','../poly-assist/sources/arxiv/2609.15902v1/source/main.tex','../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex','../poly-assist/sources/arxiv/2609.34601/source/Fisher-Rao-corners.tex','../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',str(D/'sources/notes_av.pdf')]+[str(D/p)for p in S.values()]+[str(D/'service_common_v1.py')])
(D/'runtime-inputs-v1.json').write_text(json.dumps({'schema':'Theory433AnalyticRuntimePins-v1','dependencies':[pin(p)for p in sorted(deps)]},indent=2)+'\n')
rows=[]
for k,code in S.items():
 base=json.loads((D/(k+'-request-v1.json')).read_text())
 for name,patch in [('original',{}),('changed',CH[k]),('guard',BAD[k]),('boolean',{BO[k]:True}),('extra',{'unexpected':1}),('wrong-receiver',{'receiver':'wrong'}),('duplicate',{}),('nonfinite',{})]:
  req=copy.deepcopy(base);req.update(patch);p=D/(k+'-public-'+name+'-request-v1.json');raw=json.dumps(req)
  if name=='duplicate':raw=raw[:-1]+',"schema":"duplicate"}'
  if name=='nonfinite':raw=raw[:-1]+',"extra":NaN}'
  p.write_text(raw+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str(D/code),str(p)]if k not in ['bits']else['python3','-B',str(D/code),str(p)]
  r=subprocess.run(cmd,capture_output=True,text=True,timeout=90);op=D/(k+'-public-'+name+'-output-v1.json');op.write_text(r.stdout);ep=D/(k+'-public-'+name+'-stderr-v1.txt');ep.write_text(r.stderr)
  try:out=json.loads(r.stdout)
  except Exception:out={'status':'INVALID'}
  good=(r.returncode==0 and out['status']=='PASS')if name in ['original','changed']else(r.returncode==2 and out['status']=='REJECT')
  rows.append(dict(service=k,case=name,command=' '.join(cmd),request=pin(p),output=pin(op),stderr=pin(ep),returncode=r.returncode,expected='PASS'if name in ['original','changed']else'REJECT',passed=good));assert good,(k,name,r.stdout,r.stderr)
 print(k,flush=True)
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory433AnalyticPublicChecks-v1',rows=rows,calls=len(rows),all_pass=all(r['passed']for r in rows),automatic_promotions=0),indent=2)+'\n')
