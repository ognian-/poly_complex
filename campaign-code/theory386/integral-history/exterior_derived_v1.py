"""Derived degree-one scalar extension and its actual sign-coefficient map."""
from pathlib import Path
import json,sys,argparse
from sage.all import matrix,ZZ,GF,vector
D=Path(__file__).resolve().parent
def execute(z):
 if type(z)is not dict or set(z)!={'schema','a','b','c','q'}or z['schema']!='ExteriorDerivedInput-v1':raise ValueError('ExactExteriorDerivedInput-v1')
 a,b,c,q=[z[k]for k in('a','b','c','q')]
 if any(type(x)is not int or not 1<=x<=30 for x in(a,b,c))or type(q)is not int or not 2<=q<=12:raise ValueError('Positivecoefficients<=30;q2..12')
 A=matrix(ZZ,[[a,0,c],[0,b,c],[0,0,c*q]]);S,U,V=A.smith_form();assert U*A*V==S and A.det()!=0
 if a%2 or b%2 or c*(2+q)%2:raise ValueError('Relationnullhomotopyrequiresa,b,c(2+q)even')
 f0=matrix(ZZ,[[1,1,1]]);f1=matrix(ZZ,[[-a//2,-b//2,-c*(2+q)//2]]);assert f0*A==-2*f1
 B=A.change_ring(GF(2));K=B.right_kernel_matrix();tor_map=f1.change_ring(GF(2))*K.transpose();assert B*K.transpose()==0
 # H0 comparison well-defined; quotient targetF2 haszero differential.
 assert f0.change_ring(GF(2))*B==0
 return dict(schema='ExteriorDerivedResult-v1',status='checked',parameters=[a,b,c,q],presentation=[list(r)for r in A.rows()],smith=[abs(int(x))for x in S.diagonal()],integral_resolution='0 ->Z^3 --A-> Z^3 ->M1 ->0; injectivebydetabcqnonzero',derived_F2_H0_dimension=3-int(B.rank()),derived_F2_H1_Tor_dimension=int(K.nrows()),Tor_basis=[list(map(int,r))for r in K.rows()],actual_chain_map_degree0=[1,1,1],actual_chain_map_degree1=list(map(int,f1.row(0))),Tor_to_sign_class=list(map(int,tor_map.row(0))),Tor_map_rank=int(tor_map.rank()),target='Shiftedsigncirclecomplex[Z --(-2)-> Z], pulledbacktoactualaxis0seamcochainsinX3',actual_nullhomotopy_identity='f0 A =(-2) f1',nonfaithful=True,original_primitive_H1_preserved=False,all_higher_exterior_relations='t^2=0inordinarytorsionfreeH2;thispubliccertificateonlycertifiesderiveddegree1comparison',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input');args=p.parse_args()
 try:
  if args.input:
   p=Path(args.input)
   if p.stat().st_size>5000:raise ValueError('5000bytebound')
   print(json.dumps(execute(json.loads(p.read_text())),default=int));sys.exit(0)
  rows=[execute(dict(schema='ExteriorDerivedInput-v1',a=a,b=b,c=c,q=q))for a,b,c,q in[(6,10,14,3),(4,8,4,3)]];assert [x['Tor_map_rank']for x in rows]==[1,0];(D/'exterior-derived-v1.json').write_text(json.dumps(rows,default=int,indent=2));print('Tor map ranks1and0')
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));sys.exit(2)
