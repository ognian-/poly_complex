import json,hashlib,runpy,copy,itertools,pathlib,gzip
from sage.all import QQ,matrix,PolynomialRing,LaurentPolynomialRing
P=pathlib.Path('campaign-code/theory378/geometry');O=pathlib.Path('campaign-code/theory378/review-geometry');checks=[]
def note(label,**kw):checks.append(dict(check=label,**kw))
# All final and primary frozen pins are validated, without execution of authors' constructors.
for fn in ['primary-seal-v1.json','seal-v1.json']:
 s=json.loads((P/fn).read_bytes());ps=s.get('files',s.get('artifacts',[]))
 if 'advisory'in s:ps=ps+[s['advisory']]
 for p in ps:
  b=pathlib.Path(p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
 note('sealed pins',file=fn,count=len(ps))
# Independent CM15 sign computation, selected conjugate slots, all-pair obstruction.
G=[u for u in range(15)if __import__('math').gcd(u,15)==1]
for t in [(1,6,5,2),(1,6,4,3)]:
 vs=[[1 if 1<=(a*pow(u,-1,15))%15<=7 else -1 for u in G]for a in t]
 assert all(vs[0][k]+vs[1][k]==vs[2][k]+vs[3][k]for k in range(8))
 slots=[vs[0],vs[1],[-x for x in vs[2]],[-x for x in vs[3]]]
 witnesses={str((i,j)):next(G[k]for k in range(8)if slots[i][k]==slots[j][k])for i,j in itertools.combinations(range(4),2)}
 note('CM15 all six pairings forced zero under rational Hodge maps',switch=t,embedding_witnesses=witnesses)
# CM19 quotient types independently from the actual three-branch quotient equation,
# without using the involution parity implementation for the invariant part.
r=json.loads((P/'CM19-all-symmetric-special-fibres-v1.json').read_bytes());target=set(r['target_type']);tests=0
for row in r['rows']:
 a,b=row['a'],row['b'];A=(-9*a)%19
 qt={(-j)%19 for j in range(1,19)if (j*(A+b))//19-(j*A)//19-(j*b)//19==1}
 assert qt==set(row['quotient_type'])
 total={(-j)%19:(j*(a+2*b))//19-(j*a)//19-2*((j*b)//19)for j in range(1,19)}
 pt={u for u in range(1,19)if total[u]-(u in qt)==1};assert pt==set(row['Prym_type'])
 for v in [qt,pt]:
  for u in range(1,19):assert {(u*x)%19 for x in v}!=target;tests+=1
note('CM19 independent quotient equation type reconstruction',curves=len(r['rows']),tests=tests,hits=0)
# Exact clutching identities reconstructed from stored full earlier transition and
# new explicit frames; this independently checks the actual proof certificates.
R=LaurentPolynomialRing(QQ,'y');y=R.gen();old=json.load(open('campaign-code/theory377/geometry/ruled-third-jet-weight-five-v1.json'))
M=matrix(R,[[R(R.fraction_field()(x))for x in row]for row in old['full_infinity_transition']]);gs=json.loads((P/'ruled-E35-explicit-splitting-gauges-v1.json').read_bytes())
for b in gs['blocks']:
 C=M.matrix_from_rows_and_columns(b['indices'],b['indices']);U=matrix(R,[[R(R.fraction_field()(z))for z in row]for row in b['old_chart_frame']]);V=matrix(R,[[R(R.fraction_field()(z))for z in row]for row in b['new_chart_frame_in_y_inverse']]);k=-b['splitting_degree']
 assert y**k*C.transpose()*V==U
 assert U.det()in QQ and V.det()in QQ and U.det()!=0 and V.det()!=0
 assert all(z==0 or z.valuation()>=0 for z in U.list()) and all(z==0 or z.degree()<=0 for z in V.list())
degrees=[0,-2,-3,-3,-4,-4,-4,-6,-6,-6,-10]
assert M.det().valuation()==sum(degrees)
assert [sum(max(0,k+d+1)for d in degrees)for k in range(13)]==[1,2,4,8,15,22,32,42,52,62,73,84,95]
note('ruled full nonlinear transition gauge verification',blocks=3,degree=sum(degrees))
# One exact primary ideal reconstructed rather than trusting receipt booleans.
R=PolynomialRing(QQ,6,'x');x=R.gens();rec=json.load(open('theory329-scroll-receiver.json'));F=R(rec['integral_cubic']);S=R.ideal([R(z)for z in rec['scroll_ideal']]);I=R.ideal([F,x[5],x[0]*x[2]-x[1]**2]);T=I.quotient(S)
assert T.saturation(R.ideal(x))[0]==T and S.intersection(T)==I and T.dimension()==3 and T.hilbert_polynomial().leading_coefficient()*2==3
note('cubic first actual saturated liaison independently reconstructed',Hilbert_polynomial=str(T.hilbert_polynomial()),integrality='Requires written purity and pinned no-plane theorem; no new full plane replay')
# APIs imported; supplied positive, changed-valid, independent sparse route and schema hostiles.
h=runpy.run_path(str(P/'hodge_cup_checker_v1.py'))['check'];g=runpy.run_path(str(P/'cycle_gram_checker_v1.py'))['check']
v=json.load(open(P/'hodge-valid-Ei-square-v1.json'));out=h(v);assert out['nonzero_four_cup']
sparse=copy.deepcopy(v);sparse['four_cup']={'kind':'sparse-alternating','entries':[{'indices':[0,1,2,3],'value':'1'}]};sp=h(sparse);assert sp['ordered_four_cup']==out['ordered_four_cup']
ch=copy.deepcopy(sparse);ch['sources'][0]['map']=[[str(QQ(z)*3)for z in row]for row in ch['sources'][0]['map']];co=h(ch);assert list(map(QQ,co['ordered_four_cup']))==[3*QQ(z)for z in sp['ordered_four_cup']]
note('Hodge API independent sparse determinant equals Pfaffian and scaled map',base=out['ordered_four_cup'],changed=co['ordered_four_cup'])
for name,edit in [('duplicate sparse coefficient',lambda d:d['four_cup']['entries'].append(copy.deepcopy(d['four_cup']['entries'][0]))),('boolean index',lambda d:d['four_cup']['entries'][0]['indices'].__setitem__(0,False)),('irrational pullback',lambda d:d['sources'][0]['map'][0].__setitem__(0,['1','1'])),('zero image',lambda d:d['sources'][0].__setitem__('map',[[0,0]for _ in range(4)])),('nonsquare source',lambda d:d['sources'][0]['projector'].pop())]:
 d=copy.deepcopy(sparse);edit(d)
 try:h(d)
 except (ValueError,TypeError) as e:note('Hodge hostile rejected',name=name,reason=str(e))
 else:raise AssertionError(name)
for filename in ['gram-E-square-index3-v1.json','gram-full-CM-fourth-observer-v1.json','gram-cubic329-residual-v1.json']:
 o=g(json.load(open(P/filename)));note('Gram API positive',input=filename,result=o)
G=matrix(QQ,[[0,1,1,1],[1,0,1,1],[1,1,0,2],[1,1,2,0]]);eta=matrix(QQ,1,4,[-1,-1,0,1]);assert (eta*G*eta.transpose())[0,0]==-2 and list((eta*G).row(0))==[0,0,0,-2]
assert G.det()==-4
note('actual divisor hidden class independently reconstructed',self_intersection=-2,determinant=-4)
for name,d in [('bool',{'schema':'SuppliedCycleGramInput-v1','gram':[[True]],'target_pairings':[1]}),('odd pairing',{'schema':'SuppliedCycleGramInput-v1','gram':[[0,1],[-1,0]],'target_pairings':[0,0]}),('singular',{'schema':'SuppliedCycleGramInput-v1','gram':[[1,1],[1,1]],'target_pairings':[1,1]})]:
 try:g(d)
 except ValueError as e:note('Gram hostile rejected',name=name,reason=str(e))
 else:raise AssertionError(name)
(O/'independent-checks-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks))
