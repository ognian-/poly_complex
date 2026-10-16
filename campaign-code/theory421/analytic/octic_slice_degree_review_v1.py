from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory421/root/octic-native-slice-output-v1.json');x=json.loads(p.read_text());K=CyclotomicField(8);z=K.gen();c=z+z**3-2
rows=[]
for sign in [1,-1]:
 pair=[]
 for r in x['rows']:
  phases=r['phases'];deg=8*sum((c-sign*z**k)*(c-sign*z**k).conjugate()for k in phases);assert deg in [80,144]
  val=8*deg-8*(16+96);pair.append(QQ(val));rows.append(dict(native_a_squared_branch=('omega'if sign==1 else'-omega'),h=r['h'],phases=phases,degree=int(deg),conditional_mixed_intersection=int(val)))
 coeff0=[1,0,-1,0];coeff1=[0,1,0,-1];v0=sum(QQ(16)/32*coeff0[h]*pair[h]for h in range(4));v1=sum(QQ(16)/32*coeff1[h]*pair[h]for h in range(4));assert v0==v1==-256*sign
out=dict(schema='Theory421IndependentOcticSliceDegreeReview-v1',status='PASS-EXACT-DEGREES-CONDITIONAL-INTERSECTIONS',input=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),rows=rows,review='The actual pullback phasepairs and equalnorm8 imply degrees80,80,144,144 for alpha f−g_h. If the compact sliced nativecycle has exactly the degree8curve correspondence up to horizontal/vertical components, its mixed intersections are−256,−256,256,256. Literal64linecosineweights then give(C0,A)=(C1,A)=−256 on a²=omega, hence epsilon−1,eta+1 under the inherited columnconvention.',branch_hostile='a²=-omega sends k→-k; gx stays fixed and gy changes sign. This sends g→-g and reverses both final pairings. Branch orientation cannot be suppressed.',required_geometric_producer='Verify compact sliced-cycle equality, degree8 of both projections including generic multiplicities, and that every remaining compact/excess component is horizontal, vertical, or killed by the established selected exceptional projector. A dense rationalmap computation alone does not supply this.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'octic-slice-degree-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS octicdegrees and branchsignhostile; compactexcess remainsrootproof')
