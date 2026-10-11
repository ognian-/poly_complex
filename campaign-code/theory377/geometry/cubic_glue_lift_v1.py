from sage.all import *
import json,pathlib,itertools
P=pathlib.Path(__file__).resolve().parent;D=json.load(open(P/'cubic329-all20-projective-GF7-v1.json'));k=GF(7);r=PolynomialRing(k,names=['a'+str(i)for i in range(9)]);a=r.gens();pl=[];records=[]
for row in D['charts']:
 d=row['result'];piv=d['pivots'];non=[j for j in range(6)if j not in piv]
 if d['unit_ideal']:continue
 G=[r(f)for f in d['basis']];assert len(G)==9 and all(f.degree()==1 for f in G)
 L=matrix(k,[[f.monomial_coefficient(x)for x in a]for f in G]);v=-vector(k,[f.constant_coefficient()for f in G]);sol=L.solve_right(v);assert L.rank()==9
 M=matrix(k,3,6)
 for i in range(3):
  M[i,piv[i]]=1
  for j in range(3):M[i,non[j]]=sol[3*i+j]
 coords=vector(k,[M.matrix_from_columns(c).det()for c in itertools.combinations(range(6),3)]);coords/=next(c for c in coords if c)
 pl.append(tuple(coords));records.append(dict(pivots=piv,point=list(map(int,sol)),row_matrix=[[int(x)for x in t]for t in M.rows()],normalized_Plucker=list(map(int,coords))))
assert len(set(pl))==1 and len(records)==17
piv=(0,1,2);rZ=PolynomialRing(ZZ,names=['a'+str(i)for i in range(9)]);a=rZ.gens();T=PolynomialRing(rZ,names=['u','v','w']);u=T.gens();coords=[u[0],u[1],u[2]]+[sum(a[3*i+j]*u[i]for i in range(3))for j in range(3)]
X=PolynomialRing(ZZ,names=['x'+str(i)for i in range(6)]);F=X(json.load(open('theory329-scroll-receiver.json'))['integral_cubic']);eq=list(F(*coords).coefficients());pt=vector(ZZ,records[0]['point']);assert all(f(*pt)%7==0 for f in eq)
Jac=matrix(k,[[f.derivative(x)(*pt)for x in a]for f in eq]);rhs=vector(k,[-ZZ(f(*pt))//7 for f in eq]);rank=Jac.rank();aug=Jac.augment(rhs.column()).rank();left=Jac.left_kernel().basis_matrix();witness=next((v for v in left.rows()if v*rhs),None)
sol49=None
if witness is None:sol49=list(map(int,pt+7*vector(ZZ,Jac.solve_right(rhs))))
out=dict(schema='Theory377Cubic329ProjectiveSpecialFibreAndLift-v1',prime=7,all20_completed=True,unit_charts=3,reduced_singleton_charts=17,glued_geometric_fibre='Spec F7',chart_records=records,all_same_Plucker=True,integral_equations=list(map(str,eq)),lift_chart=list(piv),point_mod7=list(map(int,pt)),equation_values=list(map(lambda f:int(f(*pt)),eq)),Jacobian=[[int(x)for x in r]for r in Jac.rows()],rhs=list(map(int,rhs)),Jacobian_rank=rank,augmented_rank=aug,mod49_solution=sol49,obstruction_left_vector=list(map(int,witness))if witness is not None else None,obstruction_value=int(witness*rhs)if witness is not None else None,automatic_promotions=0)
(P/'cubic329-projective-gluing-mod49-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ["chart_records","integral_equations","Jacobian"]},default=int))
