"""Actual Work2 cochains to full-domain cable vectors and exact period readout."""
from sage.all import *
from pathlib import Path
import json,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A=ns['A'];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A*diagonal_matrix(w)
labels=json.load(open(R/'campaign-code/theory414/analytic/cable-labels-output-v1.json'));ells=list(map(QQ,labels['lengths']));starts=labels['edge_starts'];ends=labels['edge_ends'];assert all(ells[e]==w[e]**-2 for e in range(324));assert all(A[i,e]==int(ends[e]==i)-int(starts[e]==i)for e in range(324)for i in range(81))
mom=json.load(open(R/'campaign-code/theory426/integral-history/cable-actual-potential-output-v1.json'));RB=RealBallField(224);mc={QQ(r['ell']):r for r in mom['edge_cases']if r['power']==2}
def ball(ab,ell):return RB(QQ(ab[0]))+RB(QQ(ab[1]))*RB(1+ell).log()
means=[ball(mc[ell]['mean_rational_log'],ell)for ell in ells];seconds=[ball(mc[ell]['second_rational_log'],ell)for ell in ells];variances=[b-a*a for a,b in zip(means,seconds)];assert all(v>0 for v in variances)
p=json.load(open(D/'work2-two-parameter-output-v1.json'));P=PolynomialRing(QQ,names=('a','b'));aa,bb=P.gens();uform=list(map(P,p['scaled324']));periodform=list(map(P,p['full85_affine_periods']));n=vector(ZZ,p['integer_periods']);da,db=map(QQ,[p['a_halfwidth'],p['b_halfwidth']])
def rational(v):
 if type(v)is not list or len(v)!=2 or any(type(x)is not int for x in v)or not 1<=v[1]<=10**12 or abs(v[0])>10**12:raise ValueError('bounded rational pair')
 z=QQ(v[0])/v[1]
 if [int(z.numerator()),int(z.denominator())]!=v:raise ValueError('canonical rational')
 return z
lower=min(1/max(2*ell**2,4/(QQ(1)/4-1/(4*(1+ell/2)**2)))for ell in set(ells));assert lower>0

def evaluate(u):
 E=u*u
 if not E:raise ValueError('nonzero vector needed')
 c=vector(QQ,[w[e]*u[e]for e in range(324)]);period=A*c;energy=sum((RB(u[e]**2)*means[e]for e in range(324)),RB(0));defect=sum((RB(u[e]**2)*variances[e]for e in range(324)),RB(0));assert defect>0
 return dict(native_cochain=list(map(str,c)),readout_all85=list(map(str,period)),Work2_norm_squared=str(E),full_cable_form_ball=str(energy),Rayleigh_ball=str(energy/RB(E)),orthogonal_generator_residual_squared_ball=str(defect),global_full_operator_lower_bound=str(lower),domain='All edgevalues and firstderivatives zero at both endpoints, hence signedflux and derivative conditions hold.',period_readout='R=A diag(w) J*: R(Ju)=A c exactly; J normalizedquarticbubble basis on actual324 orienteddualedges.',generator_failure='(I-JJ*)HplusJu is nonzero. Its exact squarednorm is sum u_e² var_e; no finite324 generator can make Hplus J=J L.',automatic_promotions=0)
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','a','b','potential_scale','preserve_generator'}or q['schema']!='Theory427Work2CableRequest-v1'or q['receiver']!='original-Work2-phase-to-full-Hplus':raise ValueError('exact receiver schema')
 if type(q['potential_scale'])is not int or q['potential_scale']!=1 or q['preserve_generator']is not False:raise ValueError('actual potential1 and no false generator claim')
 a,b=rational(q['a']),rational(q['b'])
 if abs(a)>da or abs(b)>db:raise ValueError('outside certified2parameterbox')
 u=vector(QQ,[f(a,b)for f in uform]);o=evaluate(u);assert vector(QQ,o['readout_all85'])==vector(QQ,[f(a,b)for f in periodform])-n
 return dict(status='PASS',a=str(a),b=str(b),**o)
if len(sys.argv)==2:
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate')
    d[k]=v
   return d
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>4096:raise ValueError('sizecap')
  q=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q)
 except (ValueError,TypeError,KeyError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
rows=[]
for a,b in [(QQ(0),QQ(0)),(QQ(1)/10**6,QQ(1)/10**10),(-QQ(1)/10**6,-QQ(1)/10**10)]:
 q=dict(schema='Theory427Work2CableRequest-v1',receiver='original-Work2-phase-to-full-Hplus',a=[int(a.numerator()),int(a.denominator())],b=[int(b.numerator()),int(b.denominator())],potential_scale=1,preserve_generator=False);rows.append(execute(q))
# Actual mixed integral cochain atom is a second source receiver, not a Work2 winner.
ch=json.load(open(R/'campaign-code/theory426/integral-history/mixed-selector-output-v1.json'))['changed_profiles'][1];c=vector(QQ,324)
for i,z in ch['atom']:c[i]=z
choice=evaluate(vector(QQ,[c[i]/w[i]for i in range(324)]));assert choice['readout_all85']==list(map(str,ch['actual85_periods']))
out=dict(schema='Theory427OriginalWork2CableReadout-v1',status='PASS',actual_original85_readout=True,actual_weighted_norm_isometry=True,actual_generator_intertwiner=False,phase_rows=rows,integral_choice_row=choice,universal_full_operator_lower_bound=str(lower),lower_bound_proof='For every edgeH1vector and y in its upperhalf, |f(s)|²<=2|f(y)|²+2ell integral|fprime|². Average overy and integrateovers to get norm²<=4tailnorm²+2ell²derivativenorm². W(s)>=W(ell/2)>0 onupperhalf, so q>=c norm² with displayed c. Nonnegative vertexflux terms only strengthen this bound.',retained_state='For nonzero u, Ju/sqrt(E) gives a normal vectorstate on B(edgeL2). Matrixcoefficients and all85readouts are explicit; this does not identify originalPFstate or81Markovreference.',metric_failure='CableDirichlet form pulls back diag(mean_e), while original Work2secondary norm isidentity in u. Positive variances also rule out a finite autonomous generator onthistrialsubspace.',remaining='Originalphysicalinitializedclock, fullPF/stateconditionalprocess, geometriccups and exact wholecable reduction with initialdetail; unrestrictedphasefan and alternateenergyadaptedtrialmaps remain.',source='2609.22685v1 Stinespring compression, applied anew to literal full324cochain embedding with corrected potential and globalcoercivity bound.',automatic_promotions=0)
(D/'work2-cable-map-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3phasepoints+1actualmixedchoice,85readout,coercivity',lower,flush=True)
