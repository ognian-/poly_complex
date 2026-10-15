"""Independent source-formula model and public executable checks; run only after seal."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd,prod
import json,hashlib,subprocess,sys,random,importlib.util,os
sys.dont_write_bytecode=True
D=Path(__file__).parent;P=D.parent.parent/'witt-execution'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.resolve()),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
seal=P/'seal-v1.json';assert seal.is_file(),'Wait for producer seal'
frozen=json.load(open(seal));mismatches=[]
for r in frozen['files']:
 p=Path(r['path']);assert p.is_file()
 if pin(p)['sha256']!=r['sha256']:mismatches.append(str(p))
assert not mismatches,mismatches
# Independent orders: below the monomial-ideal lower boundary no relations.
# At the target's exact boundary, the minimum q0 generator differentiates
# to coefficient m=27 at every level; the group quotient takes gcd(poly,m).
def info(n,a):
 w=Q(a,3**(n-1));j=w.numerator;s=0;t=w.denominator
 while t>1:s+=1;t//=3
 return w,j,s

def orders(n,m,width):
 rr=[]
 for a in range(1,width+1):
  w,j,s=info(n,a);q=3**(n-s)
  assert a<=m
  if a==m:
   assert m==27 and s==0
   q=gcd(q,m)
  rr.append(q)
 return rr

def normal(n,v,m):return[x%q for x,q in zip(v,orders(n,m,len(v)))]
def operator(n,v,op,m):
 nn=n+1 if op=='V'else n-1;assert 1<=nn<=4
 ans=[0]*len(v);ordout=orders(nn,m,len(v))
 for a,c in enumerate(normal(n,v,m),1):
  if not c:continue
  w,j,s=info(n,a)
  if op=='F':neww=3*w;factor=j if s==1 else 1
  elif op=='V':neww=w/3;factor=Q(3,j)if s==0 and j%3 else Q(3)
  else:
   assert op=='R'
   if s==n-1:continue
   neww=w;factor=1
  idx=neww*3**(nn-1);assert idx.denominator==1;idx=idx.numerator-1
  if isinstance(factor,Q):factor=factor.numerator*pow(factor.denominator,-1,ordout[idx])
  ans[idx]+=c*factor
 return nn,normal(nn,ans,m)

def ringmap(n,v):
 ans=[0]*27
 for a,c in enumerate(normal(n,v,10),1):
  w,j,s=info(n,a);factor=3*j if s==1 else 3
  ans[3*a-1]+=c*factor
 return normal(n,ans,27)

def e(width,i,c=1):v=[0]*width;v[i-1]=c;return v

def classification(n):
 ds=orders(n,10,9);dt=orders(n,27,27);images=[];kernels=[];istrides=dt[:]
 for a,m in enumerate(ds,1):
  image={tuple(ringmap(n,e(9,a,c)))for c in range(m)}
  kernel=[c for c in range(m)if not any(ringmap(n,e(9,a,c)))];assert len(image)*len(kernel)==m
  images.append(len(image));kernels.append(len(kernel))
  c=ringmap(n,e(9,a))[3*a-1];istrides[3*a-1]=gcd(dt[3*a-1],c)
 return dict(source_orders=ds,target_orders=dt,image_component_orders=images,kernel_component_orders=kernels,image_strides=istrides,cokernel_orders=istrides)
# Freeze producer code as reviewed input, then compare its entire module matrices.
spec=importlib.util.spec_from_file_location('reviewed_witt',P/'witt_fvr_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);model=mod.Model();counts={};matrices=[]
for name,m,width,obj in [('source',10,9,model.source),('target',27,27,model.target)]:
 for n in range(1,5):
  assert [obj.order(n,a)for a in range(1,width+1)]==orders(n,m,width)
  for op in 'FVR':
   if (op in'FR'and n==1)or(op=='V'and n==4):continue
   mm=obj.matrix(n,op);cols=[]
   for a in range(1,width+1):
    nn,v=operator(n,e(width,a),op,m);cols.append(v);assert v==[row[a-1]for row in mm['matrix']]
    # The zero input polynomial relation must map to zero in the quotient.
    assert operator(n,e(width,a,orders(n,m,width)[a-1]),op,m)[1]==[0]*width
   matrices.append(dict(module=name,level=n,operator=op,columns=width));counts['operator_columns']=counts.get('operator_columns',0)+width
profiles=[]
for n in range(1,5):
 cl=classification(n);mm=model.map_matrix(n);assert mm['matrix']==[list(row)for row in zip(*[ringmap(n,e(9,a))for a in range(1,10)])]
 computed=mod.mono_classification(mm)
 assert computed['kernel_cyclic_orders']==sorted(x for x in cl['kernel_component_orders']if x>1)
 assert computed['image_cyclic_orders']==sorted(x for x in cl['image_component_orders']if x>1)
 assert computed['image_generator_strides']==cl['image_strides']
 profiles.append(dict(level=n,**cl))
# Independently propagate additive subgroup strides on all components. These
# are finite p-primary cyclic groups; gcd is the exact subgroup sum operation.
def generated(m,width,seed):
 strides={(n,a):q for n in range(1,5)for a,q in enumerate(orders(n,m,width),1)}
 for n,a,c in seed:strides[n,a]=gcd(strides[n,a],c)
 changed=True;steps=0
 while changed:
  changed=False
  for (n,a),c in list(strides.items()):
   for op in'FVR':
    if(op in'FR'and n==1)or(op=='V'and n==4):continue
    nn,v=operator(n,e(width,a,c),op,m)
    for b,x in enumerate(v,1):
     old=strides[nn,b];new=gcd(old,x)
     if new!=old:strides[nn,b]=new;changed=True;steps+=1
 return strides,steps
seed_indices=[9,3,6,1,2,4,5,7,8];sgen,ss=generated(10,9,[(4,a,1)for a in seed_indices]);assert all(c==1 for c in sgen.values())
tseed=[]
for a in seed_indices:
 for b,c in enumerate(ringmap(4,e(9,a)),1):
  if c:tseed.append((4,b,c))
tgen,ts=generated(27,27,tseed)
assert all([tgen[n,a]for a in range(1,28)]==classification(n)['image_strides']for n in range(1,5))
# Independent subgroup/quotient embeddings, then every induced operator column.
catalog=json.load(open(P/'finite-module-and-matrices-v1.json'));systems={name:{}for name in ['kernel','image','cokernel']}
for n in range(1,5):
 cl=classification(n)
 systems['kernel'][n]=[dict(ambient_index=a,stride=im,order=ke)for a,(im,ke)in enumerate(zip(cl['image_component_orders'],cl['kernel_component_orders']),1)if ke>1]
 systems['image'][n]=[dict(ambient_index=a,stride=g,order=q//g)for a,(g,q)in enumerate(zip(cl['image_strides'],cl['target_orders']),1)if g<q]
 systems['cokernel'][n]=[dict(ambient_index=a,stride=1,order=g)for a,g in enumerate(cl['cokernel_orders'],1)if g>1]
for name,levels in systems.items():
 for n,ls in levels.items():assert ls==catalog['induced_subsystems'][name][str(n)]
 for rec in catalog['induced_operator_matrices'][name]:
  n=rec['source_level'];op=rec['operator'];nn=rec['target_level'];src=levels[n];dst=levels[nn];m=10 if name=='kernel'else 27;width=9 if name=='kernel'else 27
  M=[[0]*len(src)for _ in dst]
  for j,r in enumerate(src):
   n2,v=operator(n,e(width,r['ambient_index'],r['stride']),op,m);assert n2==nn
   for i,d in enumerate(dst):
    x=v[d['ambient_index']-1]
    if name!='cokernel':assert x%d['stride']==0;x//=d['stride']
    M[i][j]=x%d['order']
  assert M==rec['matrix']
  assert rec['source_orders']==[r['order']for r in src]and rec['target_orders']==[r['order']for r in dst]
  counts['induced_columns']=counts.get('induced_columns',0)+len(src)
  if name=='cokernel':
   assert len(src)==len(dst)==27 and all(d['order']==3 for d in src+dst)
   # These matrices are partial monomial maps; distinct nonzero output rows
   # give their exact rank without importing the producer's elimination code.
   supports=[[i for i,row in enumerate(M)if row[j]%3]for j in range(len(src))]
   assert all(len(r)<=1 for r in supports);targets=[r[0]for r in supports if r];assert len(targets)==len(set(targets))
   assert len(targets)=={'F':27,'V':0,'R':9}[op]
for n in range(1,5):
 for a in range(1,10):
  for op in 'FVR':
   if(op in'FR'and n==1)or(op=='V'and n==4):continue
   nn,sv=operator(n,e(9,a),op,10);nn2,tv=operator(n,ringmap(n,e(9,a)),op,27);assert nn==nn2 and ringmap(nn,sv)==tv
   counts['naturality_columns']=counts.get('naturality_columns',0)+1
# Every finite word follows from the independently checked generator matrices;
# separately exercise public subprocess execution with fresh arbitrary mixtures.
def runreq(req):
 txt=req if isinstance(req,str)else json.dumps(req)
 p=subprocess.run([sys.executable,str(P/'witt_service_v1.py')],input=txt,text=True,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 return p.returncode,json.loads(p.stdout)
base=dict(schema='Theory416WittFVRRequest-v1',source_ring='F3[t,e]/(e^10)',target_ring='F3[t,d]/(d^27)',start_level=4,coefficients=[0]*9,word='')
def vector_from_description(rows,width):
 v=[0]*width
 for row in rows:v[row['basis']['a']-1]=row['coefficient']
 return v
rng=random.Random(741600);cases=[]
for trial in range(48):
 cs=[rng.randint(-1000000,1000000)for _ in range(9)];start=1+trial%4;n=start;word=''
 for step in range(64 if trial%8==0 else trial%17):
  ops=('FR'if n>1 else'')+('V'if n<4 else'');op=rng.choice(ops);word+=op;n+=1 if op=='V'else-1
 req=dict(base,coefficients=cs,start_level=start,word=word);code,ans=runreq(req);assert code==0 and ans['status']=='PASS'
 sv=[0]*9
 for a,c in zip(seed_indices,cs):sv[a-1]+=c
 sv=normal(4,sv,10);n=4
 while n>start:n,sv=operator(n,sv,'R',10)
 tv=ringmap(n,sv)
 for op in word:
  nn,sv=operator(n,sv,op,10);nn2,tv=operator(n,tv,op,27);assert nn==nn2 and tv==ringmap(nn,sv);n=nn
 assert ans['final_level']==n and vector_from_description(ans['source'],9)==sv and vector_from_description(ans['target'],27)==tv
 cases.append(dict(request=req,source=sv,target=tv,final_level=n))
# Explicit nonzero mixtures; source kernel survives/changes under a valid FVR word.
for cs,word in[([1,2,3,4,5,6,7,8,9],'F'),([9,0,0,0,0,0,0,0,0],'FV'),([1000000,-1000000,1,-1,2,-2,3,-3,4],'R'),([7,5,3,1,-1,-3,-5,-7,9],'FFF')]:
 code,ans=runreq(dict(base,coefficients=cs,word=word));assert code==0 and ans['status']=='PASS';cases.append(dict(request=dict(base,coefficients=cs,word=word),response=ans))
bad=[('level0',dict(base,start_level=0)),('levelbool',dict(base,start_level=True)),('level5',dict(base,start_level=5)),('up_boundary',dict(base,word='V')),('down_boundary',dict(base,start_level=1,word='R')),('late_boundary',dict(base,word='FFFVFF')),('wrong_source',dict(base,source_ring='F3[t,e]/(e^9)')),('wrong_target',dict(base,target_ring='F3[t,d]/(d^26)')),('wrong_scalar',dict(base,coefficients=[False]*9)),('float',dict(base,coefficients=[1.0]*9)),('width10',dict(base,coefficients=[0]*10)),('too_large',dict(base,coefficients=[1000001]*9)),('too_negative',dict(base,coefficients=[-1000001]*9)),('word65',dict(base,word='FV'*32+'F')),('word_lowercase',dict(base,word='f')),('dt',dict(base,dt=1)),('bad_schema',dict(base,schema='other')),('extra',dict(base,full_complex=True)),('duplicate',json.dumps(base)[:-1]+',"word":"F"}'),('nonfinite',json.dumps(base).replace('[0, 0, 0, 0, 0, 0, 0, 0, 0]','[NaN,0,0,0,0,0,0,0,0]'))]
guards=[]
for name,req in bad:
 code,ans=runreq(req);assert code==2 and ans['status']=='REJECT',(name,code,ans);guards.append(dict(name=name,response=ans,exit_code=code))
counts.update(public_changed_valid=len(cases),public_invalid=len(guards),generated_source_components=36,target_envelope_components=108)
write('independent-checks-v1.json',dict(schema='Theory416WittExecutionIndependentChecks-v1',status='PASS',producer_seal=pin(seal),seal_mismatches=mismatches,counts=counts,profiles=profiles,operator_matrices_checked=matrices,source_closure_updates=ss,image_closure_updates=ts,protected_execution_review_credit=0,automatic_promotions=0))
write('changed-inputs-v1.json',dict(status='PASS',cases=cases,automatic_promotions=0));write('hostile-inputs-v1.json',dict(status='PASS',guards=guards,automatic_promotions=0))
print(json.dumps(dict(status='PASS',counts=counts)))
