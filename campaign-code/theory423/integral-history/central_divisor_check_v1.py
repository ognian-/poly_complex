"""Checked graph/fiber divisor family ontheactual centralG×F receiver.
Invocation: bash campaign-code/theory361/run-python.sh SCRIPT --request REQUEST.json
Only alreadyconstructedactual phi is used. No arbitrary periodmatrix ormap is accepted.
"""
from sage.all import *
from pathlib import Path
import argparse,json,hashlib,sys
D=Path(__file__).parent
ap=argparse.ArgumentParser();ap.add_argument('--request',required=True);args=ap.parse_args()
def run(r):
 if not isinstance(r,dict)or r.get('schema')!='Theory423CentralDivisorRequest-v1':return dict(status='rejected',reason='exact request schema required')
 if r.get('receiver')!='actual-central-122-GxF' or r.get('map')!='phi-2mu-dualeta-degree72':return dict(status='rejected',reason='actual marked receiver and constructed map required')
 if set(r)-{'schema','receiver','map','a','b'}:return dict(status='rejected',reason='unknown keys are not map or marking certificates')
 a,b=r.get('a'),r.get('b')
 if type(a)is not int or type(b)is not int or abs(a)>1000 or abs(b)>1000:return dict(status='rejected',reason='a,b integers bounded by1000 required')
 if a<=0 or a*b<=72:return dict(status='rejected',reason='actual positive polarization requires a>0 and ab>72')
 p=D/'central-divisor-v1.json';z=json.loads(p.read_text());assert z['Hom_degree']==72
 M=matrix(ZZ,z['Hom_period_matrix']);J=matrix(ZZ,[[0,1],[-1,0]]);E=block_matrix([[a*J,M.T*J],[J*M,b*J]])
 old=json.load(open('campaign-code/theory422/integral-history/central-polarization-transport-v1.json'));Jc=matrix(QQ,old['target_complex_structure']);H=E*Jc;assert H==H.T and all(H[:i,:i].det()>0 for i in range(1,5))
 ds=E.elementary_divisors();assert ds==[ds[0],ds[0],ds[2],ds[2]] and ds[0]*ds[2]==a*b-72
 return dict(status='accepted',receiver=r['receiver'],a=a,b=b,divisor={'graph':'Gamma_(−phi)','vertical_fiber_coefficient':a-72,'horizontal_fiber_coefficient':b-1},Riemann_form=[list(map(int,row))for row in E],self_intersection=2*(a*b-72),type=[int(ds[0]),int(ds[2])],h0=a*b-72,source_constructor={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},authority='checked actual graph/fiber divisor family; standard ample-line-bundle Riemann–Roch and prior actual map proof are explicit dependencies',effective_equation=False,projective_embedding=False,original_Work2_comparison=False)
try:out=run(json.load(open(args.request)))
except(Exception)as e:out=dict(status='rejected',reason=type(e).__name__+': '+str(e))
out.update(automatic_promotions=0,root_adjudicated=False,native_composable=False)
print(json.dumps(out,indent=2));sys.exit(0 if out['status']=='accepted' else 2)
