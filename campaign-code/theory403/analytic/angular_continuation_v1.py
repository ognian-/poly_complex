"""Continuation outside the old tiny box on the literal finite NPT receiver.
The common spatial formula is separately typed and retains its actual B.
"""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory401/analytic/coupled_npt_v1.py').read_text().split('# New simultaneous')[0]
ns={'__file__':str(D/'angular_continuation_v1.py')};exec(compile(src,'completed-actual-receiver-definitions','exec'),ns)
QQ,AA,R,matrix=ns['QQ'],ns['AA'],ns['R'],ns['matrix'];blocks=ns['blocks'];old=ns['olddirs'];tm=ns['tm'];tangent=ns['tangent'];evaluate=ns['evaluate'];enc=ns['enc']
names=[('population',j)for j in range(3)]+[('coupling',r,j)for r in range(2)for j in range(3)];Hs=[tangent(n)for n in names]
# Completed402 center, needed as an input to new continuation.
signs=[1 if evaluate(tm,H)[1].lower()>0 else -1 for H in Hs]
for r in range(2):
 for k,(inds,A)in enumerate(blocks[r]):blocks[r][k]=(inds,A+tm*old[r][k]-QQ(1)/1000*sum((signs[j]*Hs[j][r][k]for j in range(9)),matrix(AA,A.nrows())))
def pt_min():
 vals=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(inds,A)in enumerate(blocks[r])if ix in inds);pos=blocks[r][k][0].index(ix);C[i,i]=blocks[r][k][1][pos,pos]
  for k,(i,j)in enumerate(ns['pairs']):C[i,j]=C[j,i]=blocks[r][k][1][0,1]
  vals.append(min(C.eigenvalues()))
 return vals
rows=[]
for it in range(6):
 grads=[evaluate(QQ(0),H)[1]for H in Hs]
 assert all(not x.contains_zero()for x in grads)
 sg=[1 if g.lower()>0 else -1 for g in grads]
 directions=[[sum((-sg[j]*Hs[j][r][k]for j in range(9)),matrix(AA,A.nrows()))for k,(_,A)in enumerate(br)]for r,br in enumerate(blocks)]
 before=evaluate(QQ(0),directions);step=QQ(1)/100
 while True:
  try:after=evaluate(QQ(0),directions,step)
  except AssertionError:step/=2;continue
  if after[0].upper()<before[0].lower():break
  step/=2
  assert step>QQ(1)/10**10
 for r in range(2):
  for k,(inds,A)in enumerate(blocks[r]):blocks[r][k]=(inds,A+step*directions[r][k])
 p=pt_min();assert min(p)<0
 rows.append(dict(iteration=it+1,step=str(step),directions=[-s for s in sg],before=enc(before[0]),after=enc(after[0]),positive_floor=enc(after[2]),partial_transpose_minima=[enc(x)for x in p],NPT_preserved=True))
out=dict(schema='Theory403ActualAngularAndCoupledContinuation-v1',
 actual_NPT_receiver='Same54-dimensional pinching/reset receiver q2/5,lambda17/10; six new simultaneous nine-direction steps beyond the402 radius1e-18 cube.',
 finite_changed_steps=rows,
 spatial_operator='On the original compact smooth metric probability carrier, take B=Psi(Ageom+c)-Psi(c) entrywise, plus the unchanged finite pinching generator Lp. Domain Dom(B) tensorM3, smooth matrix functions form a common invariant core; finiteLp is bounded. No substitute Fourier diagonalization is made.',
 actual_nonconstant_family='rho_s(x)=exp(i s f(x)T) A exp(-i s f(x)T), fixed rational original centerA, fixedsigma; real smooth mean-zerof and constant HermitianT. H=i f[T,A], K=-f²[T,[T,A]], L H=i(Bf)[T,A]+f Lp(i[T,A]). All belong to the actual smooth core.',
 quotient_derivatives='Dprime=integral Tr H(logA-logsigma)=0. Iprime=0. Dsecond=integral Tr(K(logA-logsigma)+H Dlog_A[H]). Isecond=integral Tr((LpK)(logA-logsigma)+2(LpH)Dlog_A[H]+(LpA)(Dlog_A[K]+D²log_A[H,H])) +2 E_B(f,f)Tr(H0 Dlog_A[H0]), H0=i[T,A]. Qsecond=(Isecond D-I Dsecond)/D².',
 full_receiver_guard='These formulas write the full nonconstant direction on the actual spectral domain and expose two exact scalar operands integral f² and E_B(f,f). The new finite NPT path does not compute those original geometric energies or establish a common state/core map. No spatial stationary point or global optimum follows.',
 source='2609.15902 BKM Frechet log calculus executed with the original fixed reference and actual nonlocal B; denominators and second-order state variation retained.',
 automatic_promotions=0,native_ports=0)
(D/'angular-continuation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Six actual positiveNPT descent steps outside old box; full original spatial derivative formula')
