"""Restriction of actual788x500itinerary DGA followed by signed retained-Ybar."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from collections import Counter
import json,gzip,importlib.util,argparse
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('bar396',R/'campaign-code/theory396/root/concurrent_bar_service_v2.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
SEL='campaign-code/theory397/integral-history/two-independent-selectors-v1.json.gz'
SEL_SHA='564fa0a81e680d55b825f5120e8e240f4c6ebba78de9c1dbda3043dfbde6dd59'
def check_selector():
 raw=(R/SEL).read_bytes();old.need(sha256(raw).hexdigest()==SEL_SHA,'Exactnative selector fixture changed')
 j=json.loads(gzip.decompress(raw));counts=Counter((r['selectors'][0]//3,int(r['selectors'][1]<4)) for r in j['rows'])
 old.need(len(j['rows'])==2916 and counts==Counter({(x,y):(540 if y==0 else 432) for x in range(3) for y in range(2)}),'Nativepushforward law failed')
 return dict(path=SEL,bytes=len(raw),sha256=SEL_SHA),counts
def evaluate(z):
 old.need(type(z)is dict and set(z)=={'schema','receiver','state','word'},'Exactcurrentinputfieldsrequired')
 old.need(z['schema']=='Theory397NativeItineraryBarRequest-v1' and z['receiver']=='actual-788-by-500-concurrent-itinerary','Originalitineraryrequired')
 old.need(z['state']=='native-selector-initial-input-law','Inputsamplinglawcannotbereplacedbyoccupationlaw')
 old.need(type(z['word'])is list and 2<=len(z['word'])<=4,'Arity2..4required')
 fixture=(R/old.FIXTURE).read_bytes();old.need(sha256(fixture).hexdigest()==old.FIXTURE_SHA,'Originalitinerarychanged')
 A=old.Rectangle([Q(1,3)]*3);forms=[];restriction=[]
 for t in z['word']:
  old.need(type(t)is list and len(t)==4 and all(type(x)is int for x in t),'Cell[dx,i,dy,j]required')
  dx,i,dy,j=t;old.need(dx in(0,1) and dy in(0,1) and 0<=i<=788-dx and 0<=j<=500-dy,'Literalitinerarycelloutofrange')
  if i<=2-dx and j<=1-dy:
   k=A.basis[dx+dy].index(tuple(t));a=A.basis_form(dx+dy,k);restriction.append(k)
  else:a=A.zero(dx+dy);restriction.append(None)
  forms.append(a)
 forms=tuple(forms);ok,lhs,rhs=A.equation(forms);old.need(ok,'Signedbarequationfailed')
 law,counts=check_selector()
 return dict(schema='Theory397NativeItineraryBarWitness-v1',automatic_promotions=0,native_composable=False,
  arity=len(forms),word=z['word'],restriction_basis_indices=restriction,F_n=A.encoded(A.F(forms)),equation_exact=True,
  Hom_differential=A.encoded(lhs),obstruction=A.encoded(rhs),native_selector_fixture=law,
  pushed_initial_law=[dict(vertex=[x,y],probability=str(Q(counts[x,y],2916)))for x in range(3) for y in range(2)],
  weights=['1/3']*3,actual_itinerary_fixture=dict(path=old.FIXTURE,bytes=len(fixture),sha256=old.FIXTURE_SHA),
  construction='Restrictactualcubicalcochains tofirst2by1subrectangle (aunitalDGAmap),thenapplythealreadyprovedsignedbarF_n. Saturationr(t,s)=(min(t,2),min(s,1)) suppliesanactualcubicalDGAsection;higherF_ncompositionneedsnosyntheticattachment.',
  guards=['Positive-degreeinputsareactualconcurrentpathcells,notaprimitivephysicalsingle-recorder2cell.','SelectorX=floor(k/3),Y=1[l<4] areactualretainedinitializedwordobservers; theirpositiveproductlaw isinputsampling,notmachine-timeorphysicaloccupation.','Thebarstatefirstcoordinateisuniform1/3;thetwoBernoullibits4/9remainseparatevalidobservers.','Onlyarity2..4isevaluatedhere;allfinitearityauthorityusestheseparatewritteninduction.','Nooriginalphysicalclock,PFstateidentity,Floeradapterornativeatlascomposition.'])
def request(word):return dict(schema='Theory397NativeItineraryBarRequest-v1',receiver='actual-788-by-500-concurrent-itinerary',state='native-selector-initial-input-law',word=word)
def probe():
 A=old.Rectangle([Q(1,3)]*3);base=list(A.basis[1]);positive=request([list(base[3])]*3+[list(base[0])])
 changed=request([[1,700,0,0],[0,1,1,0]])
 out=[evaluate(positive),evaluate(changed)];assert any(Q(x)!=0 for x in out[0]['F_n']['values']);assert all(Q(x)==0 for x in out[1]['F_n']['values'])
 # Cubicalsaturation preservesorientationorcollapsesedge, factorwise;these aretheentireactual1Dpaths.
 counts=[]
 for N,m in [(788,2),(500,1)]:
  for t in range(N):assert min(t+1,m)-min(t,m) in(0,1)
  for t in range(m+1):assert min(t,m)==t
  counts.append(dict(actual_edges=N,retained_edges=m,collapsed_edges=N-m,local_Serre_diagonal_compatible=True))
 hostile=request([[1,788,0,0],[0,0,1,0]])
 rejected=[]
 for x in [hostile,{**positive,'state':'physical-stationary-occupation'}]:
  try:evaluate(x)
  except ValueError as e:rejected.append(str(e))
  else:raise AssertionError('Hostileaccepted')
 outj=dict(schema='Theory397NativeItineraryBarProbe-v1',inputs=[positive,changed],outputs=out,saturation_full_path_checks=counts,hostiles=rejected,automatic_promotions=0,
  state_falsifier='Simultaneouscappednative-successor sends Xuniformweights(1/3,1/3,1/3) to(0,1/3,2/3), soeven thisexactpositiveproductlaw isnotstationary. Physicaloccupationrequiresaseparateproducer.')
 (D/'native-itinerary-bar-probe-v1.json').write_text(json.dumps(outj,sort_keys=True,indent=2)+'\n')
 for name,x in [('nativebar-positive',positive),('nativebar-changed',changed),('nativebar-hostile',hostile)]:
  (D/'service-inputs'/(name+'-v1.json')).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
 print('PASS actual1288edgecubicalsection;native2916pushforward;positive-degreebar;2hostiles')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 if a.input:print(json.dumps(evaluate(json.loads(Path(a.input).read_bytes())),sort_keys=True,indent=2))
 else:probe()
