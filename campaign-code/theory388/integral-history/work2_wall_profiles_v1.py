from pathlib import Path
import json,gzip,hashlib
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows,C=[ns[k]for k in('A','Ar','rows','C')];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
p=json.load(gzip.open(D/'work2-neighbourhood-samples-v2.json.gz','rt'))['points'];old=json.load(gzip.open('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz','rt'))['points'];pp=[p[1],old[1],p[4]];aa=[-QQ(1)/100000,QQ(0),QQ(1)/100000];R=PolynomialRing(QQ,'t');t=R.gen()
def affine(x,y):return[R(a)+(b-a)*t for a,b in zip(x,y)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def qmin(q):
 vals=[(q(0),QQ(0)),(q(1),QQ(1))]
 if q.degree()==2 and q[2]>0:
  u=-q[1]/(2*q[2]);
  if 0<u<1:vals.append((q(u),u))
 return min(vals)
out=[];jump_profiles=[]
for k in[0,1]:
 q0,q1=pp[k:k+2];M=[{tuple(z['integer_periods']):z for z in q['sector_metrics']}for q in[q0,q1]];assert set(M[0])==set(M[1]);nn=tuple(q0['sector_metrics'][q0['best_indices'][0]]['integer_periods']);assert nn==tuple(q1['sector_metrics'][q1['best_indices'][0]]['integer_periods']);wu=affine(list(map(QQ,M[0][nn]['scaled_minimizer'])),list(map(QQ,M[1][nn]['scaled_minimizer'])));upper=dot(wu,wu);rr=affine([QQ(q0['radius']['feasible_radius'])],[QQ(q1['radius']['feasible_radius'])])[0];cert=[]
 for n in sorted(M[0]):
  u=[vector(QQ,m[n]['scaled_minimizer'])for m in M];l=[vector(QQ,m[n]['equality_multipliers'])for m in M];mu=[-2*u[i]-B.transpose()*l[i]for i in[0,1]];ll=affine(*l);muu=affine(*mu);pen=affine([sum(abs(v)for v in mu[0])],[sum(abs(v)for v in mu[1])])[0];bp=affine([QQ(q0['radius']['periods'][i])-n[i]for i in rows],[QQ(q1['radius']['periods'][i])-n[i]for i in rows]);qv=[sum(B[j,i]*ll[j]for j in range(B.nrows()))+muu[i]for i in range(324)];lower=-dot(qv,qv)/4-dot(ll,bp)-rr*pen;gap=lower-upper;val,where=qmin(gap);assert n==nn or val>0
  if n==nn:assert gap==0
  su=affine(*u);actual=dot(su,su);cert.append({'period':n,'energy_lower':str(lower),'energy_feasible_upper':str(actual),'exact_affine_KKT_energy':lower==actual,'winner_gap_lower':str(gap),'minimum_gap':str(val),'argmin':str(where),'secondary_transition_equation':str(actual-upper)+'=0'if actual==lower else'active-set refinement required for this nonwinning exact energy'})
 # Exactparametricmarkedjumpfromleftlimitingwinner.
 left=old[0]if k==1 else p[0];ln=tuple(left['sector_metrics'][left['best_indices'][0]]['integer_periods']);j0=vector(QQ,M[0][nn]['scaled_minimizer'])-vector(QQ,M[0][ln]['scaled_minimizer']);j1=vector(QQ,M[1][nn]['scaled_minimizer'])-vector(QQ,M[1][ln]['scaled_minimizer']);per=B*j0;assert B*j1==per;h=B.transpose()*(B*B.transpose()).solve_right(per);v0=j0-h;v1=j1-h;vs=affine(v0,v1);gv=dot(vs,vs);mn,arg=qmin(gv);assert mn>0;gh=h*h;cm=-4*gh*gv
 # Fulloriginalmarkedattachment actualcompactcolumn pi=e0.
 allper=A*vector(QQ,[v*ww for v,ww in zip(j0,w)]);assert list(allper[-4:])==[0]*4
 jump_profiles.append({'a_interval':list(map(str,aa[k:k+2])),'a_parameter':'a=a0+(a1−a0)t; b=(83−48a)/131','all85_marked_period_jump':list(map(str,allper)),'harmonic_norm_squared':str(gh),'vertical_norm_squared_polynomial':str(gv),'vertical_positive_minimum':str(mn),'Cayley_Menger_polynomial':str(cm),'Gram_determinant_polynomial':str(gh*gv),'factorproof':'hperpendicularv(t), Bh=periodjump, Bv=0. detGram(jump,v)=||h||²||v||²; CM=-4detGram.','original_attachment_compact_log_column':[1,0,0,0],'actual_attachment_period_jump':0,'retained_observer':'v(t) pairswithjumpas||v(t)||²>0, whileannihilatingharmonicquotient. Thisretainedobserverdetectsdatakilledbycompactattachment.','equal_metric_different_period_pair':{'segments':'(0,h),(0,−h)','squared_distance':str(gh),'periods':[list(map(str,per)),list(map(str,-per))],'period_different':True}})
 out.append({'a_interval':list(map(str,aa[k:k+2])),'wall_radius':str(rr),'all105_sector_certificates':cert,'wall_winner_energy':str(upper),'all_gaps_strict_except_self':True,'nonwinning_exact_energy_count':sum(c['exact_affine_KKT_energy']for c in cert)})
sector=[]
for j in[0,3]:
 L,W,Rr=[{tuple(z['integer_periods'])for z in p[i]['sector_metrics']}for i in range(j,j+3)];sector.append({'da':p[j]['da'],'left':len(L),'wall':len(W),'right':len(Rr),'wall_exclusive_labels':len(W-L-Rr),'left_right_intersection':len(L&Rr),'wall_equal_disjoint_union':W==L|Rr and not L&Rr})
(D/'work2-wall-full-profiles-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory388Work2WholeWallAndMarkedProfiles-v1','whole_wall_certificates':out,'marked_parametric_profiles':jump_profiles,'sector_label_audit':sector,'interpretation':'Noindividuallywall-exclusiveperiodlabelsoccurinthisneighbourhood. Wall-onlycoexistencedirections refer tospanofthedisjoint24and81sectorfamilies onwall,notnewlabels.','automatic_promotions':0}).encode(),mtime=0));print('wholewall105+105 exactwinner; parametricCM factors; wall-exclusivelabels0')
