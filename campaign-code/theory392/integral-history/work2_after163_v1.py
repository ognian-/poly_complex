from pathlib import Path
from fractions import Fraction as Q
from sage.all import matrix,vector,QQ,PolynomialRing
from sage.numerical.mip import MixedIntegerLinearProgram
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows,cochain=[ns[k]for k in('A','Ar','rows','cochain')];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
old=json.load(open('campaign-code/theory391/integral-history/work2-next-breakpoint-v1.json'));e=QQ(old['parameter_interval'][1]);data=json.load(gzip.open(D/'work2-pivot-samples-v1.json.gz','rt'));points=data['points'];sector=old['repaired_sector'];z=next(z for z in points[1]['sector_metrics']if z['integer_periods']==sector);act=[tuple(a)for a in z['active_bounds']];free=[i for i in range(324)if i not in{i for i,_ in act}];P=PolynomialRing(QQ,'t');t=P.gen();R=QQ(363)/6550+t/2620000
rhs0=[]
for tt in[0,1]:
 a=Q(113,250)+Q(tt,100000);b=(83-48*a)/131;f=cochain(a,b);rhs0.append(A*vector(QQ,[QQ(f.get(i,0))for i in range(324)]))
period=vector(P,rhs0[0])+t*vector(P,rhs0[1]-rhs0[0]);rhs=vector(P,[period[i]-sector[i]for i in rows]);BF=B.matrix_from_columns(free);ind=list(BF.transpose().pivots());T=BF.matrix_from_rows(ind);ba=rhs-sum((vector(P,B.column(i))*sg*R for i,sg in act),vector(P,B.nrows()));uf=T.transpose()*(T*T.transpose()).inverse()*vector(P,[ba[i]for i in ind]);u=vector(P,324)
for i,sg in act:u[i]=sg*R
for i,v in zip(free,uf):u[i]=v
assert vector(QQ,[a(282)for a in u])==vector(QQ,z['scaled_minimizer']);prior=vector(P,[P(v)for v in old['u']]);assert vector(QQ,[a(e)for a in u])==vector(QQ,[a(e)for a in prior]);assert A*matrix.diagonal(QQ,w)*u==period-vector(P,sector)
# ExactKKT intervalofthenewface; globalprimaryenumerationisreportedseparately.
lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');v=lp.new_variable(nonnegative=False);tv=v['t'];lp.add_constraint(tv>=282);aff=lambda p:p[0]+p[1]*tv
for i in free:
 lp.add_constraint(aff(u[i])<=aff(R));lp.add_constraint(-aff(u[i])<=aff(R));lp.add_constraint(2*aff(u[i])+sum(B[j,i]*v[j]for j in range(B.nrows()))==0)
for i,sg in act:lp.add_constraint(sg*(2*aff(u[i])+sum(B[j,i]*v[j]for j in range(B.nrows())))<=0)
lp.set_objective(tv);lp.solve();vv=lp.get_values(v);right=QQ(vv['t']);lam=vector(QQ,[vv.get(j,0)for j in range(B.nrows())]);ue=vector(QQ,[a(right)for a in u]);grad=2*ue+B.transpose()*lam;assert all(grad[i]==0 for i in free)and all(sg*grad[i]<=0 for i,sg in act)and max(abs(x)for x in ue)<=R(right)
# EndpointKKTate inheritedboundaryisfeasiblefornewface bycontinuityoftheoldminimizer; midpoint282andrightcertificatesgiveconvexprojectioninterval.
winners=[q['sector_metrics'][q['best_indices'][0]]for q in points];assert winners[0]['integer_periods']==winners[1]['integer_periods'];uw=vector(P,[P(QQ(a))+(t-281)*(QQ(b)-QQ(a))for a,b in zip(winners[0]['scaled_minimizer'],winners[1]['scaled_minimizer'])]);gram=(u*u)*(uw*uw)-(u*uw)**2;assert gram(e)>0 and gram(282)>0
# Exactintegralfillingforthenew affinebranchincrement. Allperiodsvanish.
f0=cochain(Q(113,250)+Q(282,100000),(83-48*(Q(113,250)+Q(282,100000)))/131);f1=cochain(Q(113,250)+Q(283,100000),(83-48*(Q(113,250)+Q(283,100000)))/131)
C=ns['C'];d=matrix(QQ,324,486,{(i,j):a for j in range(486)for i,a in C.delta(2,{j:1}).items()});change=vector(QQ,[QQ(f1.get(i,0)-f0.get(i,0))-w[i]*(u[i](283)-u[i](282))for i in range(324)]);assert A*change==0;filler=d.solve_right(change);assert d*filler==change;den=__import__('sage.all',fromlist=['lcm']).lcm(x.denominator()for x in filler)
out=dict(schema='Theory392Work2After163-v1',tests=[1,55],actual_hit=str(e),new_active_bounds=act,new_u=list(map(str,u)),new_fixedface_right=str(right),right_KKT_multiplier=list(map(str,lam)),next_bound_hits=[[i,int(1 if ue[i]>0 else -1)]for i in free if abs(ue[i])==R(right)],all85_affineperiods=True,continuity_at_hit=True,global_primary_at_281_282=[dict(t=q['t'],status=q['radius']['status'],radius=q['radius']['feasible_radius'],sector_count=len(q['sector_metrics']),new_sectors=q['new_primary_sectors'],lost_sectors=q['lost_primary_sectors'],secondary_winner=q['best_indices'])for q in points],marked_Gram=str(gram),marked_Cayley_Menger=str(-4*gram),Gram_comparison_interval=[str(e),'282'],winner_affine_guard='Winnerinterpolation isverifiedat281and282; itswholeintervalKKTrequiresaseparatecertificate. Gram hereisexactforthedeclaredpairedvectors; noglobalwinnercontinuationbeyond282isclaimed.',new_branch_exact_filler=list(map(str,filler)),filler_denominator=int(den),integral_filler=[int(den*x)for x in filler],integral_rhs=[int(den*x)for x in change],source19_bound='Roundedrationalfiller haserror<=1/2in eachof486coordinates; each3cellhas6faces, so coboundaryroundingerror<=3. Affineincrementfillerl1size scaleswithparameterdistance. Full85periodzero equations arechecked beforethefiller.',full85_95_attachment='ThemarkedGramcontinuesacrosstheactual163facehit; missingfulloriginal85/95geometricattachment remains anexplicitproducer, andthecompactattachmentstillkillsretainedjumpdirections.',automatic_promotions=0)
(D/'work2-after163-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n');print('nextendpoint',right,float(right),'hits',out['next_bound_hits'],'fillerden',den,flush=True)
