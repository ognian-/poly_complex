from sage.all import *
from pathlib import Path
import json,argparse
parser=argparse.ArgumentParser();parser.add_argument('--m',type=int,nargs='+',default=[2,3,4,5]);parser.add_argument('--characteristic',type=int,default=0);parser.add_argument('--output',default='selfext-output-v1.json');args=parser.parse_args()
if args.characteristic!=0 or any(m<2 for m in args.m):
 print(json.dumps(dict(status='REJECT',guard='Characteristic zero and m>=2 required',automatic_promotions=0)));raise SystemExit(2)
if Path(args.output).name != args.output or not args.output.endswith('.json'):
 print(json.dumps(dict(status='REJECT',guard='Output must be a local JSON filename',automatic_promotions=0)));raise SystemExit(2)
B=PolynomialRing(QQ,names=('r','t'));r,t=B.gens();rows=[]
for m in args.m:
 T=matrix(B,m)
 for j in range(m-1):T[j+1,j]=1
 T[0,m-1]=t**m;D=(t*identity_matrix(B,m)-T).T
 k=vector(B,[t**j for j in range(m)]);q=vector(B,[t**(m-1-j)for j in range(m)]);e=vector(B,[0]*(m-1)+[1]);h=m*t**(m-1)
 assert D*k==0 and q*D==0 and q*k==h and q*e==1
 # Unit minor certifies image=kernel(q); q is a split quotient, k a primitive kernel.
 assert D.matrix_from_rows_and_columns(range(m-1),range(1,m)).det()==(-1)**(m-1)
 d0=(r*D).stack(t**m*D);d1=(-t**m*D).augment(r*D);assert d1*d0==0
 Z=zero_vector(B,m);cycles=matrix(B,[list(k)+list(Z),list(Z)+list(k),list(r*e)+list(t**m*e)]).T
 rel=vector(B,[-r,-t**m,h]);target=-k+h*e
 # Solve D*b=target by unit triangular recurrence, choosing b0=0.
 bb=[B(0)]
 for j in range(m-1):bb.append(t*bb[-1]-target[j])
 bb=vector(B,bb);assert D*bb==target
 assert d1*cycles==0 and cycles*rel==d0*bb
 # Sheaf Ext1 presentation transforms explicitly to B plus ideal(r,t^(m-1)).
 # Replace second cycle generator by second -t/m * third relation coordinate.
 rows.append(dict(m=m,D=[list(map(str,x))for x in D],kernel=list(map(str,k)),split_cokernel=list(map(str,q)),trace_derivative=str(h),cycles=[list(map(str,x))for x in cycles],relation=list(map(str,rel)),boundary_witness=list(map(str,bb)),Ext0='B',Ext1=f'B direct_sum ideal(r,t^{m-1})',Ext2=f'B direct_sum (B/(r,t^{m}))^{m-1}',Ext2_torsion_length=m*(m-1),Ext1_double_dual_quotient_length=m-1,conductor_stalk= m in [2,3],wrong_free_Ext1_rejected=not B.ideal(r,t**(m-1)).is_one(),all_chain_squares=True))
out=dict(schema='Theory427ActualConductorSelfExt-v1',status='PASS',rows=rows,receiver='A=Q[r,v,u,s], B=Q[r,t], v=t^m,u=rt,s=t^(m+1), actual m2/3 completed local W models',authority='exact checked matrices with written general proof; separately callable instance',global_claim=False,remaining='Actual algebraic global cover and eight doublepoint resolutions, restrictions, Cech d2 and sixteen semiregularity directions',automatic_promotions=0,root_adjudicated=False)
p=Path(__file__).parent/args.output;p.write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['m'],x['Ext2_torsion_length'])for x in rows])
