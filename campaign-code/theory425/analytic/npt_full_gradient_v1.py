"""Actual424conditional state: all block-supported gradient directions at once."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
p=Path('campaign-code/theory424/analytic/npt_full_population_v1.py');prefix=p.read_text().split('for ix,target in enumerate')[0];assert '.write_'not in prefix and 'open(p,\'w'not in prefix
ns={'__file__':str(D/'npt_full_gradient_v1.py')};exec(compile(prefix,str(p),'exec'),ns)
def get(k,z=ns):
 if k in z:return z[k]
 return get(k,z['ns'])
initial,blocks,evaluate,spectral,cond,npt,q,lam=[get(k)for k in ['initial','blocks','evaluate','spectral','cond','npt','q','lam']];R=ns['R'];old=json.load(open('campaign-code/theory424/analytic/npt-full-population-output-v1.json'))['best'];state=[[matrix(A)for A in row]for row in initial]
r,k,j=old['target'];state[r][k][j,j]+=QQ(old['h']);r,k,j=old['reference'];state[r][k][j,j]-=QQ(old['h']);E,P=cond(state);assert(P/E-R(old['ratio'])).contains_zero()
raw_mass=sum(A.trace()for ar in state for A in ar);state=[[A/raw_mass for A in ar]for ar in state];E,P=cond(state);assert (P/E-R(old['ratio'])).contains_zero();assert sum(A.trace()for ar in state for A in ar)==1
S=[A+B for A,B in zip(state[0],state[1])];logs=[[spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows())for A in state[r]]for r in range(2)];grad=[]
for r in range(2):
 pr=q if r==0 else 1-q;row=[]
 for k,A in enumerate(state[r]):
  G=lam*(A-matrix.diagonal(AA,A.diagonal()))+A-pr*S[k];lr=logs[r][k]
  gp=lam*(lr-matrix.diagonal(R,lr.diagonal()))+(1-pr)*(lr-logs[1-r][k])+spectral(A,G)[1]
  ge=lr-matrix.diagonal(R,[R(27*pr*z).log()for z in S[k].diagonal()])+R(QQ(27)/pr).log()*matrix.identity(R,A.nrows())
  # lr=log(A)+log(27/pr). Hence remove thatshift and subtractlog(pr*S).
  ge=lr-R(QQ(27)/pr).log()*matrix.identity(R,A.nrows())-matrix.diagonal(R,[R(pr*z).log()for z in S[k].diagonal()])
  row.append((E*gp-P*ge)/(E*E))
 grad.append(row)
mu=sum(A.trace()for row in grad for A in row)/54;grad=[[A-mu*matrix.identity(R,A.nrows())for A in row]for row in grad]
dirs=[[matrix(AA,[[-QQ((z.center()*10**8).round())/10**8 for z in row]for row in A.rows()])for A in rr]for rr in grad];tr=sum(A.trace()for rr in dirs for A in rr)/54;dirs=[[A-tr*matrix.identity(AA,A.nrows())for A in rr]for rr in dirs]
der=sum((G*H.change_ring(R)).trace()for gr,hr in zip(grad,dirs)for G,H in zip(gr,hr));assert der.upper()<0
rejected=[];selected=None
for power in range(5,19):
 h=QQ(1)/10**power;changed=[[A+h*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dirs)]
 if not all(A.trace()>0 and A.det()>0 for ar in changed for A in ar):rejected.append(dict(h=str(h),guard='positivity'));continue
 minors=npt(changed)
 if not any(x<0 for x in minors):rejected.append(dict(h=str(h),guard='NPT'));continue
 ee,pp=cond(changed);gain=P/E-pp/ee
 if gain.lower()<=0:rejected.append(dict(h=str(h),guard='decrease'));continue
 assert sum(A.trace()for ar in changed for A in ar)==1
 hh=h/100;ep,ppp=cond([[A+hh*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dirs)]);em,pmm=cond([[A-hh*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dirs)]);fd=(ppp/ep-pmm/em)/(2*hh)
 selected=dict(step=str(h),conditional_entropy=str(ee),production=str(pp),quotient=str(pp/ee),gain=str(gain),NPT_minors=[str(R(x))for x in minors],symmetric_difference=str(fd),derivative=str(der));break
assert selected
out=dict(schema='Theory425ActualConditionalNPTFullGradient-v1',status='PASS-CERTIFIED-SIMULTANEOUS-DESCENT',receiver='Actual424best54statein M27 directsum M27, q2/5 lambda17/10, originalL81constantfield',input_quotient=str(P/E),inherited_raw_mass=str(raw_mass),normalization='Divideallblocksbytheexactinheritedmassbeforederivatives. ConditionalD_EandEParebothhomogeneous,soinheritedconditionalquotientisunchanged; rawfunctionalwasnotatrace1state.',step=selected,rejected=rejected,trace_exact=True,gradient_real_tangent_dimension=1457,full_gradient_explanation='Allrho,logrho,GρandDlogρGρremaininactualthree2x2+21singletondecompositionpercorner. Every offblock/imaginaryHermitiandirection pairs tozero withthegradient. Thefulltraceprojected gradient isthereforecomputed; thisdoesnotimplyhigherorderstationarity.',rational_direction=[[[list(map(lambda x:str(QQ(x)),row))for row in A.rows()]for A in ar]for ar in dirs],entropy_gradient='logA_r-log(p_r diag(A_0+A_1))',production_gradient='G^*log(rho/sigma_fixed)+Dlog_rho[G rho], withbothresetcorners retained',input_prefix_pin=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_prefix_end='for ix,target in enumerate',full_module_imported=False,top_level_writes_excluded=True),source='2609.15902v1 finiteconditionalentropyandBKMFrechetlogmechanism',remaining='Conditionalquotientstationarity, globalNPTminimum,PPTboundary,allspatialvariations,offdiagonalM54extension,sharpcMLSI,originalsmooth/Floermetricandphysicalclockremain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'npt-full-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fullgradient',out['input_quotient'],selected)
