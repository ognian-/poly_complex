"""New offdiagonal curve functionals and exact invariant degree image, no Chow quotient assumption."""
exec(open('campaign-code/theory387/geometry/cm11_special_orbits_v1.py').read().split('out=dict(schema=')[0])
# Use exact 25-coordinate divisor pairing vectors; actual curve recipes include old and new.
labelsC=['C'];CV=[vector(QQ,[half(a)for a in D])]
for k in range(1,11):
 f=add(one,mon(k,0));CV.append(vector(QQ,[half(mul(a,mul(f,adj(f))))for a in D]));labelsC.append(f'(1+zeta^{k})_*C')
for k in range(11):
 f=add(add(one,mon(k,0)),mon(0,1));CV.append(vector(QQ,[half(mul(a,mul(f,adj(f))))for a in D]));labelsC.append(f'(1+zeta^{k}+pi)_*C')
A=matrix(QQ,CV);assert all(v.denominator()==1 for v in A.list());A=A.change_ring(ZZ);L=A.row_module().basis_matrix();r=L.nrows()
Fc=F.inverse().transpose();LM=matrix(QQ,[L.solve_left(v*Fc)for v in L.rows()]);assert all(v.denominator()==1 for v in LM.list());LM=LM.change_ring(ZZ);assert LM**5==1
I=(LM-1).left_kernel().basis_matrix();IL=I*L;degrees=list(map(int,IL.column(0)));degree_image=int(gcd(degrees))
old=A[:11,:].row_module();outside=[v not in old for v in A[11:,:].rows()]
# Old span has no offdiagonal entries; new ones do.
assert any(outside)
out=dict(schema='Theory387CM11EnlargedCurveFunctionalLattice-v1',cycle_labels=labelsC,pairing_matrix=[list(map(int,row))for row in A.rows()],rank=r,old_rank=old.rank(),outside_old_lattice=outside,lattice_basis=[list(map(int,row))for row in L.rows()],galois_matrix=[list(map(int,row))for row in LM.rows()],fixed_lattice_basis=[list(map(int,row))for row in IL.rows()],invariant_rank=I.nrows(),invariant_theta_degrees=degrees,invariant_degree_image=f'{degree_image}Z',functional_relations_are_not_Chow_relations=True,actual_C5_invariant_cycles_have_image_in_this_fixed_functional_lattice=True,degree1_descent_possible_in_this_functional_lattice=(degree_image==1),automatic_promotions=0)
(P/'CM11-enlarged-curve-lattice-v1.json').write_text(json.dumps(out,indent=2,default=int));print('PASS',r,I.nrows(),degree_image,'old',old.rank(),flush=True)
