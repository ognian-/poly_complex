from pathlib import Path
import json,hashlib,random,subprocess,sys
from math import gcd,prod
from collections import Counter
from witt_fvr_v1 import *
D=Path(__file__).parent;model=Model();S,T=model.source,model.target

def save(n,z):(D/n).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
def pin(p):
 p=str(p);b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def vec(width,a,c=1):v=[0]*width;v[a-1]=c;return v
# Strict structural well-definedness and all FVR identities on every cyclic generator.
checks=Counter();operators={}
for label,M in [('source',S),('target',T)]:
 operators[label]=[]
 for n in LEVELS:
  for op in 'FVR':
   if(op in'FR'and n==1)or(op=='V'and n==4):continue
   mm=M.matrix(n,op);mm['operator']=op;mm['kernel_image']=mono_classification(mm);operators[label].append(mm);checks['well_defined_operator_columns']+=M.width
  for a in range(1,M.width+1):
   v=vec(M.width,a);three=M.normalize(n,[3*x for x in v])
   if n<4:
    nn,w=M.apply(n,v,'V');nn,w=M.apply(nn,w,'F');assert nn==n and w==three;checks['FV_equals3']+=1
   if n>1:
    nn,w=M.apply(n,v,'F');nn,w=M.apply(nn,w,'V');assert nn==n and w==three;checks['VF_equals3']+=1
   if n>=3:
    nn,w=M.apply(n,v,'F');nn,w=M.apply(nn,w,'R');kk,z=M.apply(n,v,'R');kk,z=M.apply(kk,z,'F');assert nn==kk and w==z;checks['RF_equalsFR']+=1
   if n in(2,3):
    nn,w=M.apply(n,v,'V');nn,w=M.apply(nn,w,'R');kk,z=M.apply(n,v,'R');kk,z=M.apply(kk,z,'V');assert nn==kk and w==z;checks['RV_equalsVR']+=1
maps=[]
for n in LEVELS:
 mm=model.map_matrix(n);cl=mono_classification(mm);mm['kernel_image']=cl;maps.append(mm)
 # Independent exhaustive cyclic enumeration, not just gcd consequences.
 for a in range(1,10):
  imgs={};ker=[]
  for c in range(S.order(n,a)):
   im=tuple(model.map(n,vec(9,a,c)));imgs[im]=True
   if not any(im):ker.append(c)
  component=cl['components'][a-1];assert len(imgs)==component['image_order']and len(ker)==component['kernel_order'];checks['enumerated_cyclic_elements']+=S.order(n,a)
  for op in'FVR':
   if(op in'FR'and n==1)or(op=='V'and n==4):continue
   nn,sv=S.apply(n,vec(9,a),op);nn2,tv=T.apply(n,model.map(n,vec(9,a)),op);assert nn==nn2 and model.map(nn,sv)==tv;checks['ring_map_operator_squares']+=1
# Enumerate minimal closures from actual nine original generators and their images.
seedsource=[(4,j*3**(3-s),1,dict(seed_index=i,s=s,j=j))for i,(s,j)in enumerate(SEEDS)]
ss,sreceipt=closure(S,seedsource);assert all(c==1 for c in ss.values())
seedtarget=[]
for n,a,c,label in seedsource:
 im=model.map(n,vec(9,a,c))
 for aa,cc in enumerate(im,1):
  if cc:seedtarget.append((n,aa,cc,label))
ts,treceipt=closure(T,seedtarget)
for n,mm in zip(LEVELS,maps):assert [ts[n,a]for a in range(1,28)]==mm['kernel_image']['image_generator_strides']
# Polynomial boundary wrong-quotient control: actual degree0 minimal relations
# give order27, whereas the unquotiented order81 would produce imageorder27.
assert T.order(4,27)==27 and T.poly[4,27]==81
assert maps[3]['kernel_image']['components'][8]['image_order']==9
wrong_boundary_image=T.poly[4,27]//gcd(3,T.poly[4,27]);assert wrong_boundary_image==27
# A genuine new R guard: nine ambient image basis components alone are notR closed.
n,aa,c=op_term(4,3,'R',T.order);assert(n,aa,c)==(3,1,1) and aa%3!=0
# Independent source-basis formula evaluator uses rational weights, not a-index.
def direct_step(M,n,v,op):
 out=[0]*M.width;nn=n+1 if op=='V'else n-1
 for a,coef in enumerate(v,1):
  if not coef:continue
  w=Fraction(a,3**(n-1));num,den=w.numerator,w.denominator;s=0
  while den>1:den//=3;s+=1
  if op=='R':
   if s>=nn:continue
   nw=w;fac=1
  elif op=='F':nw=3*w;fac=num if s==1 else 1
  elif op=='V':
   nw=w/3
   if s==0 and num%3:fac=Fraction(3,num)
   else:fac=3
  aa=int(nw*3**(nn-1));assert Fraction(aa,3**(nn-1))==nw
  mod=M.order(nn,aa)
  if isinstance(fac,Fraction):fac=fac.numerator*pow(fac.denominator,-1,mod)
  out[aa-1]+=coef*fac
 return nn,M.normalize(nn,out)
rng=random.Random(416401);instances=[]
for trial in range(80):
 coefficients=[rng.randrange(-MAX_COEFFICIENT,MAX_COEFFICIENT+1)for _ in range(9)];level=rng.randrange(1,5);n=level;word=''
 for k in range(rng.randrange(1,7 if trial<40 else 41)):
  opts=([c for c in'FR']if n>1 else[])+(['V']if n<4 else[]);op=rng.choice(opts);word+=op;n+=1 if op=='V'else-1
 req=dict(schema='Theory416WittFVRRequest-v1',source_ring=SOURCE_RING,target_ring=TARGET_RING,start_level=level,coefficients=coefficients,word=word)
 ans=evaluate(req);n=level;sv=model.initial(coefficients,n);tv=model.map(n,sv)
 for op in word:
  nn,sv=direct_step(S,n,sv,op);nn2,tv=direct_step(T,n,tv,op);assert nn==nn2;n=nn
 assert ans['source']==S.describe(n,sv)and ans['target']==T.describe(n,tv);checks['independent_random_word_instances']+=1;checks['changed_words_nonzero_source']+=bool(ans['source']);checks['changed_words_nonzero_target']+=bool(ans['target'])
 instances.append(dict(request=req,response=ans))
# Public subprocess tests retain literal requests and outputs, including errors.
base=dict(schema='Theory416WittFVRRequest-v1',source_ring=SOURCE_RING,target_ring=TARGET_RING,start_level=4,coefficients=[17,-8,4,2,-3,7,5,-6,1],word='FRVFF')
public=[('mixed-return-FV',dict(base,word='FV'),0),('mixed-restriction-RF',dict(base,word='RF'),0),('mixed-VF-level3',dict(base,start_level=3,word='VF'),0),('mixed-double-F',dict(base,word='FF'),0),('mixed-word',base,0),('mixed-short',dict(base,word='F',coefficients=[5,2,-1,8,0,4,-2,1,6]),0),('kernel-n4',dict(base,word='',coefficients=[9,0,0,0,0,0,0,0,0]),0),('kernel-after-F',dict(base,word='F',coefficients=[9,0,0,0,0,0,0,0,0]),0),('image-vanishes-W1',dict(base,word='FFF'),0),('level2-initialize',dict(base,start_level=2,word='VFR'),0),('upper-boundary',dict(base,word='V'),2),('lower-boundary',dict(base,start_level=1,word='F'),2),('wrong-ring',dict(base,target_ring='F3[t,d]/(d^26)'),2),('wrong-coefficient-type',dict(base,coefficients=[True]+[0]*8),2),('wrong-coefficient-bound',dict(base,coefficients=[1000001]+[0]*8),2),('invalid-level',dict(base,start_level=5),2),('wrong-width',dict(base,coefficients=[1]*8),2),('wrong-word',dict(base,word='D'),2),('unsupported-dt',dict(base,dt=1),2)]
publicrows=[]
for name,req,code in public:
 result=subprocess.run([sys.executable,str(D/'witt_service_v1.py')],input=json.dumps(req),text=True,capture_output=True);assert result.returncode==code,(name,result.stdout,result.stderr);response=json.loads(result.stdout);assert response['status']==('PASS'if code==0 else'REJECT')
 save(name+'-request-v1.json',req);save(name+'-output-v1.json',response);publicrows.append(dict(name=name,request=pin(D/(name+'-request-v1.json')),output=pin(D/(name+'-output-v1.json')),exit_code=code));checks['public_cli_instances']+=1
# Duplicate-key JSON and floating coefficient hostile.
for text in [json.dumps(base)[:-1]+',"word":"F"}',json.dumps(dict(base,coefficients=[1.0]+[0]*8))]:
 p=subprocess.run([sys.executable,str(D/'witt_service_v1.py')],input=text,text=True,capture_output=True);assert p.returncode==2;publicrows.append(dict(raw_request=text,output=json.loads(p.stdout),exit_code=p.returncode));checks['public_cli_instances']+=1
# Actual induced FVR matrices on kernel, image and cokernel systems.
subsystems={name:{}for name in ['kernel','image','cokernel']}
for n,mm in zip(LEVELS,maps):
 cl=mm['kernel_image']
 subsystems['kernel'][n]=[dict(ambient_index=r['source_index'],stride=r['kernel_generator_coefficient'],order=r['kernel_order'])for r in cl['components']if r['kernel_order']>1]
 subsystems['image'][n]=[dict(ambient_index=a,stride=g,order=T.order(n,a)//g)for a,g in enumerate(cl['image_generator_strides'],1)if g<T.order(n,a)]
 subsystems['cokernel'][n]=[dict(ambient_index=a,stride=1,order=g)for a,g in enumerate(cl['image_generator_strides'],1)if g>1]
induced={name:[]for name in subsystems}
for name,levels in subsystems.items():
 ambient=S if name=='kernel'else T
 for n in LEVELS:
  for op in 'FVR':
   if(op in'FR'and n==1)or(op=='V'and n==4):continue
   nn=n+1 if op=='V'else n-1;src,dst=levels[n],levels[nn];indices={r['ambient_index']:i for i,r in enumerate(dst)};mat=[[0]*len(src)for _ in dst]
   for j,c in enumerate(src):
    nn2,w=ambient.apply(n,vec(ambient.width,c['ambient_index'],c['stride']),op);assert nn2==nn
    for a,v in enumerate(w,1):
     if name=='cokernel':
      if a in indices:
       i=indices[a];mat[i][j]=v%dst[i]['order']
     elif v:
      assert a in indices; i=indices[a];assert v%dst[i]['stride']==0;mat[i][j]=(v//dst[i]['stride'])%dst[i]['order']
    assert all(c['order']*mat[i][j]%d['order']==0 for i,d in enumerate(dst));checks['induced_kernel_image_cokernel_columns']+=1
   record=dict(operator=op,source_level=n,target_level=nn,source_orders=[r['order']for r in src],target_orders=[r['order']for r in dst],matrix=mat)
   record['kernel_image']=mono_classification(record);induced[name].append(record)
def apply_saved(rec,v):
 return [sum(a*b for a,b in zip(row,v))%m for row,m in zip(rec['matrix'],rec['target_orders'])]
def rank3(M):
 A=[[x%3 for x in row]for row in M];nr=len(A);nc=len(A[0])if nr else 0;r=0
 for c in range(nc):
  k=next((i for i in range(r,nr)if A[i][c]),None)
  if k is None:continue
  A[r],A[k]=A[k],A[r];v=pow(A[r][c],-1,3);A[r]=[(v*x)%3 for x in A[r]]
  for i in range(nr):
   if i!=r:
    q=A[i][c];A[i]=[(x-q*y)%3 for x,y in zip(A[i],A[r])]
  r+=1
  if r==nr:break
 return r
for name,recs in induced.items():
 by={(r['source_level'],r['operator']):r for r in recs}
 for n in LEVELS:
  orders=[r['order']for r in subsystems[name][n]]
  for j in range(len(orders)):
   e=vec(len(orders),j+1);three=[3*x%m for x,m in zip(e,orders)]
   if n<4:assert apply_saved(by[n+1,'F'],apply_saved(by[n,'V'],e))==three;checks['induced_FV_VF_RF_RV_identities']+=1
   if n>1:assert apply_saved(by[n-1,'V'],apply_saved(by[n,'F'],e))==three;checks['induced_FV_VF_RF_RV_identities']+=1
   if n>=3:assert apply_saved(by[n-1,'R'],apply_saved(by[n,'F'],e))==apply_saved(by[n-1,'F'],apply_saved(by[n,'R'],e));checks['induced_FV_VF_RF_RV_identities']+=1
   if n in(2,3):assert apply_saved(by[n+1,'R'],apply_saved(by[n,'V'],e))==apply_saved(by[n-1,'V'],apply_saved(by[n,'R'],e));checks['induced_FV_VF_RF_RV_identities']+=1
cokernel_ranks=[]
for rec in induced['cokernel']:
 assert set(rec['source_orders'])==set(rec['target_orders'])=={3};rk=rank3(rec['matrix']);assert rk=={'F':27,'V':0,'R':9}[rec['operator']]
 cokernel_ranks.append(dict(source_level=rec['source_level'],operator=rec['operator'],target_level=rec['target_level'],rank_mod3=rk))
catalog=dict(schema='Theory416ActualWittFVRModule-v1',status='PASS',source_ring=SOURCE_RING,target_ring=TARGET_RING,source_component_bases={str(n):[dict(basis=basis(n,a),order=S.order(n,a))for a in range(1,10)]for n in LEVELS},target_component_bases={str(n):[dict(basis=basis(n,a),order=T.order(n,a))for a in range(1,28)]for n in LEVELS},polynomial_ideal_derivatives={'source':S.degree0_ideal,'target':T.degree0_ideal},relation_closure_steps={'source':S.relation_closure_steps,'target':T.relation_closure_steps},weight_guard_checks={'source':S.bound_checks,'target':T.bound_checks},operators=operators,ring_map_matrices=maps,induced_subsystems=subsystems,induced_operator_matrices=induced,cokernel_operator_ranks=cokernel_ranks,bounded_comparison_complex={'degrees':{'minus1':'source q1 slice','zero':'target q1 envelope'},'differential':'actual e->d^3 map','cohomology':{'minus1':'kernel system','zero':'cokernel system'},'not_full_Witt_differential':True},source_minimal_closure_receipts=sreceipt,image_minimal_closure_receipts=treceipt,automatic_promotions=0)
save('finite-module-and-matrices-v1.json',catalog);save('changed-word-checks-v1.json',dict(schema='Theory416WittChangedWords-v1',status='PASS',instances=instances,automatic_promotions=0));save('public-cli-receipts-v1.json',dict(schema='Theory416WittPublicCLI-v1',status='PASS',rows=publicrows,automatic_promotions=0));save('validation-v1.json',dict(schema='Theory416WittFVRValidation-v1',status='PASS',checks=dict(checks),source_closure_components=36,target_envelope_components=108,wrong_boundary_control=dict(unquotiented_order=81,actual_order=27,wrong_image_order=wrong_boundary_image,actual_image_order=9),R_guard='Atlength4 targetD2,1 hasweight1/9; restrictionis nonzeroD2,1 atlength3 outside the nine ambient image weights, while restrictionof actual image3D2,1 vanishes. The27weight envelope retains this correctly.',automatic_promotions=0))
print(json.dumps(dict(status='PASS',checks=dict(checks),profiles=[dict(level=n,kernel=m['kernel_image']['kernel_cyclic_orders'],image=m['kernel_image']['image_cyclic_orders'])for n,m in zip(LEVELS,maps)])))
