import os,pathlib,json,hashlib
os.chdir('/home/ogi-agent/github/poly_complex')
import sympy as s
P=pathlib.Path('campaign-code/theory370/geometry')
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
z,t=s.symbols('z t');Phi=s.cyclotomic_poly(15,z);q=t**4-t**3-4*t**2+4*t+1
assert s.expand(s.resultant(Phi,z**2-t*z+1,z)-q**2)==0
poly=s.Poly(q,t);cuts=[(-2,-1),(-1,0),(1,s.Rational(3,2)),(s.Rational(3,2),2)]
assert [poly.count_roots(a,b) for a,b in cuts]==[1]*4
cm=json.load(open(P/'cm-character-kernel-exact-v1.json'));units=cm['calculations'][1]['units'];W=cm['calculations'][1]['reflex_matrix']
rows=[]
for u,row in zip(units,W):
 h=[2*v-1 for v in row];v=[h[0],h[6],-h[9],-h[11]];assert v[0]+v[1]==v[2]+v[3];rows.append(dict(galois_unit=u,source_v=v,theta_d_at_inverse_unit='v(u^-1), exact source convention retained'))
assert rows[0]['source_v']==[1]*4
out=dict(schema='Theory370CM15LiteralBallCarrierGuards-v1',status='PASS',primary_before_adapter=pin(P/'CM15-ball-source-before-adapter-v1.json'),field='E15=Q(zeta15), F15=Q(t), t=zeta15+zeta15^-1',real_minimal_polynomial=str(q),four_real_root_isolators=[list(map(str,p)) for p in cuts],Hermitian_form='diag(2,2,3−2t), linear in first argument',distinguished_place='zeta15=exp(2pi*i/15), t=2cos(2pi/15)>3/2',signature_at_distinguished=[2,1],other_place_signatures=[[3,0]]*3,anisotropic_argument='any E15-rational isotropic vector would remain isotropic at a positive-definite real completion, so is zero',lattice='O_E15^3',candidate_group='SU(diag(2,2,3−2t))(O_E15), sufficiently deep principal matrix level',candidate_surface=r'Gamma(N)\B², N deep enough for torsion-freeness and the source reference projective moduli construction',exact_sign_functions=rows,source_rational_Hodge_maps_supplied=False,finite_theta_Schwartz_inputs_supplied=False,common_projective_principal_level_constructed=False,nonzero_fourform_period_supplied=False,actual_exceptional_CH2_cycle_supplied=False,automatic_promotions=0)
(P/'cm15-ball-carrier-guards-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',sturm_counts=[int(poly.count_roots(a,b)) for a,b in cuts],sign_rows=len(rows))))
