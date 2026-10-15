"""Exact genus-one morphism recipe from a constructed principal relation."""
from sage.all import ZZ,matrix,vector,gcd
from pathlib import Path
import importlib.util,json,sys,argparse
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('principal114',D/'catalog_principal114_v1.py')
principal=importlib.util.module_from_spec(spec);spec.loader.exec_module(principal)
RECEIVER='Theory416-actual-K3-genus-one-retained-full-NS18'
SCHEMA='Theory416GenusOnePencilRequest-v1'
GP='campaign-code/theory415/root/marking/ns-gluing-probe-v1.json'
G_SHA='2be830ebec378a0c62b327492829536520c5bf86b9d00d94fe7aad4a3216d2ba'

def construct(req):
 principal.need(type(req)is dict and set(req)=={'schema','receiver','relation_coefficients'},'Exact fields required')
 principal.need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'Wrong actual receiver')
 r=req['relation_coefficients']
 function=principal.construct(dict(schema=principal.SCHEMA,receiver=principal.RECEIVER,divisor_coefficients=r))
 if function['status']=='UNCONSTRUCTED-RELATION':
  return dict(status='UNCONSTRUCTED-RELATION',automatic_promotions=0,function=None,guard='Actual function is missing outside constructed114; no nonexistence conclusion.')
 principal.need(function['status']=='CONSTRUCTED','Not a principal class relation')
 data=json.loads((principal.ROOT/principal.DATA).read_bytes())
 raw=(principal.ROOT/GP).read_bytes();principal.need(principal.sha256(raw).hexdigest()==G_SHA,'Changed NS Gram')
 G=matrix(ZZ,json.loads(raw)['NS_Gram']);C=matrix(ZZ,data['NS_class_matrix'])
 positive=[max(0,x)for x in r];negative=[max(0,-x)for x in r]
 F=vector(ZZ,positive)*C;N=vector(ZZ,negative)*C
 principal.need(F==N and any(F),'Nonzero effective positive and negative fibers required')
 principal.need(F*G*F==0,'Positive fiber square must be zero')
 principal.need(gcd(F)==1,'Fiber class must be primitive')
 P=[i for i,x in enumerate(positive)if x];Q=[i for i,x in enumerate(negative)if x]
 principal.need(all(C[i]*G*C[j]==0 for i in P for j in Q),'Zero and pole supports must be disjoint geometrically')
 div=int(gcd(F*G));degree=[int(x*G*F)for x in C]
 principal.need(min(degree)>=0,'Negative intersection contradicts nef fiber')
 least=min(x for x in degree if x>0);named=degree.index(least)
 K=matrix(ZZ,[list(G*F)]).right_kernel().basis_matrix()
 f=matrix(ZZ,1,list(K.row_module().coordinate_vector(F)));diag,U,V=f.smith_form()
 principal.need(diag[0,0]==1 and abs(V.det())==1,'Integral primitive quotient check')
 B=matrix(ZZ,V.inverse()*K);principal.need(B[0]==U[0,0]*F,'Frame basis identity')
 if U[0,0]==-1:B[0]=-B[0]
 frame=B[1:]*G*B[1:].T
 principal.need(frame.rank()==16 and frame.det()==-G.det()/div**2,'Frame determinant identity')
 return dict(schema='Theory416GenusOnePencilResponse-v1',status='CONSTRUCTED',automatic_promotions=0,native_composable=False,receiver=RECEIVER,
  morphism_to_P1=function['function'],zero_divisor=[dict(index=i,multiplicity=positive[i])for i in P],pole_divisor=[dict(index=i,multiplicity=negative[i])for i in Q],
  fiber_class=list(map(int,F)),fiber_square=0,primitive=True,generic_fiber_genus=1,
  intersection_divisibility=div,no_section=div>1,
  named_multisection=dict(catalog_index=named,degree=least),index_certified=least==div,index=div if least==div else None,
  frame_integral_basis=[[int(x)for x in row]for row in B[1:]],frame_Gram=[[int(x)for x in row]for row in frame],frame_determinant=int(frame.det()),
  inputs=[function['data'],dict(path=GP,bytes=len(raw),sha256=G_SHA)],
  written_proof='Actual principal divisor gives two sections of O(F); disjoint supports prove no basepoints. Primitive F and K3 H1(O)=0 give connected fibers; generic smoothness and adjunction give genus1. Divisibility>1 excludes a section in the assumed full NS. The named curve is an actual multisection.',
  guards=['Full NS18 equality at fixeda2 is an essential inherited input for the global section obstruction.',
          'Retained coefficient fields/places and exact determinant DAGs; no floating polynomial substitution.',
          'No Jacobian/Weierstrass equations, full singular-fiber classification, family extension or original Work2 cochain/period comparison.',
          'Frame is Fperp/ZF without a section assumption; no Mordell-Weil formula is inferred.'])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  raw=Path(args.input).read_bytes();principal.need(len(raw)<=20000,'Input byte limit')
  out=construct(json.loads(raw,object_pairs_hook=principal.unique))
 except(ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='GUARD-REJECTED',reason=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,indent=2,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
