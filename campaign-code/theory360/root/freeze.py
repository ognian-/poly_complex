from pathlib import Path
import json,hashlib,unittest
import theory360_mellin as m
import theory360_complex_support as c
R=Path(__file__).resolve().parents[3]
def write(p,x):
 q=R/p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):return {'path':p,'sha256':hashlib.sha256((R/p).read_bytes()).hexdigest()}
profiles=[]
for name,mod,fixture in [('mellin-positive',m,m.fixture()),('mellin-zero',m,m.fixture('zero-scalar')),('mellin-operator',m,m.fixture('snc-operator')),('complex-support',c,c.fixture())]:
 p='campaign-code/theory360/root/'+name
 write(p+'-input.json',fixture);write(p+'-output.json',mod.construct(fixture))
 profiles.append({'name':name,'input':pin(p+'-input.json'),'output':pin(p+'-output.json')})
paths=['campaign-code/theory360/root-mellin-proof.md','campaign-code/theory360/root-complex-support-proof.md','apoly/theory360_mellin.py','apoly/theory360_complex_support.py','tests/test_theory360_mellin.py','tests/test_theory360_complex_support.py','campaign-code/theory360/root-prospective.json']
write('campaign-code/theory360/root/review-ready-v1.json',{'schema':'Theory360RootProofPacket-v1','automatic_promotions':0,'authority':'root proposed written receiver-local proofs and exact checks, awaiting fresh independent review','profiles':profiles,'pins':[pin(p) for p in paths],'nonclaims':['general complex density','optimal complete entropy constant','diffuse/infinite algebra realization','Gamma quotient or FoxH identification'],'new_facets':['full original clock strip and positive endpoint half','actual scalar and positive-gap Bochner Mellin inversion','original clock infinite mean despite Hilbert traceclass','complex entangled rank-deficiency and support logarithms','initial infinite entropy production with positive-time finite support domain']})
