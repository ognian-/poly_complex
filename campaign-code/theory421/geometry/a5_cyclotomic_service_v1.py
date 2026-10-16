"""Separately callable exact finite-precision original-A5 cyclotomic action."""
from sage.all import *
from pathlib import Path
import json,sys,importlib.util

def compute(request):
 if request.get('receiver','A5-original-cech')!='A5-original-cech':raise ValueError('Exact A5 original integral Cech receiver required')
 if request.get('prime',3)!=3:raise ValueError('Original coefficient prime3 required')
 m=request.get('precision',8)
 if type(m)is not int or not 1<=m<=32:raise ValueError('Precision integer1..32 operationalbound')
 if request.get('target','crystalline-action')!='crystalline-action':raise ValueError('Onlycrystallineaction; noalgebraicendomorphism/filteredmap authority')
 spec=importlib.util.spec_from_file_location('fv','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');fv=importlib.util.module_from_spec(spec);spec.loader.exec_module(fv);o=fv.compute(2,m);A=Zmod(3**m);F=matrix(A,o['F']);V=matrix(A,o['V']);I=identity_matrix(A,4);k=1
 for n in range(1,m):k=next(k+j*3**n for j in range(3)if((k+j*3**n)**2+2)%(3**(n+1))==0)
 B=(F+V)/A(k);sigma=(B-I)/2;assert F**4==-9*I and B*B==-3*I and sigma*sigma+sigma+I==0 and sigma*F==F*sigma
 return dict(schema='Theory421A5CyclotomicAction-v1',status='PASS',precision=m,prime=3,receiver='A5-original-cech',sqrt_minus2=k,sigma=[list(map(int,r))for r in sigma],normzero=True,FV_commuting=True,integral=True,authority='Separatelycallablecheckedcrystallineinstance',native_composable=False,automatic_promotions=0,remaining='Actualsource-targetmap,algebraicendomorphism,filtered/PD/Nygaard/solid andphysical95 comparisons')
if __name__=='__main__':
 try:print(json.dumps(compute(json.load(open(sys.argv[1]))),indent=2))
 except ValueError as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
