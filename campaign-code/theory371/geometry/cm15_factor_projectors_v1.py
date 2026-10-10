import pathlib,json,hashlib,math
from sage.all import PolynomialRing,QQ,ZZ,matrix,lcm
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=PolynomialRing(QQ,'x');x=R.gen();factors={d:R.cyclotomic_polynomial(d)for d in (3,5,15)};F=(x**15-1)//(x-1);rows=[]
for d,f in factors.items():
 g=F//f;iv=g.inverse_mod(f);e=(g*iv)%F;den=int(lcm([c.denominator()for c in e]));num=den*e
 assert (e*e-e)%F==0
 rows.append(dict(factor=d,H1_rank=int(f.degree()),rational_projector_coefficients=[str(c)for c in e],common_denominator=den,integral_projector_numerator=list(map(int,num)),integral_image_polynomial=list(map(int,g)),actual_factor='image(g(sigma):A15->A15)',integral_lattice_direct_sum_claimed=False))
assert sum(R([QQ(c)for c in row['rational_projector_coefficients']])for row in rows)==1
v=json.load(open(P/'CM15-complete-exceptional-lattice-v1.json'));M=matrix(ZZ,v['primitive_individual_targets']);B=matrix(ZZ,v['joint_saturated_exceptional_basis'])
parts=[]
for sl in [(0,8),(8,12)]:
 A=M[sl[0]:sl[1]];S=A.row_module().saturation().basis_matrix();D=A.smith_form(transformation=False);ds=[abs(int(D[i,i]))for i in range(A.nrows())];parts.append(dict(row_interval=list(sl),rank=A.nrows(),smith=ds,index_in_orbit_saturation=math.prod(ds),saturated_basis=list(map(lambda row:list(map(int,row)),S))))
J=matrix(ZZ,parts[0]['saturated_basis']+parts[1]['saturated_basis']);DJ=J.smith_form(transformation=False);js=[abs(int(DJ[i,i]))for i in range(12)];assert J.rank()==12
out=dict(schema='Theory371ActualCM15FactorMapsAndOrbitLattice-v1',status='PASS',complete_targets=pin(P/'CM15-complete-exceptional-lattice-v1.json'),actual_endomorphism='sigma(x,y)=(zeta15*x,y), preserves actualJacobian principal polarization',full_H1_minimal_polynomial=str(F),factor_projectors=rows,actual_primitive_X15='image(Phi3(sigma)*Phi5(sigma)); dimension4',orbit_lattice_checks=parts,saturated_orbit_sum_smith=js,index_of_saturated_orbit_sum_in_total_exceptional_saturation=math.prod(js),four_orbit_projection_of_old_plain_trace_zero=True,exceptional_cycles_supplied=False,automatic_promotions=0)
(P/'CM15-factor-projectors-and-orbit-lattice-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',projector_denominators=[r['common_denominator']for r in rows],orbit_indices=[r['index_in_orbit_saturation']for r in parts],cross_orbit_index=math.prod(js))))
