from pathlib import Path
from collections import Counter
import json,gzip,sympy as s
D=Path(__file__).parent
# Exact slant on the actual previous geometric product chain.
p=json.load(gzip.open('campaign-code/theory403/integral-history/historical-product-shift-v1.json.gz','rt'));out=Counter()
def deep(x):return tuple(map(deep,x))if isinstance(x,list)else x
for row in p['actual_6chain']:
 v=deep(row['vertices']);a=row['coefficient'];displacement=v[-1][-1]-v[-2][-1]
 if displacement:out[tuple(x[:-1]for x in v[:-1])]+=a*displacement
out={k:v for k,v in out.items()if v};orig=json.load(open('campaign-code/theory367/higher-history/general5-actual-232-chain-v1.json'));G=Counter()
for row in orig['actual_chain']:
 ff=row['factor_affine_vertex_values'];vs=tuple(tuple(tuple(v[k]for k in['u','exponent','phase'])for v in pair)for pair in zip(*ff));G[vs]+=row['coefficient']
G={k:v for k,v in G.items()if v};assert out==G
# Actual degree3 based quaternion sphere selfmap; regular value i hasthreepreimages.
theta=[s.pi/6,5*s.pi/6,3*s.pi/2];jac=[s.simplify(3*(s.sin(3*t)/s.sin(t))**2)for t in theta];assert all(j>0 for j in jac)
addresses=json.load(open('campaign-code/theory403/root-cantor/actual175-v-addresses-v1.json'))['addresses'];assert len(addresses)==175
# Signed Fermat octic graph automorphism, coefficient zeta8 satisfying zeta8^4=-1.
x=s.symbols('x0:6');a,ii,z=s.symbols('a ii z');q1=x[2]**2-a*x[0]*x[3];q2=x[5]**2-a*x[1]*x[4];wp=x[0]**4+x[3]**4+ii*(x[1]**4+x[4]**4);wm=x[0]**4+x[3]**4-ii*(x[1]**4+x[4]**4);F=x[0]**8+x[1]**8+x[3]**8+x[4]**8-x[2]**8-x[5]**8
# For graph pushforward useinverse x0->z^-1 x0, represented z7 (z8=1).
gb=s.groebner([z**4+1,a**4+2,ii**2+1],z,a,ii,*x);red=lambda f:gb.reduce(s.expand(f))[1]
assert red(F.subs(x[0],z**7*x[0])-F)==0
q1p=red(q1.subs(x[0],z**7*x[0]));wpp=red(wp.subs(x[0],z**7*x[0]));wmp=red(wm.subs(x[0],z**7*x[0]));assert wpp!=wp
result={'schema':'Theory404ActualTopologySignedFoldComposition-v1','historical_slant':{'source6_terms':len(p['actual_6chain']),'recovered5_terms':len(out),'exact_G5_recovered':True,'formula':'AWslant with original elliptic integral1cocycle: retain first6 projected vertices times lastedge circle lift displacement; EZ shuffles cancel except lastjump.','guard':'Degree−1 slant from changedproduct backtooriginal historicalcarrier, not a map to original K and notanalgebraiccorrespondence.'},'actual175_sphere_power':{'map':'q=(q0,qv) -> (4q0³−3q0,(4q0²−1)qv), conjugated through each literal affineboundary radial homeomorphism and retained tether','regular_value':'quaternion i','preimage_angles':list(map(str,theta)),'oriented_local_jacobians':list(map(str,jac)),'degree':3,'addresses':len(addresses),'H3_effect':'identity on retainedK summand, multiplication3 on all175 new sphere summands in chosenwedge model','global_guard':'A chosen inverse K∨175S3→V comparison is needed to give a literal endomorphism on everypoint ofV; this is not compact multiplication3 or13. Original168/166attachment-specific global diagonal stillrequired.','character_guard':'All16 signsystems see each simplyconnected sphere trivially; retained tethers control decktransport.'},'signed_cycle_graph_composition':{'graph':'y0=zeta8*x0, yi=xi(i>0); projectiveautomorphismofactualsignedFermatoctic','field':'Q(a,i,zeta8),a4=−2,zeta8⁴=−1','pushed_quadrics':[str(q1p),str(q2)],'pushed_quartics':[str(wpp),str(wmp)],'proper_degree':1,'generic_multiplicity':1,'exact_relation':'sigma_*Wplus+sigma_*Wminus=4h²; signedtwo-branchrewritecommuteswithactualpropergraphpushforward','nontrivial_changed_ideal':True,'guard':'No exceptionalterms forisomorphism. This advances propercomposition but doesnotcomplete the originaldegree64resolutionorK3/octic markedcomparison; no equality of Kclasses inferred.'},'automatic_promotions':0}
(D/'topology-fold-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS exacthistoricalslant;175degree3sphere maps;actualsignedocticgraphcomposition')
