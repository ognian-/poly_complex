"""Certify the same loops via the tau cubic and a square-root resolvent.

Use the already guarded interval/Rouche utility, but avoid three nested
interval substitutions. Put y=b−2, s³=r²−1, k²=r/y, h=s*k.
"""
from pathlib import Path
utility=Path(__file__).with_name('anti_monodromy_certificate_v6.py')
exec(compile(utility.read_text().split('# Common disks prove')[0],str(utility),'exec'),globals())
proposalp=D/'anti-monodromy-outer-candidate-v1.json'
proposal=json.load(open(proposalp))
stats=dict(segment_attempts=0,accepted_segments=0,subdivisions=0,rouche_disks=0,endpoint_disks=0,initial_identity_disks=0,endpoint_identity_disks=0)
transcript=sha256();smallest_margin=None
rstarts=[];kstarts=[];sstarts=[];members7=[];exact_start=[]
zeta3=[root6[0],root6[2],root6[4]]
for i,(r,b,h) in enumerate(initial3):
 y=b-2;u=h*h*y/r;s=u*u/(r*r-1);k=h/s
 eps=1 if abs(complex(r.center())**2-2)<1e-8 else -1
 rr=[j for j,v in enumerate(rstarts) if abs(complex(r.center()-v[0].center()))<1e-9]
 if not rr:rr=[len(rstarts)];rstarts.append([r,eps])
 ri=rr[0]
 kk=[j for j,v in enumerate(kstarts) if v[1]==ri and abs(complex(k.center()-v[0].center()))<1e-9]
 if not kk:kk=[len(kstarts)];kstarts.append([k,ri])
 ss=[j for j,v in enumerate(sstarts) if v[1]==eps]
 if not ss:ss=[len(sstarts)];sstarts.append([s,eps])
 si=ss[0];phase=min(range(3),key=lambda j:float(abs(s/sstarts[si][0]-zeta3[j]).upper()))
 assert abs(s/sstarts[si][0]-zeta3[phase]).upper()<(RI(2)**(-80)).lower()
 members7.append([ri,kk[0],si,phase]);exact_start.append([r,k,s])
assert len(rstarts)==4 and len(kstarts)==32 and len(sstarts)==2

def kpolynomial(r):
 # y=r/k² in y⁴+6Ly²+16Ly−3L², cleared by r⁴k⁸.
 q=r*r-1
 return [r**8,CI(0),CI(0),CI(0),6*r**4*q*q,CI(0),16*r**3*q*q,CI(0),-3*q**4]

def step7(a0,a1,states,depth=0):
 stats['segment_attempts']+=1
 Rold,Kold,Sold=states
 A=CI(RI(min(a0.real(),a1.real()),max(a0.real(),a1.real())),RI(min(a0.imag(),a1.imag()),max(a0.imag(),a1.imag())))
 end=CI(a1);Rpath=[];Rend=[];Kend=[];Send=[]
 try:
  for j,(old,eps) in enumerate(zip(Rold,[z[1] for z in rstarts])):
   path,center,radius=root_disk([-eps*A,CI(0),CI(1)],old.center(),[old],'rouche_disks',160,include_disk=True)
   finish=root_disk([-eps*end,CI(0),CI(1)],path.center(),[],'endpoint_disks',160)
   if not abs(finish-center).upper()<radius.lower():raise NeedSubdivision('r endpoint')
   Rpath.append(path);Rend.append(finish)
  for j,(old,ri) in enumerate(zip(Kold,[z[1] for z in kstarts])):
   path,center,radius=root_disk(kpolynomial(Rpath[ri]),old.center(),[old],'rouche_disks',120,include_disk=True)
   finish=root_disk(kpolynomial(Rend[ri]),path.center(),[],'endpoint_disks',120)
   if not abs(finish-center).upper()<radius.lower():raise NeedSubdivision('k endpoint')
   Kend.append(finish)
  for j,(old,eps) in enumerate(zip(Sold,[z[1] for z in sstarts])):
   path,center,radius=root_disk([1-eps*A,CI(0),CI(0),CI(1)],old.center(),[old],'rouche_disks',160,include_disk=True)
   finish=root_disk([1-eps*end,CI(0),CI(0),CI(1)],path.center(),[],'endpoint_disks',160)
   if not abs(finish-center).upper()<radius.lower():raise NeedSubdivision('s endpoint')
   Send.append(finish)
 except (NeedSubdivision,ZeroDivisionError,ValueError) as e:
  if depth>=20:raise RuntimeError(('subdivision bound',str(e),a0,a1,j))
  stats['subdivisions']+=1;mid=(a0+a1)/2
  first=step7(a0,mid,states,depth+1)
  return step7(mid,a1,first,depth+1)
 stats['accepted_segments']+=1
 if stats['accepted_segments']%100==0:print('progress',stats,flush=True)
 return Rend,Kend,Send

for i,(r,k,s) in enumerate(exact_start):
 ri,ki,si,phase=members7[i];rr,eps=rstarts[ri]
 rc=certify([-CI(2*eps),CI(0),CI(1)],CI(rr.center()),RI(2)**(-80),[r,rr],'initial_identity_disks')
 certify(kpolynomial(rc),CI(kstarts[ki][0].center()),RI(2)**(-40),[k,kstarts[ki][0]],'initial_identity_disks')
 certify([CI(1-2*eps),CI(0),CI(0),CI(1)],CI(s.center()),RI(2)**(-60),[s,sstarts[si][0]*zeta3[phase]],'initial_identity_disks')

results=[]
for proposed in proposal['results']:
 states=([z[0] for z in rstarts],[z[0] for z in kstarts],[z[0] for z in sstarts])
 vertices=[CF(QQ(x),QQ(y)) for x,y in proposed['vertices']];before=dict(stats)
 for number,(a0,a1) in enumerate(zip(vertices,vertices[1:])):
  n=max(1,int(math.ceil(float(abs(a1-a0))/.01)))
  for j in range(n):states=step7(a0+(a1-a0)*j/n,a0+(a1-a0)*(j+1)/n,states)
  print('certified path piece',proposed['center'],number,'segments',stats['accepted_segments'],flush=True)
 Rfinal,Kfinal,Sfinal=states;perm=proposed['anti_conic_permutation']
 for i,target in enumerate(perm):
  ri,ki,si,phase=members7[i];tr,tk,ts=exact_start[target];eps=1 if abs(complex(tr.center())**2-2)<1e-8 else -1
  rc=certify([-CI(2*eps),CI(0),CI(1)],CI(tr.center()),RI(2)**(-80),[tr,Rfinal[ri]],'endpoint_identity_disks')
  certify(kpolynomial(rc),CI(tk.center()),RI(2)**(-40),[tk,Kfinal[ki]],'endpoint_identity_disks')
  certify([CI(1-2*eps),CI(0),CI(0),CI(1)],CI(ts.center()),RI(2)**(-60),[ts,Sfinal[si]*zeta3[phase]],'endpoint_identity_disks')
 results.append(dict(center=proposed['center'],all96_endpoint_labels_certified=True,anti_conic_permutation=perm,statistics_delta={k:stats[k]-before[k] for k in stats},proposed_full_NS_matrix=proposed['NS18_matrix']))
 print('CERTIFIED ALL96 labels for loop',proposed['center'],flush=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416AntiConicOuterRoucheMonodromy-v1',status='OUTER_LOOP_CERTIFIED',automatic_promotions=0,pins=[pin(specp),pin(proposalp),pin(__file__),pin(utility)],precision_bits=256,statistics=stats,transcript_sha256=transcript.hexdigest(),smallest_strict_Rouche_margin=str(smallest_margin),parameter_counts=dict(r=4,k=32,s=2),results=results,proof='Uniform Rouche disks retain the starting root and endpoint disk, successively for r and k and independently for s. Initial and final common disks identify all96 labels via b=2+r/k², h=s*k, c=h²,g=h³. The lower-degree tau resolvent eliminates nested interval inflation.',guards=['The exact family and parameter-change identities remain essential written inputs.','Actual loop paths and retained catalog places only.','No original cochain/deRham comparison or arbitrary-family marking follows.','No formal Lean or native authority.'])
(D/'anti-monodromy-outer-certificate-v1.json').write_text(json.dumps(o,indent=2)+'\n')
