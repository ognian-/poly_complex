from pathlib import Path
from sage.all import matrix,vector,QQ,PolynomialRing,AA
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);Ar=ns['Ar'];B=Ar*matrix.diagonal(QQ,[1+QQ(i%3)/5 for i in range(324)])
p=json.load(gzip.open('campaign-code/theory388/integral-history/work2-neighbourhood-samples-v2.json.gz','rt'))['points'];old=json.load(gzip.open('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz','rt'))['points'];q0,q1=old[1],p[4];maps=[{tuple(x['integer_periods']):x for x in q['sector_metrics']}for q in[q0,q1]];winner=tuple(q0['sector_metrics'][q0['best_indices'][0]]['integer_periods']);R=PolynomialRing(QQ,'t');t=R.gen()
def affine(v,w):return[R(a)+(QQ(b)-a)*t for a,b in zip(map(QQ,v),map(QQ,w))]
rad=affine([q0['radius']['feasible_radius']],[q1['radius']['feasible_radius']])[0];cert=[]
for n in sorted(maps[0]):
 us=affine(maps[0][n]['scaled_minimizer'],maps[1][n]['scaled_minimizer']);ls=affine(maps[0][n]['equality_multipliers'],maps[1][n]['equality_multipliers']);grad=[2*us[i]+sum(B[j,i]*ls[j]for j in range(B.nrows()))for i in range(324)];ineq=[]
 for i,u in enumerate(us):
  ineq.extend([(rad-u,'upper-bound',i),(rad+u,'lower-bound',i)])
  if u==rad:ineq.append((-grad[i],'upper-KKT',i))
  elif u==-rad:ineq.append((grad[i],'lower-KKT',i))
  else:assert grad[i]==0
 bounds=[]
 for f,kind,i in ineq:
  assert f(0)>=0 and f(1)>=0
  if f.degree()==1 and f[1]<0:bounds.append((-f[0]/f[1],kind,i,str(f)))
 upper=min(bounds)if bounds else None
 cert.append({'period':n,'energy':str(sum(u*u for u in us)),'continuation_upper':None if upper is None else str(upper[0]),'first_constraint':upper,'u':us})
wc=next(c for c in cert if c['period']==winner);we=R(wc['energy']);allupper=min((QQ(c['continuation_upper']),c['period'],c['first_constraint'])for c in cert if c['continuation_upper']is not None);assert allupper[0]>1
roots=[]
for c in cert:
 if c['period']==winner:continue
 gap=R(c['energy'])-we
 for a,m in gap.roots(AA):
  if a>1:roots.append({'root':str(a),'root_exact_minpoly':str(a.minpoly()),'period':c['period'],'inside_both_KKT_regions':a<=QQ(c['continuation_upper'])and a<=QQ(wc['continuation_upper'])})
# Choose a NEW rationalpoint beyondtheoldinterval butinsideallactivefaces andcheckall105gaps.
newt=(1+allupper[0])/2;gaps=[(R(c['energy'])-we)(newt)for c in cert if c['period']!=winner];assert min(gaps)>0
first_t=allupper[0];failed=allupper[2];fp=R(failed[3]);hostilet=first_t+QQ(1)/100;assert fp(hostilet)<0
# RetainedmarkedjumpCMprofile isexactpolynomial onthefirstcontinuationsegment.
profiles=json.load(gzip.open('campaign-code/theory388/integral-history/work2-wall-full-profiles-v1.json.gz','rt'))['marked_parametric_profiles'][1];cm=R(profiles['Cayley_Menger_polynomial']);gram=R(profiles['Gram_determinant_polynomial']);assert cm==-4*gram and gram(newt)>0
out={'schema':'Theory389Work2ActiveContinuation-v1','parameter':'a=113/250+t/100000,b=(83−48a)/131; priorcertified0<=t<=1','inherited105_sector_KKT_interval_right':str(first_t),'new_test_parameter':str(newt),'new_exact105_inherited_sector_winner_gap_minimum':str(min(gaps)),'winner_own_KKT_upper':wc['continuation_upper'],'first_losing_certificate':{'period':allupper[1],'kind':failed[1],'coordinate':failed[2],'slack':failed[3]},'hostile_parameter':str(hostilet),'hostile_slack':str(fp(hostilet)),'secondary_tie_candidates':roots,'accepted_secondary_transition':False,'new_global_primary_sector_enumeration':False,'marked_CM_at_newpoint':str(cm(newt)),'marked_Gram_at_newpoint':str(gram(newt)),'full_period_jump':profiles['all85_marked_period_jump'],'actual_compact_attachment_jump':0,'conclusion':'ThefirstnewrightcontinuationeventisoneexplicitKKTactiveconstraint, notanacceptedsecondarywinnercrossing. Exact105inheritedsectorcertificatesextendtothatendpoint andanewrationalinteriorpoint retainsstrictwinner amongthem. Newlyfeasibleprimarysectors outsideoldneighborhood havenotbeenenumerated, soglobalcontinuation ispending. Polynomialtieextrapolationsoutsideactivevalidityremainrejected.','next_exact_test':'Pivot the named firstloss activecoordinate, recomputeitsadjacentQPcell, thencompareall105 andnewlyfeasibleprimarysectors. Do not usepolynomialroots beyondtheactivecell asphaseboundaries.','automatic_promotions':0}
# Fullpolynomialsforreview without324-coordinatevectorsduplicated.
out['all105_continuation_profiles']=[{k:v for k,v in c.items()if k!='u'}for c in cert]
(D/'work2-active-continuation-v1.json').write_text(json.dumps(out,default=str,indent=2,sort_keys=True)+'\n');print('allupper',first_t,'newt',newt,'roots',len(roots),'accepted',[r for r in roots if r['inside_both_KKT_regions']])
