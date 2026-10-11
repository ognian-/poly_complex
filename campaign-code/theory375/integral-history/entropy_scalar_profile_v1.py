"""Fresh one-parameter exact-profile entropy and scalar choice-fibre probes."""
from pathlib import Path
from itertools import product
from math import gcd
import datetime,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
I=C.AXIS_SETS[3][0];G=list(product(range(3),repeat=4))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def save(n,x):
 p=OUT/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
freeze=save('entropy-scalar-profile-question-freeze-v1.json',dict(schema='Theory375EntropyScalarProfileQuestionFreeze-v1',utc=now(),question='For all integer k on exact profile puncture0, compact(k,0,0,0), determine min invariant integer-choice Shannon entropy and classify actual scalar F_n* on the fixed27unit orbit.',proposal='Tangential stabilizer size divides k; attaining axis-plane atoms suggest min log(27/gcd(27,k)). Scalar n^3 profile suggests27choices for3notdivn and1choice for3divn.',input='Previously proved native chain map and unit-profile entropy; no changed generic full84 minimax input.',automatic_promotions=0))
cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{K:1})for K in C.AXIS_SETS[3]]
def atom(k):
 d=0
 while d<3 and k%(3**(d+1))==0:d+=1
 coeff=k//(3**d)
 return{C.cell_address(v,I):coeff for v in C.VERTICES if all(v[i]==2 for i in range(d,3)) and coeff},d
def translate(j,g):
 return{C.cell_address(tuple((v[i]+g[i])%3 for i in range(4)),axes):c for a,c in j.items()for v,axes in[C.decode_cell(3,a)]}
def orbit(j):return{tuple(sorted(translate(j,g).items()))for g in G}
def periods(j):return[C.evaluate(j,c)for c in cycles]
rows=[]
for k in(-27,-9,-3,-1,0,1,2,3,6,9,18,27,54,81,8,64,125,216):
 j,d=atom(k);o=orbit(j);assert len(o)==27//gcd(27,k);assert periods(j)==[0]*81+[k,0,0,0]
 rows.append(dict(k=k,tangential_invariant_axes=d,attaining_atom=C.encode(j),stabilizer_order=81//len(o),orbit_size=len(o),minimum_Shannon_entropy='log('+str(len(o))+')',actual85periods=periods(j)))
def pullback(n,j):
 out={}
 for a in range(324):
  v,axes=C.decode_cell(3,a);val=0
  for w in product(range(n),repeat=3):
   wd=dict(zip(axes,w));target=tuple((n*v[i]+wd.get(i,0))%3 for i in range(4));val+=j.get(C.cell_address(target,axes),0)
  if val:out[a]=val
 return out
unit,d=atom(1);units=[dict(o)for o in orbit(unit)];scalar=[]
for n in(1,2,3,4,5,6):
 imgs=[pullback(n,j)for j in units];distinct={tuple(sorted(j.items()))for j in imgs};expected=1 if n%3==0 else 27
 assert len(distinct)==expected
 for j in imgs:assert periods(j)==[0]*81+[n**3,0,0,0]
 if n%3==0:assert imgs[0]=={C.cell_address(v,I):(n//3)**3 for v in C.VERTICES}
 scalar.append(dict(n=n,input_distinct_atoms=27,output_distinct_atoms=len(distinct),each_output85profile=[0]*81+[n**3,0,0,0],output_minimum_law_entropy='0'if n%3==0 else'log27',choice_fibre_size=27//len(distinct),all_output_atoms=[C.encode(dict(j))for j in sorted(distinct)]))
r=save('entropy-scalar-profile-receipt-v1.json',dict(schema='Theory375EntropyScalarProfileExactReceipt-v1',utc=now(),status='PASS-ADVISORY',freeze=freeze,general_claim='For every integer k on zero81puncture and compact(k,0,0,0), min G81-invariant integer-choice Shannon entropy is log(27/gcd(27,k)), with gcd(27,0)=27. Equality means uniform on one minimum-size orbit.',general_proof='For stabilizerH, K=H intersection tangentT freely partitions27slice faces into |K| equal-value blocks, so |K| divides k; |K| is a power3<=27. Thus |H|<=3gcd(27,k) and orbit>=27/gcd(27,k). Axis-plane atoms with k/3^d integer attain, where3^d=gcd(27,k). Countable invariant-law orbit decomposition proves entropy bound/equality.',actual_profile_probes=rows,actual_scalar_choice_probes=scalar,all_positive_n_claim='F_n* sends the27unit atoms to27distinct atoms if3notdivn, and a single invariant integer atom coefficient(n/3)^3 onI012 if3divn. In latter case each incoming27label is lost by value; in former map is a bijection on the27retained finite atoms.',general_scalar_proof='F_n* profile is n^3. If3notdivn, modified G81 equivariance through g->ng is an automorphism and the primitive-mod3 period bound forces image orbit>=27, hence exactly27. If n=3r, each slice contains r^3 copies of each targetface and exactly one selected face per unitatom; all images equal r^3I012.',claim_scope='One exact compact-profile ray on actual original native cochains. No arbitrary full84 selector/global minimax radius law, normal VNentropy or machine fullhistory theorem.',automatic_promotions=0,native_ports=0,full_parent_closed=False))
print(json.dumps(dict(status='PASS',profile_probes=len(rows),scalar_probes=6,receipt=r)))
