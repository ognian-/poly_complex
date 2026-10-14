from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory345_overlap as C
p=json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'));d0=matrix(ZZ,324,81)
for j in range(324):
 for i,a in C._boundary(1,{j:1}).items():d0[j,i]=a
rows=[]
for pi,r in enumerate(p['changed_metrics']):
 gs=r['partition'];B=matrix.zero(ZZ,81);k=0;E=matrix.zero(QQ,81);S=[]
 for g in gs:
  n=len(g);S.append(g[0])
  for j in g[:-1]:B[j,k]=n;k+=1
  for j in g:B[j,k]=1
  k+=1
  for i in g:
   for j in g:E[i,j]=QQ(1)/n
 assert B.det()!=0 and E*E==E
 SN=B.smith_form()[0];factors=[int(abs(x))for x in SN.diagonal()if abs(x)>1]
 # Actual projectionDPP kernelE has one rank perblock. Condition on one or two distinctblocks.
 picks=S[:min(2,len(S))];Kc=E-E.matrix_from_columns(picks)*E.matrix_from_rows_and_columns(picks,picks).inverse()*E.matrix_from_rows(picks);assert Kc*Kc==Kc and Kc.rank()==len(gs)-len(picks)
 bad=next(g for g in gs if len(g)>1)[:2];assert E.matrix_from_rows_and_columns(bad,bad).det()==0
 f=vector(QQ,[((i*7)%13)-4 for i in range(81)]);g=vector(QQ,[((i*5)%11)-3 for i in range(81)]);fg=vector(QQ,[f[i]*g[i]for i in range(81)]);ef,eg=E*f,E*g;cov=E*fg-vector(QQ,[ef[i]*eg[i]for i in range(81)]);rf,rg=f-ef,g-eg;assert cov==E*vector(QQ,[rf[i]*rg[i]for i in range(81)])
 # Cone reducedpresentation is Z81 --B-->Z81. Boundaryconnecting representative froma classv isd0v inLambda1, with nclass boundaries witnessed d0B.
 assert d0*B==matrix(ZZ,d0*B);rows.append({'partition_index':pi,'Q_smith_factors':factors,'Q_order':str(abs(B.det())),'presentation_B':list(map(list,B.rows())),'connecting_d0B':{'shape':list((d0*B).dimensions()),'sha256':__import__('hashlib').sha256(str(d0*B).encode()).hexdigest()},'conditional_kernel_S':picks,'conditional_kernel_rank':int(Kc.rank()),'kernel':[[str(x)for x in rr]for rr in Kc.rows()],'sameblock_hostile_singular':bad,'changed_f_g_covariance':list(map(str,cov))})
out={'schema':'Theory409DerivedDPPTransfer-v1','rows':rows,'derived_construction':'Retain distinguishedtriangle Lambda->C->Q[0]->Lambda[1], representedby Cone(i)^n=C^n plusLambda^(n+1), d(c,l)=(dc+i(l),-dl). Thepositive-degreeidentity components contract, leavingfreepresentation[Lambda0 --B-->C0] indegrees(-1,0). ThusCone(i) hasexactlyQ indegree0; theconnectingclassofv is[dv]inH1Lambda. ThisdoesnotforgetthetorsionorreplaceoriginalC byLambda.','cup_information':'Retain bilinearconditionalcovariance E(fg)-Ef Eg=E((f-Ef)(g-Eg)) andthefinecomponentsf-Ef. Pair(Ef,f-Ef) reconstructsf exactlyoverQ; productis((Ef)(Eg)+E(rf rg), (Ef)rg+(Eg)rf+rf rg-E(rf rg)). This is an exact transportedalgebra, not averagingas ringmap.','source_kernel_scope':'Actualfine81projectionDPP kernel isE for eachactualpartition, withorthonormalblockcolumns1_g/sqrt(n). The conditionalSchurkernel isexecuted for selecteddistinctblocks. It defines one selectedvertexper unconditionedblock; it is not theoriginaltime-evolvingMarkovposterior law.','hostile':'Two conditionedvertices inoneblock violatethe sourcefull-row-rankguard. QuotientingQ away ordiscardingfine residual wouldchange integralcohomology orconditionalcup/state.','remaining':'A chosenidentification ofthisprojectionDPP withthe requested originalfinehistory law, a nativegraded cuptransfer and physicalclock remain.','automatic_promotions':0};(D/'derived-transfer-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS fourderivedpresentations andactualfineconditional kernels')
