from sage.all import *
from pathlib import Path
import ast,json,itertools,time
D=Path(__file__).parent;start=time.time();old=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py');tree=ast.parse(old.read_text());nodes=[]
for node in tree.body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='n'for t in node.targets):break
 nodes.append(node)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'));D=Path(__file__).parent
ops={2:l2,3:l3,4:l4,5:l5}
for n,path,key in [(6,'campaign-code/theory424/geometry/moment-arity6-output-v2.json','arity6_canonical_values'),(7,'campaign-code/theory425/geometry/moment-arity7-output-v1.json','arity7_canonical_values')]:
 ops[n]={tuple(zip(row['degrees'],row['basis_indices'])):vector(K,list(map(K,row['value'])))for row in json.load(open(path))[key]}
# Minimal common polynomial scaling N*g^a among this specified family, retaining full exact coefficients.
prime_exp={};a=0;denrows=[]
for n,tab in ops.items():
 for xx,vv in tab.items():
  for c in vv:
   if not c:continue
   den=c.denominator();const=den.leading_coefficient();gp=den.degree();assert den==const*g**gp
   a=max(a,int(ceil(QQ(gp)/(n-1))))
   for nc in c.numerator():
    for p,k in (nc/const).denominator().factor():prime_exp[p]=max(prime_exp.get(p,0),int(ceil(QQ(k)/(n-1))))
N=prod(p**e for p,e in prime_exp.items());scale=R(N)*g**a;rows=[];special=[]
for n,tab in ops.items():
 nonzero=0;constants=[]
 for xx,vv in tab.items():
  for j,c in enumerate(vv):
   f=R(scale**(n-1)*c);assert all(z.denominator()==1 for z in f)
   if f(0):nonzero+=1;constants.append(dict(inputs=xx,output=j,value=str(f(0))))
 rows.append(dict(arity=n,coefficient_values=len(tab)*3,integral_polynomial=True,g0_nonzero_coefficients=nonzero));special+=constants
assert all(R(c).denominator()==1 for v in dtab.values()for c in v)
# Necessary binary cyclic condition B([x,y],z)=B(x,l2(y,z)), degrees0,0,1.
# This is independent of any higher cyclic convention or Floer construction.
cyclic=[]
for gv in [1,2,0]:
 equations=[]
 for x,y,z in itertools.product(range(3),repeat=3):
  comm=l2[((0,x),(0,y))];act=l2[((0,y),(1,z))];co=[QQ(0)]*9
  for i in range(3):co[3*i+z]+=QQ(comm[i](g=gv))
  for j in range(3):co[3*x+j]-=QQ(act[j](g=gv))
  equations.append(co)
 A=matrix(QQ,equations);ker=A.right_kernel_matrix();S=PolynomialRing(QQ,ker.nrows(),'c');cs=S.gens();generic=sum((cs[j]*matrix(S,3,3,list(ker[j]))for j in range(ker.nrows())),zero_matrix(S,3));det=generic.det()
 cyclic.append(dict(g=gv,linear_constraints=A.nrows(),rank=A.rank(),pairing_space_dimension=ker.nrows(),pairing_basis=[list(map(str,row))for row in ker],generic_pairing_determinant=str(det),perfect_pairing_possible=bool(det!=0)))
# Symbolic full-rank certificate: a nonzero 9x9 minor is a pure g monomial.
equations=[]
for x,y,z in itertools.product(range(3),repeat=3):
 comm=l2[((0,x),(0,y))];act=l2[((0,y),(1,z))];co=[K(0)]*9
 for i in range(3):co[3*i+z]+=comm[i]
 for j in range(3):co[3*x+j]-=act[j]
 equations.append(co)
Ag=matrix(K,equations);ids=Ag.transpose().pivots();minor=Ag.matrix_from_rows(ids).det();assert len(ids)==9
assert minor.numerator().number_of_terms()==1 and minor.denominator().number_of_terms()==1
symbolic=dict(rank=9,row_indices=list(ids),minor=str(minor),conclusion='Every nonzero g over characteristic zero has only the zero necessary degree-one strict cyclic binary pairing.')
# A changed g=2 specialization of every higher operation lies in the displayed finite-index lattice.
for gv in [1,2,3]:
 for n,tab in ops.items():
  for vv in tab.values():assert all((scale(gv)**(n-1)*c(g=gv)).denominator()==1 for c in vv)
out=dict(schema='Theory426MomentIntegralReesAndCyclicProbe-v1',status='PASS',receiver='Unchanged actual tracefree cellular sl2 differential and l2..l7; restricted/scaled lattice explicitly distinguished',scale=str(scale),minimal_within_common_N_times_g_power_family=True,prime_exponents={str(p):int(e)for p,e in prime_exp.items()},arity_rows=rows,g0_values=special,changed_g_values=[1,2,3],cyclic_pairings=cyclic,symbolic_cyclic_certificate=symbolic,proof='Set eprime=scale*e. Each n-ary coefficient becomes scale^(n-1) l_n; the exact denominators determine minimal nonnegative prime exponents and g power in this common-scaling family. The differential is unchanged and integral. All identities through arity7 follow by conjugation after inverting scale and hold over Z[g] because this ring injects into Q(g). Thus specialization atg0 is an honest modified finite L-infinity structure througharity7, without claiming an all-arity extension. The map back to the original lattice is multiplication byscale and degenerates atg0.',cyclic_guard='The displayed necessary degree-one binary pairing condition fails perfectness at nonzero g if determinant is identicallyzero. This obstructs a strict cyclic realization with unchanged l2 and such a pairing; homotopy-cyclic structures, changed operations, other degrees and actual Floer adapters remain open.',guard='Not a unimodular integral repair of the original lattice, not all-arity or divided-power operations. No transfer of source rational cancellation theorem to characteristic2/3 or failed source degree hypotheses. Native Floer/brane/quilt/Novikov and physical insertion comparisons remain missing.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'moment-integral-cyclic-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS scale',scale,'cyclic',[(x['g'],x['pairing_space_dimension'],x['generic_pairing_determinant'])for x in cyclic])
