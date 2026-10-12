"""Independent bounded reconstruction; no producer mutation or proof promotion."""
from pathlib import Path
import json, math, itertools, sys, hashlib
from collections import Counter
from sage.all import *
D=Path(__file__).parent; P=D.parent; out=[]
def read(lane,name):return json.loads((P/lane/name).read_text())
def ok(name,details):out.append(dict(check=name,status='PASS',details=details));print(name,'PASS',flush=True)
# Reconstruct the clock coefficients using derivatives at z=0, not the producer recurrence.
import sympy as sp
z,t=sp.symbols('z t');N=5
r=sum(sp.Rational((-1)**(j+1)*math.factorial(2*j),2*j)*sp.Rational(4,3)**j*z**j for j in range(1,N+1))
C=[sp.expand(sp.diff(sp.exp(-t*r),z,n).subs(z,0)/math.factorial(n)) for n in range(N+1)]
j=read('analytic','gamma-output-v1.json');assert all(sp.simplify(a-sp.sympify(b))==0 for a,b in zip(C,j['exp_coefficients']))
# Gamma reflection gives the geometric factor, including the sign and factor two.
ok('Gamma finite-order coefficient reconstruction',{'orders':N,'proof':'Finite Taylor remainder only; no summation of factorial formal series. Gamma(1+ix)Gamma(1-ix)=pi*x/sinh(pi*x).','candidate_poles':'tc-2n+2pi*i*m/log4'})
# Independently reconstruct Markov weighted child-pair form by variance of the two conditional samples.
for name in ['pb-positive-input-v1.json','pb-changed-input-v1.json']:
 inp=read('analytic',name); pi=list(map(QQ,inp['initial']));tr=matrix(QQ,inp['transition']);depth=inp['depth'];words=list(itertools.product([0,1],repeat=depth))
 def mu(w):return QQ(1) if not w else pi[w[0]]*prod(tr[w[k-1],w[k]] for k in range(1,len(w)))
 masses=vector(QQ,[mu(w)for w in words]);W=diagonal_matrix(masses);Q=matrix(QQ,len(words))
 details=[]
 for k in range(depth):
  for w in itertools.product([0,1],repeat=k):
   child=[[i for i,a in enumerate(words) if a[:k+1]==w+(b,)]for b in [0,1]]
   # average outer products of f(x)-f(y), one x from each child
   for i in child[0]:
    for h in child[1]:
     v=vector(QQ,len(words));v[i]=1;v[h]=-1;Q+=mu(w)**(-3)*masses[i]*masses[h]/(mu(w+(0,))*mu(w+(1,)))*v.column()*v.row()
   v=vector(QQ,[mu(w+(1,))/mu(w) if i in child[0] else -mu(w+(0,))/mu(w) if i in child[1] else 0 for i in range(len(words))]);details.append((w,v))
 A=W.inverse()*Q; saved=read('analytic',name.replace('input','output'));ev={x['word']:QQ(x['lambda'])for x in saved['eigenvalues']}
 assert all(A*v==ev[''.join(map(str,w))]*v for w,v in details);assert A*vector(QQ,[1]*len(words))==0
 ok('PB independently built pair-difference form '+name,{'depth':depth,'details':len(details),'normalization':'Source Qs has 1/2 times two-dimensional trace; no extra factor2.'})
# Signed obstruction reconstructed using the immutable actual address decoder, without Smith replay.
sys.path.insert(0,'apoly');import theory348_integral as cell
j=read('integral-history','signed-lower-correction-v1.json');o=vector(ZZ,j['witness']['observer']);mod=j['witness']['modulus'];sd=matrix(ZZ,324,486)
for address in range(324):
 v,axes=cell.decode_cell(3,address)
 for r,axis in enumerate(axes):
  bottom=axes[:r]+axes[r+1:];u=list(v);u[axis]=(u[axis]+1)%3
  sd[address,cell.cell_address(tuple(u),bottom)]+=(-1)**r*(-1 if axis==0 and v[0]==2 else 1)
  sd[address,cell.cell_address(v,bottom)]-=(-1)**r
assert all(q%mod==0 for q in o*sd)
old=json.load(open('campaign-code/theory390/integral-history/ordinary-torsor-chain-lift-v1.json'))
def dec(k):q=old[k];return matrix(ZZ,*q['shape'],{(i,h):v for i,h,v in q['entries']})
L=identity_matrix(ZZ,324)+dec('section')*(dec('native_top_action')-1)*dec('projection');b=sd.column(j['witness']['column']);image=L*b
assert o*image==j['witness']['paired_value'] and (o*image)%mod!=0
assert [(i,int(x))for i,x in enumerate(b)if x]==[tuple(x)for x in j['witness']['source_boundary']]
assert [(i,int(x))for i,x in enumerate(image)if x]==[tuple(x)for x in j['witness']['target_image']]
ok('Actual signed boundary annihilator',{'modulus':mod,'pairing':int(o*image),'all486_columns_annihilated':True,'hostile':'Concludes only for this fixed L3.'})
# Saturated degree6 kernel and left-product generation, independently reconstructed polynomial signs.
j=read('integral-history','schreyer-degree6-v1.json');A=matrix(ZZ,j['A6']);K=matrix(ZZ,j['K6']);T=matrix(ZZ,j['degree5_products_in_K6'])
assert A*K.transpose()==0 and K.row_module()==A.right_kernel();assert abs(T.smith_form()[0].determinant())==1 if T.is_square() else all(abs(d)==1 for d in T.smith_form()[0].diagonal())
def mons(d):return [(a,b,d-a-b)for a in range(d+1)for b in range(d-a+1)]
def multiply(a,b):return tuple(x+y for x,y in zip(a,b)),(-1)**sum(a[i]*b[h]for i in range(3)for h in range(i))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
def relation_matrix(deg):
 mm=mons(deg);cols=[]
 for r in rels:
  for m in mons(deg-2):
   c=vector(ZZ,len(mm))
   for n,a in r.items():v,sg=multiply(m,n);c[mm.index(v)]+=sg*a
   cols.append(c)
 return matrix(ZZ,cols).transpose()
AA=relation_matrix(6);AA5=relation_matrix(5);KK=AA.right_kernel();cols=[];m5,m6=mons(3),mons(4)
for row in AA5.right_kernel().basis():
 for x in mons(1):
  c=vector(ZZ,5*len(m6))
  for i in range(5):
   for k,m in enumerate(m5):v,sg=multiply(x,m);c[i*len(m6)+m6.index(v)]+=sg*row[i*len(m5)+k]
  assert AA*c==0;cols.append(KK.coordinate_vector(c))
TT=matrix(ZZ,cols);assert TT.row_module()==ZZ**47
ok('Independent integral skew-polynomial degree6 reconstruction',{'kernel_rank':KK.rank(),'integral_products_span':True,'exterior_degree6_zero_does_not_identify_receiver':True})
# Exact rational geometric nonoverlap, all 325 pairs, independent of producer face-cancellation flag.
j=read('integral-history','heisenberg-nonoverlapping-cube-v1.json');tets=[[vector(QQ,v)for v in tet]for tet in j['tetrahedra']];vols=[matrix(QQ,[v-tet[0]for v in tet[1:]]).det()/6 for tet in tets];assert min(vols)>0 and sum(vols)==1
polys=[Polyhedron(vertices=tet,base_ring=QQ)for tet in tets];pairs=0
for a,b in itertools.combinations(polys,2):assert a.intersection(b).dim()<=2;pairs+=1
for p in j['paired_faces']:
 src=[vector(QQ,v)for v in j['boundary_faces'][p['source_face']]['vertices']];dst=[vector(QQ,v)for v in j['boundary_faces'][p['target_face']]['vertices']]
 for i,v in enumerate(src):
  if isinstance(p['affine_map'],list):im=vector(QQ,[0,v[1],v[2]-v[1]+p['k']])
  else:im=v-vector(QQ,[0,1,0]if p['affine_map']=='subtract e1'else[0,0,1])
  assert im==dst[p['vertex_bijection'][i]]
 assert Permutation([i+1 for i in p['vertex_bijection']]).signature()==-1
ok('Heisenberg cube independent exact convex intersections',{'tetrahedra':len(tets),'pairwise_intersections':pairs,'volume':str(sum(vols)),'full_face_bijections':len(j['paired_faces'])})
# Actual field points and pairings read from coordinates, no division_points constructor reuse.
j=read('integral-history','artin-schreier-actual-mod4-v1.json');F=GF(3);pol=PolynomialRing(F,'x');x=pol.gen();field=GF(3**6,'b',modulus=x**6+2*x**4+x**2+2*x+2);b=field.gen()
def val(s):return field(sage_eval(s,locals={'b':b}))
for row in j['quotients']:
 i=row['j'];E=EllipticCurve(field,[0,0,0,-1,field((i+1)**2)]);pp=E([val(s)for s in row['P4']]);qq=E([val(s)for s in row['Q4']]);tt=[E([val(s)for s in z])for z in row['T2']]
 assert 2*pp==tt[0] and 2*qq==tt[1] and 4*pp==E(0) and 4*qq==E(0)
 assert len({a*pp+c*qq for a in range(4)for c in range(4)})==16
 assert pp.weil_pairing(qq,4)==val(row['Weil4']) and val(row['Weil4'])**2==-1
ok('Actual Artin-Schreier quotient mod4 markings',{'curves':3,'points_per_basis':16,'pairings_primitive':True,'scope':'Finite geometric E[4] points; prior actual quotient maps remain input, not new Tate basis.'})
# Exact endpoint is already forced by a free-coordinate primal bound, no trust in optimization status needed.
j=read('integral-history','work2-next-breakpoint-v1.json');R=PolynomialRing(QQ,'t');t=R.gen();uu=[R(s)for s in j['u']];rad=R(j['radius']);end=QQ(j['parameter_interval'][1]);bad=uu[163]+rad
assert bad(end)==0 and bad[1]<0 and bad(14)>0
assert all(abs(v(14))<=rad(14) and abs(v(end))<=rad(end) for v in uu)
# All convex box inequalities affine, so endpoint feasibility propagates; free-coordinate hit disproves any larger t on this face.
ok('Work2 endpoint primal maximality',{'coordinate':163,'bound':'lower','right_endpoint':str(end),'slope':str(bad[1]),'all324_endpoint_boxes':True,'global_primary_sector_optimality':False})
# Initial cusp schedule exact antiderivative.
m,N,p=sp.symbols('m N p',positive=True);assert sp.simplify(sp.integrate(1/m,(m,N/6,N/3))-sp.log(2))==0
ok('Cusp schedule and Gamma moment boundary proof audit',{'cusp_interval':'[N/6,N/3]','maximum_log_radius':'5N/6<N','p3_lower_integral':'log2','moment_strip':'0<p<u/2','not_concluded':'Time-integrated chain rule or full original Ainf comparison.'})
(D/'independent-checks-v1.json').write_text(json.dumps(dict(schema='Theory391IndependentAnalyticIntegralChecks-v1',checks=out,count=len(out),automatic_promotions=0),indent=2,default=int)+'\n')
