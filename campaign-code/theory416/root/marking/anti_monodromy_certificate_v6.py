"""Rouche certificates for actual anti-conic continuation, with exact intervals.

Every accepted segment carries one simple root in each of three successive
disks for r,b,h, where h=g/c and h^6=r^3(r²−1)²/(b−2)^3.
Floating proposals only choose centers. Outward-rounded inequalities decide.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,math,re
D=Path(__file__).parent
specp=D/'anti-family-specialization-v1.json';proposalp=D/'anti-monodromy-candidate-v2.json'
spec=json.load(open(specp));proposal=json.load(open(proposalp))
CI=ComplexIntervalField(256);RI=RealIntervalField(256);CF=ComplexField(256)
def parse_interval(s):
 m=re.fullmatch(r"(.+) ([+-]) (.+)\*I",s)
 if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+' else -1))
 if s.endswith('*I'):return CI(0,RI(s[:-2]))
 return CI(s)
initial=[[parse_interval(a) for a in row['intervals']] for row in spec['parameters']]
root6=[CI(QQbar.zeta(6)**k) for k in range(6)]
initial3=[[r,b,g/c] for r,b,c,g in initial]
groups=[];members=[]
for i,(r,b,h) in enumerate(initial3):
 hits=[j for j,row in enumerate(groups) if abs(complex(r.center()-row[0].center()))<1e-9 and abs(complex(b.center()-row[1].center()))<1e-9]
 if not hits:hits=[len(groups)];groups.append([r,b,h,i])
 j=hits[0];ratio=h/groups[j][2]
 k=min(range(6),key=lambda k:float(abs(ratio-root6[k]).upper()))
 assert abs(ratio-root6[k]).upper()<(RI(2)**(-80)).lower()
 members.append([j,k])
assert len(groups)==16
stats=dict(segment_attempts=0,accepted_segments=0,subdivisions=0,rouche_disks=0,endpoint_disks=0,initial_identity_disks=0,endpoint_identity_disks=0)
transcript=sha256();smallest_margin=None

class NeedSubdivision(Exception):pass

def polynomial_value(coeffs,z):
 v=coeffs[-1]
 for a in reversed(coeffs[:-1]):v=v*z+a
 return v

def derivatives(coeffs,z):
 return [sum((coeffs[j]*binomial(j,k)*z**(j-k) for j in range(k,len(coeffs))),CI(0)) for k in range(len(coeffs))]

def newton(coeffs,guess):
 co=[CF(a.center()) for a in coeffs];z=CF(guess)
 for _ in range(12):
  v=polynomial_value(co,z);dv=polynomial_value([j*co[j] for j in range(1,len(co))],z)
  if dv==0:raise NeedSubdivision('zero proposed derivative')
  step=v/dv;z-=step
  if abs(step)<RealField(256)(2)**(-190):break
 return CI(z)

def disk_box(center,radius):
 width=RI(-RI(radius).upper(),RI(radius).upper())
 return CI(center.real()+width,center.imag()+width)

def certify(coeffs,center,radius,required_boxes,kind):
 global smallest_margin
 radius=RI(radius);ds=derivatives(coeffs,center)
 lhs=abs(ds[1])*radius
 rhs=abs(ds[0])+sum((abs(ds[k])*radius**k for k in range(2,len(ds))),RI(0))
 if not lhs.lower()>rhs.upper():raise NeedSubdivision('Rouche inequality')
 for box in required_boxes:
  if not abs(box-center).upper()<radius.lower():raise NeedSubdivision('retained root outside disk')
 margin=(lhs-rhs).lower();smallest_margin=margin if smallest_margin is None else min(smallest_margin,margin)
 stats[kind]+=1
 transcript.update((str(center)+'|'+str(radius)+'|'+str(margin)+'\n').encode())
 return disk_box(center,radius)

def root_disk(coeffs,guess,required_boxes,kind,minbits,include_disk=False):
 center=newton(coeffs,guess);ds=derivatives(coeffs,center)
 low=abs(ds[1]).lower()
 if low<=0:raise NeedSubdivision('uncertain derivative')
 rad=max((RI(2)**(-minbits)*(1+abs(center))).upper(),(RI(3)/2*abs(ds[0])/RI(low)).upper())
 for box in required_boxes:rad=max(rad,(RI(11)/10*abs(box-center)).upper())
 # A dyadic upper endpoint avoids depending on interval midpoint conventions.
 radius=RI(rad)*21/20
 box=certify(coeffs,center,radius,required_boxes,kind)
 return (box,center,radius) if include_disk else box

def quartic(r):
 l=r*r+1/(r*r)
 return [-3*l*l+4*l+20,-8*l-16,6*l+12,CI(-8),CI(1)]

def radicand(r,b):return r**3*(r*r-1)**2/(b-2)**3

def segment(a0,a1,states,depth=0):
 stats['segment_attempts']+=1
 A=CI(RI(min(a0.real(),a1.real()),max(a0.real(),a1.real())),RI(min(a0.imag(),a1.imag()),max(a0.imag(),a1.imag())))
 end=CI(a1);following=[]
 try:
  for j,(oldr,oldb,oldh) in enumerate(states):
   eps=1 if abs(complex(groups[j][0].center())**2-2)<1e-8 else -1
   rpath,rcenter,rradius=root_disk([-eps*A,CI(0),CI(1)],oldr.center(),[oldr],'rouche_disks',160,include_disk=True)
   rend=root_disk([-eps*end,CI(0),CI(1)],rpath.center(),[],'endpoint_disks',160)
   if not abs(rend-rcenter).upper()<rradius.lower():raise NeedSubdivision('r endpoint disk containment')
   bpath,bcenter,bradius=root_disk(quartic(rpath),oldb.center(),[oldb],'rouche_disks',130,include_disk=True)
   bend=root_disk(quartic(rend),bpath.center(),[],'endpoint_disks',130)
   if not abs(bend-bcenter).upper()<bradius.lower():raise NeedSubdivision('b endpoint disk containment')
   hpath,hcenter,hradius=root_disk([-radicand(rpath,bpath)]+[CI(0)]*5+[CI(1)],oldh.center(),[oldh],'rouche_disks',100,include_disk=True)
   hend=root_disk([-radicand(rend,bend)]+[CI(0)]*5+[CI(1)],hpath.center(),[],'endpoint_disks',100)
   if not abs(hend-hcenter).upper()<hradius.lower():raise NeedSubdivision('h endpoint disk containment')
   following.append([rend,bend,hend])
 except (NeedSubdivision,ZeroDivisionError,ValueError) as e:
  if depth>=20:raise RuntimeError(('subdivision bound',str(e),a0,a1,j))
  stats['subdivisions']+=1;mid=(a0+a1)/2
  first=segment(a0,mid,states,depth+1)
  return segment(mid,a1,first,depth+1)
 stats['accepted_segments']+=1
 if stats['accepted_segments']%100==0:print('progress',stats,flush=True)
 return following

# Common disks prove the initial block and sixth-root relations are exact.
for i,(r,b,h) in enumerate(initial3):
 j,k=members[i];rr,bb,hh,_=groups[j];eps=1 if abs(complex(rr.center())**2-2)<1e-8 else -1
 rc=certify([-CI(2*eps),CI(0),CI(1)],CI(rr.center()),RI(2)**(-60),[r,rr],'initial_identity_disks')
 bc=certify(quartic(rc),CI(bb.center()),RI(2)**(-40),[b,bb],'initial_identity_disks')
 certify([-radicand(rc,bc)]+[CI(0)]*5+[CI(1)],CI((hh*root6[k]).center()),RI(2)**(-20),[h,hh*root6[k]],'initial_identity_disks')

results=[]
for proposed in proposal['results']:
 states=[[r,b,h] for r,b,h,_ in groups]
 vertices=[CF(QQ(x),QQ(y)) for x,y in proposed['vertices']]
 before=dict(stats)
 for number,(a0,a1) in enumerate(zip(vertices,vertices[1:])):
  # Fixed coarse mesh plus deterministic dyadic subdivision when proof fails.
  n=max(1,int(math.ceil(float(abs(a1-a0))/.01)))
  for k in range(n):states=segment(a0+(a1-a0)*k/n,a0+(a1-a0)*(k+1)/n,states)
  print('certified path piece',proposed['center'],number,'segments',stats['accepted_segments'],flush=True)
 perm=proposed['anti_conic_permutation']
 for i,target in enumerate(perm):
  j,k=members[i];r,b,h=states[j];h=h*root6[k];tr,tb,th=initial3[target]
  eps=1 if abs(complex(tr.center())**2-2)<1e-8 else -1
  rc=certify([-CI(2*eps),CI(0),CI(1)],CI(tr.center()),RI(2)**(-60),[r,tr],'endpoint_identity_disks')
  bc=certify(quartic(rc),CI(tb.center()),RI(2)**(-40),[b,tb],'endpoint_identity_disks')
  certify([-radicand(rc,bc)]+[CI(0)]*5+[CI(1)],CI(th.center()),RI(2)**(-20),[h,th],'endpoint_identity_disks')
 results.append(dict(center=proposed['center'],all96_endpoint_labels_certified=True,anti_conic_permutation=perm,statistics_delta={k:stats[k]-before[k] for k in stats},proposed_full_NS_matrix=proposed['NS18_matrix']))
 print('CERTIFIED ALL96 labels for loop',proposed['center'],flush=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416AntiConicRoucheMonodromy-v6',status='ALL_THREE_LOOPS_CERTIFIED',automatic_promotions=0,pins=[pin(specp),pin(proposalp),pin(__file__)],precision_bits=256,statistics=stats,transcript_sha256=transcript.hexdigest(),smallest_strict_Rouche_margin=str(smallest_margin),initial_blocks=16,results=results,proof='Each uniform Rouche disk contains one simple root along the entire parameter segment and the retained starting root. Endpoint isolating disks stay in that disk. Apply successively to r, b, h; exact initial and final common disks identify every retained catalog label.',guards=['Receiver is the explicit smooth original K3 a-family and the declared loop paths.','New family/radicand identities and Picard/NS lattice comparison require written root adjudication.','No arbitrary-family global marking or original cochain/deRham comparison follows.','Certified interval computation is not formal Lean authority.'])
(D/'anti-monodromy-certificate-v6.json').write_text(json.dumps(o,indent=2)+'\n')
