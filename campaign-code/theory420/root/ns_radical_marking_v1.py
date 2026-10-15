"""Certified algebraic branch labels for the radical tower at actual a=2."""
from sage.all import ComplexIntervalField,RealIntervalField,QQbar,QQ,PolynomialRing
from pathlib import Path
from hashlib import sha256
import json,re,itertools
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
def rd(p):return json.loads((ROOT/p).read_text())
specp='campaign-code/theory416/root/marking/anti-family-specialization-v1.json'
pairp='campaign-code/theory418/root/marking/cover-tau-functions-output-v1.json'
partp='campaign-code/theory418/review-continuity-independent/cover-mean-detail-output-v1.json'
spec=rd(specp);cover=rd(pairp);old=rd(partp)
CI=ComplexIntervalField(256);RI=RealIntervalField(256)
def parse(s):
 m=re.fullmatch(r'(.+) ([+-]) (.+)\*I',s)
 if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+' else -1))
 if s.endswith('*I'):return CI(0,RI(s[:-2]))
 return CI(s)
pars=[[parse(x) for x in row['intervals']] for row in spec['parameters']]
z=QQbar.zeta(3); c=QQbar(3)**QQ(1/3); sq2=QQbar(2).sqrt()
P=PolynomialRing(QQbar,'Y');Y=P.gen();ys=(Y**4+3*Y**2+8*Y-QQ(3)/4).roots(multiplicities=False)
def identify(v,roots):
 hits=[j for j,r in enumerate(roots) if abs(v-CI(r)).upper()<(RI(2)**-50).lower()]
 assert len(hits)==1
 # Distinct exact roots have certified disjoint enclosures.
 assert all(abs(CI(roots[hits[0]])-CI(r)).lower()>(RI(2)**-30).upper() for j,r in enumerate(roots) if j!=hits[0])
 return hits[0]
labels=[]
for row in cover['ordered_pair_phases']:
 i,j=row['pair'];r,b,cc,g=pars[i]; y=b-2
 sm=z**row['minus_phase'];sp=c*z**row['plus_phase'];L=QQ(1)/2
 uu=[sm**4/2*(z**k*sp**2-sm**2) for k in range(3)]
 yid=identify(y,ys);rid=identify(r,[sq2,-sq2])
 tv=[(2*CI(u)*y-4*CI(L))/(y*y+3*CI(L)+2*CI(u)) for u in uu]
 roots=[u.sqrt() for u in uu]
 bits=[identify(tv[k],[roots[k],-roots[k]]) for k in range(3)]
 assert all(tv[k]**2-CI(uu[k])==0 or abs(tv[k]**2-CI(uu[k])).upper()<(RI(2)**-40).lower() for k in range(3))
 exact_t=[roots[k]*(-1)**bits[k] for k in range(3)]
 assert sum(exact_t)==ys[yid] and exact_t[0]*exact_t[1]*exact_t[2]==-2*L
 labels.append(dict(pair=row['pair'],base=[row['minus_phase'],row['plus_phase']],y=yid,r=rid,t_bits=bits))
def partition(keys):
 d={}
 for i,key in enumerate(keys):d.setdefault(tuple(key),[]).append(i)
 return sorted(d.values())
oldblocks=[sorted(p['blocks']) for p in old['partitions']]
assert partition([x['base'] for x in labels])==oldblocks[0]
matches=[]
for mask in range(1,8):
 keys=[x['base']+[sum(([x['t_bits'][0],x['t_bits'][1],x['r']][i]) for i in range(3) if mask>>i&1)%2] for x in labels]
 blocks=partition(keys)
 if blocks==oldblocks[1]:matches.append(mask)
assert len(matches)==1
plane_matches=[]
for m,n in itertools.combinations(range(1,8),2):
 if n==m:continue
 plane=tuple(sorted([m,n,m^n]))
 if plane in plane_matches:continue
 keys=[]
 for x in labels:
  bits=[x['t_bits'][0],x['t_bits'][1],x['r']]
  keys.append(x['base']+[sum(bits[i] for i in range(3) if mask>>i&1)%2 for mask in [m,n]])
 if partition(keys)==oldblocks[2]:plane_matches.append(plane)
assert len(plane_matches)==1
assert partition([x['base']+[x['y'],x['r']] for x in labels])==oldblocks[3]
assert partition([x['base']+[x['y']] for x in labels])==oldblocks[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory420NSRadicalRetainedMarking-v1',status='CERTIFIED-ALGEBRAIC-INITIAL-LABEL-MATCH',automatic_promotions=0,
 inputs=[pin(p) for p in [Path(__file__),specp,pairp,partp,D/'ns-radical-tower-output-v1.json']],
 exact_character_basis=['t0','t1','r'],retained_first_quadratic_character_mask=matches[0],retained_quartic_character_plane=list(plane_matches[0]),
 exact_matches=['E(s,p)','E(s,p,character_mask)','E(s,p,y)=E(s,p,t0,t1)','E(s,p,y,r)'],
 initial_fiber_labels=labels,
 proof_boundary='Exact radicals satisfy the defining polynomials; inherited outward intervals select unique distinct algebraic initial roots. Equality of all144 blocks, together with inherited connected regular cover monodromy, identifies the retained intermediate fields, not merely their genera.',
 remaining=['Original K3/transcendental/octic markings remain separate.','Projective Prym equations and numerical period matrices remain open.'])
(D/'ns-radical-marking-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['inputs','initial_fiber_labels']}))
