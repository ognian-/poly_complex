"""First global primary sector crossing on the exact original weighted receiver."""
from sage.all import *
from sage.numerical.mip import MixedIntegerLinearProgram
from pathlib import Path
from itertools import product
import json,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R)
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
old=json.load(open(R/'campaign-code/theory431/integral-history/work2-extension-output-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();period=vector(P,old['full85_periods']);rad=P(old['radius']);assert rad.degree()<=1
lo=QQ(59)/100;hi=QQ(3)/5;n0=old['integer_periods'];r0=rad[0];r1=rad[1];ys=list({tuple(z['dual']):vector(QQ,z['dual'])for z in old['all_sector_duals']}.values());norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*rad)(lo),(period[i]-norms[i]*rad)(hi))),floor(max((period[i]+norms[i]*rad)(lo),(period[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
assert prod(map(len,boxes))<100000
sectors=[list(z)for z in product(*boxes)if sum(z[:81])==0];excluded=[];crossings=[]
for nn in sectors:
 if nn==n0:continue
 cap=min([QQ(z['first_feasible_parameter'])for z in crossings]+[hi])
 found=next((y for y in ys if min((y*(period-vector(ZZ,nn))-rad)(lo),(y*(period-vector(ZZ,nn))-rad)(cap))>=0),None)
 if found is None:
  sep=MixedIntegerLinearProgram(maximization=True,solver='PPL');yv=sep.new_variable(nonnegative=False);tv=sep.new_variable(nonnegative=True)
  for ci in range(324):
   expr=sum(B[j,ci]*yv[j]for j in range(len(rows)));sep.add_constraint(tv[ci]>=expr);sep.add_constraint(tv[ci]>=-expr)
  sep.add_constraint(sum(tv[ci]for ci in range(324))<=1)
  sep.add_constraint(sum((period[i](lo)-nn[i])*yv[j]for j,i in enumerate(rows))>=rad(lo))
  sep.set_objective(sum((period[i](cap)-nn[i])*yv[j]for j,i in enumerate(rows)));sep.solve();zz=sep.get_values(yv);yn=vector(QQ,85)
  for j,i in enumerate(rows):yn[i]=QQ(zz.get(j,0))
  gap=yn*(period-vector(ZZ,nn))-rad
  if gap(cap)>=0:found=yn;ys.append(yn)
 if found is not None:
  excluded.append(dict(integer_periods=nn,dual=list(map(str,found)),gap=str(found*(period-vector(ZZ,nn))-rad),valid_through=str(cap)));continue
 lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');v=lp.new_variable(nonnegative=False);sv=v[324];lp.add_constraint(sv>=lo);lp.add_constraint(sv<=hi)
 for j in range(324):lp.add_constraint(v[j]<=r0+r1*sv);lp.add_constraint(v[j]>=-r0-r1*sv)
 for j,i in enumerate(rows):lp.add_constraint(sum(B[j,k]*v[k]for k in range(324))==period[i][0]+period[i][1]*sv-nn[i])
 lp.set_objective(sv)
 try:
  wall=QQ(lp.solve());sol=lp.get_values(v);u=vector(QQ,[sol.get(i,0)for i in range(324)]);assert A*vector(QQ,[w[i]*u[i]for i in range(324)])==vector(QQ,[p(wall)for p in period])-vector(ZZ,nn)
 except Exception as e:raise RuntimeError('Unexcluded sectorLP failed',nn,str(e))
 # Radius dual at its first feasible point. Optimize at lo, with equality atwall.
 dl=MixedIntegerLinearProgram(maximization=True,solver='PPL');yy=dl.new_variable(nonnegative=False);tt=dl.new_variable(nonnegative=True)
 for ci in range(324):
  expr=sum(B[j,ci]*yy[j]for j in range(len(rows)));dl.add_constraint(tt[ci]>=expr);dl.add_constraint(tt[ci]>=-expr)
 dl.add_constraint(sum(tt[ci]for ci in range(324))<=1)
 dl.add_constraint(sum((period[i](wall)-nn[i])*yy[j]for j,i in enumerate(rows))==rad(wall))
 dl.set_objective(sum((period[i](lo)-nn[i])*yy[j]for j,i in enumerate(rows)));dl.solve();z=dl.get_values(yy);y=vector(QQ,85)
 for j,i in enumerate(rows):y[i]=QQ(z.get(j,0))
 gap=y*(period-vector(ZZ,nn))-rad;assert gap(wall)==0 and gap(lo)>0 and gap[1]<0 and sum(abs(x)*w[i]for i,x in enumerate(A.T*y))==1
 ys.append(y)
 crossings.append(dict(integer_periods=nn,first_feasible_parameter=str(wall),primary_dual=list(map(str,y)),gap=str(gap),scaled324_at_crossing=list(map(str,u))));(D/'work2-crossing-checkpoint-v1.json').write_text(json.dumps(crossings,indent=2,default=int)+'\n');print('CROSSING',float(wall),list(nn[-4:]),flush=True)
assert crossings
wall=min(QQ(z['first_feasible_parameter'])for z in crossings);tied=[z for z in crossings if QQ(z['first_feasible_parameter'])==wall]
# Existing secondary leastnorm lowerbound is needed only on changedinterval.
GG=(B*B.T).inverse();uold=vector(P,old['scaled324']);E=uold*uold;secondary=[]
for nn in sectors:
 if nn==n0:continue
 rr=vector(P,[period[i]-nn[i]for i in rows]);g=rr*GG*rr-E;points=[lo,wall]
 if g.degree()==2 and g[2]>0 and lo<-g[1]/(2*g[2])<wall:points.append(-g[1]/(2*g[2]))
 minimum=min(g(x)for x in points);assert minimum>0,(nn,str(g),str(minimum));secondary.append(dict(integer_periods=nn,gap=str(g),minimum=str(minimum)))
# The old localKKT certificates hold untilthiswall.
lm=vector(P,old['multipliers']);act=[tuple(x)for x in old['active_bounds']];grad=2*uold+B.T*lm
assert all((rad-sg*uold[i])(a)>=0 for i in range(324)for sg in[-1,1]for a in[lo,wall]);assert all(sg*grad[i](a)<=0 for i,sg in act for a in[lo,wall])
out=dict(schema='Theory432ActualWork2FirstSectorWall-v1',status='PASS',first_primary_crossing=str(wall),first_primary_crossing_approx=float(wall),old_lexicographic_winner_through_wall=True,old_sector=n0,old_radius=str(rad),sector_count=len(sectors),excluded_through_three_fifths=excluded,crossing_candidates=crossings,tied_new_sectors=tied,strict_secondary_gaps=secondary,full85_periods=list(map(str,period)),guard='Exact first sector crossing after59/100, with old global certificates before59/100 inherited. Oldsecondary winner persists atwall. Successor primaryprimal andsecondary optimization separately required.',automatic_promotions=0)
(D/'work2-wall-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS wall',wall,float(wall),'tied',len(tied),'sectors',len(sectors),flush=True)
