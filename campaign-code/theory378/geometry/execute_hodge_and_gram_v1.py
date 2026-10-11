import json,pathlib,runpy,hashlib,copy,datetime,itertools
from sage.all import CyclotomicField,QQ,matrix,vector,identity_matrix,block_diagonal_matrix
P=pathlib.Path(__file__).parent
HC=runpy.run_path(str(P/'hodge_cup_checker_v1.py'))['check'];GC=runpy.run_path(str(P/'cycle_gram_checker_v1.py'))['check']
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(x):return [str(a)for a in x.list()] if hasattr(x,'list') else str(x)
def km(M):return [[enc(x)for x in row]for row in M.rows()]
def qm(M):return [[str(x)for x in row]for row in M.rows()]
def save(name,o):f=P/name;f.write_text(json.dumps(o,indent=2)+'\n');return pin(f)
records=[]
K=CyclotomicField(4);ii=K.gen();J=matrix(QQ,[[0,-1],[1,0]]);Q=(identity_matrix(K,2)-ii*J)/2
R=block_diagonal_matrix(Q,Q);B=block_diagonal_matrix(-J,-J)
sources=[]
for block,sgn,scale in [(0,1,QQ(1)/2),(1,1,3),(0,-1,5),(1,-1,7)]:
 H=matrix(QQ,4,2,lambda r,c:scale if r==2*block+c else 0);a=vector(K,[1,-sgn*ii]);sources.append(dict(projector=km(Q),map=qm(H),alpha=[enc(x)for x in a],hodge_type='10' if sgn==1 else'01'))
d=dict(schema='MarkedCyclotomicHodgeFourCupInput-v1',cyclotomic_order=4,receiver_projector=km(R),sources=sources,four_cup=dict(kind='polarization-pfaffian',alternating_pairing=qm(B),multiplier='1'),receiver='Actual E_i x E_i; H1 basis dx1,dy1,dx2,dy2; integral orientation dx1 dy1 dx2 dy2')
ref=save('hodge-valid-Ei-square-v1.json',d);r=HC(d);assert r['nonzero_four_cup'];records.append(dict(id='Ei-square-rational-maps',input=ref,result=r))
for kind in ['changed-valid','nonhodge','wrong-slot','zero-alpha','degenerate-pairing','wrong-projector','nonsymmetric-field-bool']:
 c=copy.deepcopy(d)
 if kind=='changed-valid':c['sources'][0]['map'][0][0]='2';c['sources'][0]['map'][1][1]='2'
 elif kind=='nonhodge':c['sources'][0]['map'][0][0]='2'
 elif kind=='wrong-slot':c['sources'][0]['hodge_type']='01'
 elif kind=='zero-alpha':c['sources'][0]['alpha']=[0,0]
 elif kind=='degenerate-pairing':c['four_cup']['alternating_pairing']=[['0']*4 for _ in range(4)]
 elif kind=='wrong-projector':c['receiver_projector'][0][0]='3'
 else:c['sources'][0]['map'][0][0]=True
 ref=save('hodge-'+kind+'-v1.json',c)
 try:r=HC(c);assert kind=='changed-valid';records.append(dict(id=kind,input=ref,result=r))
 except ValueError as e:assert kind!='changed-valid';records.append(dict(id=kind,input=ref,rejected=True,reason=str(e)))
# Full source universal CM modules for both original switches.
K=CyclotomicField(15);z=K.gen();G=[1,2,4,7,8,11,13,14];N=matrix(K,[[z**(u*k)for k in range(8)]for u in G]);Ni=N.inverse();t=z+z**-1;delta=z-z**-1
old=json.load(open('campaign-code/theory372/geometry/CM15-principal3-surface-and-both-switch-inputs-v1.json'));lines={x['label']:x for x in old['theta_line_coefficients']}
cm=[]
for si,sw in enumerate(old['exceptional_switches']):
 labs=sw['normalized_holomorphic_source_labels'];types=[];projs=[];psis=[];alphas=[];signs=[]
 for j,a in enumerate(labs):
  v=[1 if (a*pow(u,-1,15))%15<=7 else -1 for u in G];types.append(v);D=matrix.diagonal(K,[(x+1)//2 for x in v]);Pj=Ni*D*N;assert Pj*Pj==Pj and Pj+Pj.conjugate()==1;projs.append(Pj)
  # Actual source b_a has signs -v at positive-imaginary representatives.
  coef=lines[a]['coefficient_vector'];b=sum(QQ(x)*t**k for k,x in enumerate(coef));xi=delta*b
  Psi=matrix(QQ,8,8,lambda r,c:(xi*z**r*z**(-c)).trace());assert Psi.is_skew_symmetric() and Psi.det()!=0;psis.append(Psi)
  lam=1 if j<2 else 14;alpha=Ni*vector(K,[1 if u==lam else 0 for u in G]);alphas.append(alpha);signs.append([v[G.index((g*lam)%15)]for g in G])
 assert all(types[0][i]+types[1][i]==types[2][i]+types[3][i]for i in range(8))
 pairs=[dict(slots=[i,j],galois_type_sum=[signs[i][k]+signs[j][k]for k in range(8)],opposite_at_all_embeddings=all(signs[i][k]+signs[j][k]==0 for k in range(8)))for i,j in itertools.combinations(range(4),2)]
 assert not any(x['opposite_at_all_embeddings']for x in pairs)
 RP=block_diagonal_matrix(*projs);BP=block_diagonal_matrix(*psis);src=[]
 for j in range(4):
  H=matrix(QQ,32,8,lambda r,c:1 if r==8*j+c else 0);kind='10'if j<2 else'01';src.append(dict(projector=km(projs[j]),map=qm(H),alpha=[enc(x)for x in alphas[j]],hodge_type=kind))
 obj=dict(schema='MarkedCyclotomicHodgeFourCupInput-v1',cyclotomic_order=15,receiver_projector=km(RP),sources=src,four_cup=dict(kind='polarization-pfaffian',alternating_pairing=qm(BP),multiplier='1'),receiver=f'Smooth ample completeintersection surface in product of four actual B(v), switch{si+1}; normalized Lefschetz cup tensor; actual volume factor nonzero and immaterial for vanishing')
 ref=save(f'hodge-CM15-switch{si+1}-v1.json',obj);res=HC(obj);assert not res['nonzero_four_cup'];cm.append(dict(switch=si+1,labels=labs,embedding_order=G,source_signs=types,selected_slot_galois_signs=signs,pairability=pairs,H1_rank=32,abelian_dimension=16,source_maps='Inclusions via four actual projection maps restricted to a common smooth ample CI surface',input=ref,result=res))
# Literal cycle Gram source on actual E x E, changed integral generator scale3.
G0=[[0,1,3],[1,0,3],[3,3,0]];o=dict(schema='SuppliedCycleGramInput-v1',gram=G0,target_pairings=[1,1,0],receiver='Actual E x E; divisors A=E x0, B=0x E, 3Delta; target Delta')
ref=save('gram-E-square-index3-v1.json',o);r=GC(o);assert r['coordinates']==['0','0','1/3'];grams=[dict(input=ref,result=r)]
o2=copy.deepcopy(o);o2['target_pairings']=[1,1,6];o2['receiver']='Same basis; actual target A+B';ref=save('gram-E-square-changed-valid-v1.json',o2);r=GC(o2);assert r['coordinates']==['1','1','0'];grams.append(dict(input=ref,result=r))
for k,c in [('singular',dict(schema='SuppliedCycleGramInput-v1',gram=[[1,1],[1,1]],target_pairings=[1,0])),('nonsymmetric',dict(schema='SuppliedCycleGramInput-v1',gram=[[0,1],[2,0]],target_pairings=[1,1]))]:
 ref=save('gram-hostile-'+k+'-v1.json',c)
 try:GC(c);raise AssertionError('Hostile accepted')
 except ValueError as e:grams.append(dict(input=ref,rejected=True,reason=str(e)))
save('hodge-and-gram-execution-v1.json',dict(schema='Theory378GeometryPaperExecution-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),hodge_checker=pin(P/'hodge_cup_checker_v1.py'),gram_checker=pin(P/'cycle_gram_checker_v1.py'),hodge_runs=records,CM15=cm,gram_runs=grams,native_ports=0,automatic_promotions=0,geometry_verified_by_code=False,public_invocations=['campaign-code/theory361/run-python.sh campaign-code/theory378/geometry/hodge_cup_checker_v1.py campaign-code/theory378/geometry/hodge-CM15-switch1-v1.json','python campaign-code/theory378/geometry/cycle_gram_checker_v1.py campaign-code/theory378/geometry/gram-E-square-index3-v1.json']))
print('PASS',len(records),'general Hodge runs',len(cm),'actual CM15 switch runs',len(grams),'cycle Gram runs')
