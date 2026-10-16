"""All singleton-pair offblock Hessians at the actual414 NPT state."""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory422/analytic/npt_population_line_v1.py').read_text();ns={'__file__':str(D/'npt_offblock_v1.py'),'Path':Path,'json':json,'D':D};exec(src[src.index("src=Path('campaign-code/theory413"):src.index(';rows=[];rejects=[]')],ns)
QQ,AA,R,matrix,initial,blocks,E,P=[ns[k]for k in ['QQ','AA','R','matrix','initial','blocks','E','P']];q=QQ(2)/5;lam=QQ(17)/10;Efull=E
fixed=R(0)
for k in range(len(initial[0])):
 for j in range(initial[0][k].nrows()):
  z=R(initial[0][k][j,j]+initial[1][k][j,j]);fixed+=z*(27*z).log()
E=Efull-fixed;ratio=P/E
assert E.lower()>0
singles=[k for k,A in enumerate(initial[0])if A.nrows()==1];rows=[]
for aa,k in enumerate(singles):
 for l in singles[aa+1:]:
  vals=[(R(initial[r][k][0,0]),R(initial[r][l][0,0]))for r in range(2)];ms=[];diag=[]
  for r,(a,b)in enumerate(vals):
   pr=R(q if r==0 else 1-q)
   if (a-b).contains_zero():
    assert initial[r][k][0,0]==initial[r][l][0,0];m=1/a;ca=cb=-1/(2*a*a)
   else:
    m=(a.log()-b.log())/(a-b);ca=(b.log()-a.log()-(b-a)/a)/(b-a)**2;cb=(a.log()-b.log()-(a-b)/b)/(a-b)**2
   ga=a-pr*(vals[0][0]+vals[1][0]);gb=b-pr*(vals[0][1]+vals[1][1]);ms.append(m)
   diag.append(4*(R(lam)+1-pr)*m+2*(ga*ca+gb*cb)-2*ratio*m)
  off=-2*(R(q)*ms[0]+R(1-q)*ms[1]);det=diag[0]*diag[1]-off*off
  rows.append(dict(block_pair=[k,l],actual_indices=[blocks[0][k][0][0],blocks[0][l][0][0]],objective_numerator_hessian=[[str(diag[0]),str(off)],[str(off),str(diag[1])]],positive_definite=diag[0].lower()>0 and det.lower()>0,negative_direction=diag[0].upper()<0 or diag[1].upper()<0 or det.upper()<0,determinant=str(det)))
assert rows and all(r['positive_definite']for r in rows)
# Changed valid finiteinput joins two singleton blocks without altering the NPT3minor.
k,l=next((k,l)for k in singles for l in singles if k<l and all(blocks[0][j][0][0]not in [0,10,20]for j in [k,l]))
def log2(A):
 a,b,c=R(A[0,0]),R(A[1,1]),R(A[0,1]);center=(a+b)/2;d=(((a-b)/2)**2+c*c).sqrt()
 if d.contains_zero():
  assert A[0,0]==A[1,1] and A[0,1]==0
  return center.log()*matrix.identity(R,2)
 lp,lm=(center+d).log(),(center-d).log();return (lp+lm)/2*matrix.identity(R,2)+(lp-lm)/(2*d)*(A.change_ring(R)-center*matrix.identity(R,2))
def pairvalue(h):
 pair=[matrix(AA,[[initial[r][k][0,0],h if r==0 else 0],[h if r==0 else 0,initial[r][l][0,0]]])for r in range(2)]
 assert all(A.det()>0 and A.trace()>0 for A in pair)
 ee=R(0);pp=R(0)
 for r,A in enumerate(pair):
  pr=q if r==0 else 1-q;Ar=A.change_ring(R);log=log2(A)+R(QQ(27)/pr).log()*matrix.identity(R,2)
  G=R(lam)*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(pr)*(pair[0]+pair[1]).change_ring(R)
  ee+=(Ar*log).trace();pp+=(G*log).trace()
 return ee,pp
oldE,oldP=pairvalue(QQ(0));changed=[]
for h in [QQ(1)/100000,QQ(-1)/100000]:
 newE,newP=pairvalue(h);delta=(P+newP-oldP)/(E+newE-oldE)-ratio
 assert delta.lower()>0
 changed.append(dict(pair=[k,l],rational_offblock_step=str(h),conditional_quotient_increase=str(delta),positive_exact=True,NPT_original_minor_unchanged=True))
out=dict(schema='Theory423NPTOffblockHessian-v1',status='PASS-CERTIFIED-POSITIVE-ON-DECLARED-PAIR-PLANES',base_ratio=str(ratio),relative_entropy_to_fixed_sigma=str(Efull),fixed_algebra_relative_entropy=str(fixed),conditional_entropy=str(E),denominator='ActualD(rho||E_star rho), not fullrelativeentropytofixeduniformreference',singleton_blocks=len(singles),pair_planes=len(rows),rows=rows,changed_valid_controls=changed,hostile="Using fullrelativeentropy instead ofD_E changes thebasequotient andis rejected forsourceMLSI. Droppingthe crosscornerreset term changes theHessian.",proof='All first variations in offblock directions vanish because rho, log rho, G rho are block diagonal and Dlog sends each offblock component to the same offblock component. The written BKM second derivative computes each2corner singleton-pair plane; imaginary directions have the same Hessian by diagonal unitary symmetry. Distinct singleton pairs are Hessian orthogonal.',scope='All real/imaginary offdiagonal directions joining distinct original singleton blocks in eachM27 corner, with jointresetcoupling included. This does not include directions connecting existing2x2blocks or diagonal population changes.',remaining='Full54state constrainedstationarity/globalNPTminimum, mixed2x2-to-singleton and2x2-to2x2Hessian blocks, boundary andspatialvariations remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'npt-offblock-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'singletonpair positive Hessian planes')
