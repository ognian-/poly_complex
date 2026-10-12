from pathlib import Path
import runpy,json,sys,argparse
from sage.all import matrix,ZZ
O=runpy.run_path('campaign-code/theory384/integral-history/exterior_third_v1.py');action=O['action'];normal=O['normal']
def execute(z):
 if type(z)is not dict or set(z)!={'schema','a','b','c','q'}or z['schema']!='NonunimodularExteriorInput-v1':raise ValueError('Exact nonunimodular input')
 a,b,c,q=[z[k]for k in('a','b','c','q')]
 if any(type(x)is not int or not 1<=x<=30 for x in(a,b,c))or type(q)is not int or not 2<=q<=12:raise ValueError('positive coefficients<=30 determinant2..12')
 P=action(3,[[(0,1,a)],[(0,2,b)],[(0,1,c),(0,2,c),(0,4,c*q)]])
 blocks=[]
 for d in range(4):
  ix=[j for j in range(24)if(j%8).bit_count()==d];A=P.matrix_from_columns(ix);K=A.right_kernel_matrix();assert A*K.transpose()==0
  S,U,V=A.smith_form();assert U*A*V==S and abs(U.det())==1 and abs(V.det())==1
  blocks.append(dict(degree=d,columns=ix,full_kernel=[list(r)for r in K.rows()],smith=[abs(int(x))for x in S.diagonal()if x],unimodular_left=[list(r)for r in U.rows()],unimodular_right=[list(r)for r in V.rows()]))
 # Quotient E/(ax,by,c(x+y+qz)), sorted by target degree.
 quot=[]
 for d in range(4):
  ix=[i for i in range(8)if i.bit_count()==d];A=P.matrix_from_rows(ix);sm=[abs(int(x))for x in A.smith_form()[0].diagonal()if x];quot.append(dict(degree=d,rank=len(ix)-len(sm),torsion=[x for x in sm if x>1],smith=sm))
 return normal(dict(status='checked',parameters=[a,b,c,q],relation_matrix=[[a,0,c],[0,b,c],[0,0,c*q]],basis_change_determinant=q,homogeneous_kernel=blocks,quotient=quot,scalar_extension='Over Q all positive-degree generators vanish. Mod prime p the presentation and kernel must be recomputed: tensoring the integral kernel need not capture new Tor.',periodic_Tor='The sign-character circle resolution has boundary-2; tensor mod2 makes its differential0 and exposes the same coefficient-torsion mechanism.',actual_X3_relation_test=dict(ordinary_primitive_H1=False,reason='ax and by remain nonzero in the original torsion-free primitive H1.',changed_coefficient_receiver='Cochains with coefficient algebra Z plus Z_chi, chi=(-1,1,1,1); degree1 class t represented by e0 has2t=0 because d(1)=-2e0.',map='x,y,z -> t; all defining relations vanish in cohomology exactly when a,b,c*(2+q) are even.',relations_vanish=(a%2==0 and b%2==0 and c*(2+q)%2==0),cochain_relation_homotopies=[str(-a//2)if a%2==0 else None,str(-b//2)if b%2==0 else None,str(-c*(2+q)//2)if c*(2+q)%2==0 else None],cup_guard='t*t lies in H2(T4;Z), is2torsion and hence0; pullback to X3 remains0. Thus the exterior relation is valid in the coefficient-graded cohomology algebra.',not_faithful=True,preserves_original_four_primitive_periods=False),automatic_promotions=0,native_composable=False))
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
 print(json.dumps(out));return 0
if __name__=='__main__':sys.exit(main())
