from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('q','t','v','b','c'));q,t,v,b,c=R.gens();K=R.fraction_field();rows=[]
for m in [2,3,4]:
 T=zero_matrix(K,m)
 for i in range(m-1):T[i+1,i]=1
 T[0,m-1]=v
 A=q*(t*identity_matrix(K,m)-T);C=b*identity_matrix(K,m)-c*T;f=v-t**m;g=b-c*t;e0=vector(K,[1]+[0]*(m-1));last=vector(K,[0]*(m-1)+[1]);mu=vector(K,[t**j for j in range(m)]);U=vector(K,[t**(m-1-j)for j in range(m)]);V=zero_matrix(K,m)
 for j in range(m):
  for i in range(j):V[i,j]=t**(j-1-i)
 d1=block_matrix([[A,C]]);d2=block_matrix([[C],[-A]]);k1=matrix(K,[[f,g]]);k2=matrix(K,[[-g],[f]])
 i0=matrix(K,m,1,list(e0));i1=block_matrix([[matrix(K,m,1,list(-U/q)),matrix(K,m,1,list(-c*e0/q))],[zero_matrix(K,m,1),matrix(K,m,1,list(e0))]]);i2=matrix(K,m,1,list(U/q))
 p0=matrix(K,1,m,list(mu));p1=block_matrix([[matrix(K,1,m,list(-q*last)),matrix(K,1,m,list(-c*last))],[zero_matrix(K,1,m),matrix(K,1,m,list(mu))]]);p2=matrix(K,1,m,list(q*last))
 h0=block_matrix([[-V/q],[zero_matrix(K,m)]]);h1=block_matrix([[zero_matrix(K,m),V/q]])
 checks={'d_squared':d1*d2==0,'inclusion_degree1':d1*i1==i0*k1,'inclusion_degree2':d2*i2==i1*k2,'projection_degree1':p0*d1==k1*p1,'projection_degree2':p1*d2==k2*p2,'retract_degree0':p0*i0==1,'retract_degree1':p1*i1==identity_matrix(K,2),'retract_degree2':p2*i2==1,'homotopy_degree0':d1*h0==identity_matrix(K,m)-i0*p0,'homotopy_degree1':d2*h1+h0*d1==identity_matrix(K,2*m)-i1*p1,'homotopy_degree2':h1*d2==identity_matrix(K,m)-i2*p2}
 assert all(checks.values()),checks
 rows.append(dict(m=m,actual_receiver=m in [2,3],maps={name:[list(map(str,r))for r in mat]for name,mat in [('i0',i0),('i1',i1),('i2',i2),('p0',p0),('p1',p1),('p2',p2),('h0',h0),('h1',h1)]},checks=checks))
out=dict(schema='Theory423SameWActualPuncturedChainComparisons-v1',status='PASS',source='2102.05016v3 finiteperfectresolution/Atiyahhomotopyinvariance, with2609.34822naturalcontractionstep; receiverformulasproveddirectly',historical_correction='Theory409 alreadyconstructsall6actualA2/A3completedcoordinates andnormalizationmodules. Thesearecompletedinputs andnotordinarynodes.422genericnodefactorization isdistinctguardedmodel.',receiver='ActualsameWcompletedA_m=k[[r,rk,k^m,k^(m+1)]]⊂B=k[[r,k]], m2fourpoints,m3twopoints',universal_ring='Q[q,t,v,b,c,1/q]',matrix_resolution='A=q(tI-T),C=bI-cT, d1=[A,C],d2=[C;-A],T^m=vI',koszul='f=v-t^m,g=b-c*t; k1=[f,g],k2=[-g;f]',actual_r_open={'q':'r','t':'u/r','v':'v','b':'s','c':'v','first_operator':'A=uI-rT','second_operator':'C=sI-vT'},actual_v_open={'q':'v','t':'s/v','v':'v','b':'u','c':'r','first_operator':'C=sI-vT','second_operator':'A=uI-rT','orientation':'SwapthetwoF1blocks andnegateF2 toidentifyoriginalmatrixKoszul'},rows=rows,conclusion='Explicitstrictchainretractionandhomotopyconnectactualrankmcompletedresolutions tosmoothrankoneKoszulcomplexes onr≠0andv≠0. Theseopenscoverpuncturednormalizationneighborhood; r=v0isretainednonfreepoint.',guards=['Completedformalactualcoordinates, notyetfinitealgebraicCechcover','q mustbeunit; atq0theformula isinvalid','m4changedvalidsymbolictest isnotanotheractualWstalk','GlobalExt/d2requiresconductor-sheet/eightdoublepoint overlaps andCech cocycles'],remaining='Assemblealgebraicglobalcoverandinter-sheetchainmaps; computeactualglobalExt,d2,Atiyah/reducedsemiregularity andall16directions.',automatic_promotions=0)
(D/'same-W-chain-overlap-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'r/v actual overlaps and homotopies')
