"""Actual Work2 spatial energy coupled to the unchanged54-state NPT source."""
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent;src=Path('campaign-code/theory401/analytic/coupled_npt_v1.py').read_text().split('# New simultaneous')[0];ns={'__file__':str(D/'npt_work2_spatial_v1.py')};exec(compile(src,'actualNPTdefinitions','exec'),ns)
QQ,AA,R,matrix=ns['QQ'],ns['AA'],ns['R'],ns['matrix'];blocks=ns['blocks'];tm=ns['tm'];old=ns['olddirs'];tangent=ns['tangent'];spectral=ns['spectral'];q=ns['q'];lam=ns['lam'];enc=ns['enc'];names=[('population',j)for j in range(3)]+[('coupling',r,j)for r in range(2)for j in range(3)];Hs=[tangent(n)for n in names];sg=[1 if ns['evaluate'](tm,H)[1].lower()>0 else-1 for H in Hs]
for r in range(2):
 for k,(ids,A)in enumerate(blocks[r]):blocks[r][k]=(ids,A+tm*old[r][k]-QQ(1)/1000*sum((sg[j]*Hs[j][r][k]for j in range(9)),matrix(AA,A.nrows())))
prev=json.load(open('campaign-code/theory403/analytic/angular-continuation-output-v1.json'))
for step in prev['finite_changed_steps']:
 for r in range(2):
  for k,(ids,A)in enumerate(blocks[r]):blocks[r][k]=(ids,A+QQ(step['step'])*sum((step['directions'][j]*Hs[j][r][k]for j in range(9)),matrix(AA,A.nrows())))
L=matrix(QQ,[[QQ(v)for v in row]for row in json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance']]);f=[1,-1]+[0]*79;energy=sum(QQ(f[i])*L[i,j]*f[j]for i in range(81)for j in range(81))/81;assert energy>0
H=Hs[0];rows=[]
for s in [QQ(1)/1000,QQ(1)/500,QQ(1)/200]:
 data={}
 for tag in [-1,0,1]:
  As=[[A+s*tag*H[r][k]for k,(_,A)in enumerate(blocks[r])]for r in range(2)];logs=[];d=R(0);ip=R(0);floor=min(e for br in As for A in br for e in A.eigenvalues());assert floor>0
  for r in range(2):
   ll=[]
   for k,A in enumerate(As[r]):
    logA=spectral(A,matrix(AA,A.nrows()))[0];ll.append(logA);logrel=logA+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R);G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R);d+=(Ar*logrel).trace();ip+=(G*logrel).trace()
   logs.append(ll)
  pt=[]
  for r in range(2):
   C=matrix(AA,3)
   for ii in range(3):
    ix=10*ii;kk=next(kk for kk,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][kk][0].index(ix);C[ii,ii]=As[r][kk][pos,pos]
   for kk,(ii,jj)in enumerate(ns['pairs']):C[ii,jj]=C[jj,ii]=As[r][kk][0,1]
   pt.append(min(C.eigenvalues()))
  assert min(pt)<0
  data[tag]=(As,logs,d,ip,floor,pt)
 totalD=(data[-1][2]+data[1][2]+79*data[0][2])/81;totalIp=(data[-1][3]+data[1][3]+79*data[0][3])/81;space=R(0)
 for i in range(81):
  for j in range(i+1,81):
   if L[i,j]==0 or f[i]==f[j]:continue
   ai,li=data[f[i]][:2];aj,lj=data[f[j]][:2]
   space+=-R(L[i,j])/81*sum(((ai[r][k]-aj[r][k]).change_ring(R)*(li[r][k]-lj[r][k])).trace()for r in range(2)for k in range(len(ai[r])))
 ratio=(totalIp+space)/totalD;baseline=data[0][3]/data[0][2];assert space.lower()>0
 rows.append(dict(amplitude=str(s),original_Work2_energy=str(energy),spatial_production=enc(space),full_quotient=enc(ratio),constant_quotient=enc(baseline),increase_certified=ratio.lower()>baseline.upper(),positive_floor=enc(min(data[tag][4]for tag in data)),partial_transpose_minima={str(tag):[enc(x)for x in data[tag][5]]for tag in data}))
out=dict(schema='Theory404ActualWork2PinchingSpatialProbe-v1',automatic_promotions=0,checks=rows,receiver='Actual81stateL81 spatialgenerator tensoredwith unchangedfinite54statepinching/reset, originalfixedreference and403continuedpositivecenter.',new_operand='Explicit f=delta0-delta1 has meanzeroand exactoriginalL81energy; its nonconstantdensity variations have fullspatialentropyproduction computed, not aconstantmode approximation.',guards=['This actual finiteWork2 spatialreceiver stillrequires acomparison tooriginalsmooth angularmetric/core; noall-direction spatialstationarity orglobaloptimum.','Positiveancillastate andnormalizedspatialtrace areexplicit; originalpinchingfixedalgebra isnotcollapsed.'],native_ports=0)
(D/'npt-work2-spatial-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three changedpositive states and exactoriginalWork2 spatialenergy')
