"""Typed, exact Ext/evaluation checker for the actual retained K3 extension.
python .../k3_extension_service_v1.py --self-test --output out.json
python .../k3_extension_service_v1.py --input request.json
Geometry: retained K3 D=C0-C1, E0:y²=x³-x+1 over C,
B=E0^g, M=external product O_E0(d_i infinity), all d_i positive.
This checker does not realize the separate prescribed eighteen-component p.
"""
import argparse,json,math
from pathlib import Path
from fractions import Fraction

def choose(g,k):return math.comb(g,k)if 0<=k<=g else 0

def check(request):
 if request.get('schema')!='K3ActualExtensionRequest-v1':raise ValueError('schema')
 if request.get('receiver')!='theory389-literal-K3-D-C0-minus-C1':raise ValueError('actual K3 receiver binding')
 ds=request.get('polarization_type')
 if not isinstance(ds,list)or not ds or any(type(x)is not int or x<1 for x in ds):raise ValueError('positive integral polarization type; no bool/float')
 if request.get('extension')!='nonzero-xi-tensor-s':raise ValueError('nonzero extension required')
 if request.get('claim_full_p',False):raise ValueError('rank-one primitive class cannot assert prescribed eighteen-component p')
 g=len(ds);h=math.prod(ds);e=10*h;A=lambda k:choose(g,k)+choose(g,k-2)
 dims=[2*A(k)for k in range(g+3)];dims[1]+=e;dims[g+1]+=e
 for k in [0,1,g+1,g+2]:dims[k]-=1
 assert dims==list(reversed(dims))
 # g=1 low Ext2 includes reverse extension, and no diagonal-only evaluation claim.
 diagonal=g>=2;ext2=dims[2]
 rank=2+2*choose(g,2)if diagonal else None
 if diagonal:assert rank==ext2
 return {'schema':'K3ActualExtensionResult-v1','automatic_promotions':0,'receiver':request['receiver'],'g':g,'polarization_type':ds,'h0_M':h,'dim_extension_class_space':e,'Ext0':dims[0],'Ext1':dims[1],'Ext2':ext2,'all_Ext_dimensions':dims,'full_evaluation_rank':rank,'full_HH2_dimension':22+g*(2*g-1),'evaluation_kernel_dimension':g*g+20 if diagonal else None,'evaluation_surjective':True if diagonal else None,'semiregularity_proved_for_g_ge2':diagonal,'primitive_K3_span_rank':1,'full_source_p':False,'authority':'exact dimension calculation conditional on written geometric proof in geometry-derivations-v1.md; no automatic atlas admission','realization':'Actual complex B=E0^g, E0:y²=x³−x+1; M external O(d_i infinity), retained K3 D, nonzero xi tensor s','native_composable':False}

def selftest():
 base={'schema':'K3ActualExtensionRequest-v1','receiver':'theory389-literal-K3-D-C0-minus-C1','polarization_type':[1]*512,'extension':'nonzero-xi-tensor-s'}
 positive=check(base);changed=check(dict(base,polarization_type=[2,1,1]));hostiles=[]
 for change in [{'polarization_type':[0,1]},{'polarization_type':[True,1]},{'extension':'zero'},{'claim_full_p':True},{'receiver':'source-Picard19-K3'}]:
  try:check(dict(base,**change))
  except ValueError as e:hostiles.append({'changed_fields':change,'rejection':str(e)})
  else:raise AssertionError(change)
 return {'positive':positive,'changed':changed,'hostiles':hostiles,'proof_reference':'geometry-derivations-v1.md','automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input');ap.add_argument('--self-test',action='store_true');ap.add_argument('--output');a=ap.parse_args();out=selftest()if a.self_test else check(json.load(open(a.input)));s=json.dumps(out,indent=2)+'\n'
 if a.output:Path(a.output).write_text(s)
 else:print(s,end='')
