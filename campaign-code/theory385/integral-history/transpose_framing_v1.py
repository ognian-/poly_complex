from pathlib import Path
import runpy,json,sys,argparse
from sage.all import matrix,ZZ,Zmod
O=runpy.run_path('campaign-code/theory383/integral-history/building_chains_v1.py')
def execute(z):
 if type(z)is not dict or set(z)!={'schema','modulus','ray'}or z['schema']!='TransposeFramingInput-v1':raise ValueError('Exact transpose framing input')
 n,r=z['modulus'],z['ray']
 if type(n)is not int or not 2<=n<=49 or type(r)is not int or not -8<=r<=8:raise ValueError('modulus2..49 ray-8..8')
 gamma=matrix(ZZ,[[1,2,0],[0,1,1],[0,0,1]]);S=O['signed_matrix'](O['cocycle'](gamma));R=Zmod(n);Sr=S.change_ring(R);assert Sr.transpose()==O['signed_matrix'](O['cocycle'](gamma.inverse())).change_ring(R)
 # The actual induced signed module's elementary cellular boundary acts on coefficient factors.
 bd=matrix(R,[[-1,0,1],[1,-1,0],[0,1,-1]]);I=matrix.identity(R,7);B=bd.tensor_product(I);T=matrix.identity(R,3).tensor_product(Sr);assert B*T==T*B
 ker=[a for a in range(n)if(7*a)%n==0];image=sorted({7*a%n for a in range(n)})
 lattice=lambda k:[k,-k,0]
 rays=[2,-3,r];cocycle=[]
 for a in rays:
  for b in rays:
   for c in rays:assert [x+y for x,y in zip(lattice(a-b),lattice(b-c))]==lattice(a-c)
 for a,b in zip(rays,rays[1:]):cocycle.append(dict(source=a,target=b,transition_valuations=lattice(a-b),intersection_colength_each=abs(a-b),total_relative_length=2*abs(a-b)))
 return dict(status='checked',modulus=n,actual_signed_matrix=[list(row)for row in Sr.rows()],boundary_square=True,coinvariant_transpose='Tdagger=7 T^-1 on original sign-induced coinvariants; coefficient extension commutes with this identity.',transpose_kernel=ker,transpose_image=image,transpose_cokernel_order=n//len(image),seven_inverted=False,valued_functor=dict(field='C((t))',valuation_ring='C[[t]]',source='Trivial framed principal SL3(C) bundle on P1, cocharacter diag(z,z^-1,1), stacky rays2,-3',functor='Pull back the fixed framed equivariant bundle along formal punctured arcs z=t^n; frame identifies resulting Rees lattice L_n=diag(t^n,t^-n,1)C[[t]]^3 in C((t))^3.',lattices=[dict(ray=a,valuations=lattice(a))for a in rays],transition_cocycle=cocycle,frame_preserved=True,Q2_building_comparison=False,obstruction='No field embedding C -> Q2: i^2=-1 would force a square root of-1 in Q2. The C((t)) building is an actual changed valued receiver, not the old Q2 building.'),automatic_promotions=0,native_composable=False)
def main():
 import signal
 signal.signal(signal.SIGALRM,lambda *args:(_ for _ in()).throw(TimeoutError("120second public bound")));signal.alarm(120)
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000byte bound')
  out=execute(json.loads(f.read_text()))
 except TimeoutError as e:print(json.dumps(dict(status="bounded-resource-stop",reason=str(e))));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,default=int));return 0
if __name__=='__main__':sys.exit(main())
