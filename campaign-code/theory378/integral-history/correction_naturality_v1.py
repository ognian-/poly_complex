from pathlib import Path
from fractions import Fraction as Q
import json,gzip,sys,subprocess
O=Path(__file__).resolve().parent;sys.path.insert(0,str(O));import finite_cochain_v1 as K
sys.path.insert(0,str(O.parents[2]/'apoly'));import theory348_integral as C
inputs=json.loads((O/'native-correction-input-v1.json').read_text());cf=K.correction(inputs);arr=json.load(gzip.open(O/'native-rank23-addressed-matrices-v1.json.gz','rt'));rows=[]
def pull(mats,k,cochain):
 y=[Q(0)]*C.CELL_COUNTS[k]
 for row in mats:
  v,I,_=row['source']
  if len(I)!=k:continue
  a=C.cell_address(tuple(v),tuple(I))
  for term in row['image']:
   b=C.cell_address(tuple(term['vertex']),tuple(term['axes']));y[a]+=term['coefficient']*cochain[b]
 return y
center=lambda h:[x-(x+Q(1,2)).numerator//(x+Q(1,2)).denominator for x in h]
for data in arr:
 mats=data['matrices'];d=dict(inputs)
 for field,k in [('f',2),('g',2),('integral_filling',2),('h',1)]:d[field]=list(map(str,pull(mats,k,list(map(Q,inputs[field])))))
 d['g_norm_bound']=str(max(map(abs,map(Q,d['g']))));inputpath=O/(data['name']+'-pullback-correction-input-v1.json');inputpath.write_text(json.dumps(d,sort_keys=True)+'\n');rr=subprocess.run([sys.executable,str(O/'finite_cochain_v1.py'),'correct','--input',str(inputpath)],capture_output=True,text=True);assert rr.returncode==0,rr.stdout;out=json.loads(rr.stdout)
 left=pull(mats,2,list(map(Q,cf['integral_correction'])));right=list(map(Q,out['integral_correction']));difference=[a-b for a,b in zip(left,right)]
 Fch=pull(mats,1,center(list(map(Q,inputs['h']))));cFh=center(list(map(Q,d['h'])));q=[a-b for a,b in zip(Fch,cFh)];assert all(x.denominator==1 for x in q);assert K.mul(K.matrix(inputs['delta_previous']),q)==difference;assert any(difference)
 row=dict(name=data['name'],pullback_then_correct=out,pullback_of_correction=list(map(str,left)),commutator=list(map(str,difference)),integral_homotopy_cochain=list(map(str,q)),nonzero_commutator_entries=sum(bool(x)for x in difference),commutator_norm=str(max(map(abs,difference))),corrected_coboundary_equal=K.mul(K.matrix(inputs['delta_next']),left)==K.mul(K.matrix(inputs['delta_next']),right),public_cli_returncode=rr.returncode);rows.append(row)
out=dict(schema='Theory378IntegralCorrectionNaturality-v1',law='F* C(f,g,h) - C(F*f,F*g,F*h) = delta(F* center(h) - center(F*h))',homotopy_integral=True,strict_cochain_naturality=False,native_maps_actual=True,native_Source_registration=False,rows=rows,automatic_promotions=0)
(O/'correction-naturality-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps([dict(name=r['name'],nonzero_entries=r['nonzero_commutator_entries'],norm=r['commutator_norm'])for r in rows]))
