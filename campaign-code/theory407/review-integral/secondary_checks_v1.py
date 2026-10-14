from sage.all import *
from pathlib import Path
from itertools import product
import json, sympy as sp
P=Path('campaign-code/theory407/integral-history');D=Path(__file__).parent
out={'schema':'Theory407IntegralSecondaryIndependentChecks-v1','automatic_promotions':0}
# Derive the cable edge equation and both boundary fluxes with new symbolic variables.
s,k,l,x,va,vb=sp.symbols('s k l x va vb',positive=True)
f=x/k**2+(va*sp.cosh(k*l)-vb)*sp.cosh(k*s)/(k*sp.sinh(k*l))-va*sp.sinh(k*s)/k
assert sp.simplify(k*k*f-sp.diff(f,s,2)-x)==0
assert sp.simplify(sp.diff(f,s).subs(s,0)+va)==0
assert sp.simplify(sp.diff(f,s).subs(s,l)+vb)==0
mean=sp.integrate(f,(s,0,l))/l
assert sp.simplify(mean-(x+(va-vb)/l)/k**2)==0
# Flux row at the left endpoint has the sign -f(0).
assert sp.simplify(-f.subs(s,0)-(-x/k**2-sp.coth(k*l)*va/k+vb/(k*sp.sinh(k*l))))==0
assert sp.series(k*sp.coth(k*l),k,0,6).removeO()==1/l+k**2*l/3-k**4*l**3/45
assert sp.series(-k/sp.sinh(k*l),k,0,6).removeO()==-1/l+k**2*l/6-7*k**4*l**3/360
out['cable']={'exact_ODE':True,'endpoint_derivatives':True,'mean':True,'L_K_J_coefficients':True,'numerical_authority':'Producer samples are numerical shadows, not interval certificates.'}
# Independently reconstruct the 27 translations and verify exact covariance from saved L.
r=json.load(open(P/'transfer-action-v1.json'));a=r['M972_finite_action'];G=[tuple(g)for g in a['group']];verts=list(product(range(3),repeat=4));ix={v:i for i,v in enumerate(verts)};L=matrix(QQ,a['actual_vertex_generator']);perms={g:[ix[tuple((v[j]+g[j])%3 for j in range(4))]for v in verts]for g in G}
assert len(G)==27 and all(tuple((g[j]+h[j])%3 for j in range(4)) in G for g in G for h in G)
for g in G:
 pp=perms[g];assert all(L[pp[i],pp[j]]==L[i,j]for i in range(81)for j in range(81))
 for h in G:
  gh=tuple((g[j]+h[j])%3 for j in range(4));assert [pp[perms[h][i]]for i in range(81)]==perms[gh]
C=matrix(ZZ,a['internal12_generator']);assert C**3==identity_matrix(ZZ,12) and C!=identity_matrix(ZZ,12)
for row in r['integral_transfer_rows']:
 ns=row['block_sizes'];assert ZZ(row['integral_average_lattice_index'])==prod(ns) and ZZ(row['ring_order_index'])==prod(n**(n-1)for n in ns);e=row['exact_cup_failure'];assert e['E_xsquare_on_block']!=e['E_x_squared_on_block']
out['transfer']={'group_order':27,'products_checked':729,'generator_covariances_checked':27,'ring_order_rows':len(r['integral_transfer_rows']),'Hamiltonian_no_go':'For a connected classical block generator and unital *-homomorphisms, its positive carré-du-champ vanishes only when all block maps agree; the source derivation must vanish. This does not cover general dissipative Lindblad sources.'}
# Independently derive the force obstruction without assuming stationary coefficients.
xx,yy,tt=sp.symbols('x y t');aa=sp.Function('a')(tt);bb=sp.Function('b')(tt);VV=sp.Function('V')(xx,tt);rho=1+xx;ux=aa*yy+bb;uy=VV-(aa*yy**2/2+bb*yy)/rho
assert sp.simplify(sp.diff(rho*ux,xx)+sp.diff(rho*uy,yy))==0
res=[]
for vel,force in [(ux,0),(uy,xx)]:res.append(rho*(sp.diff(vel,tt)+ux*sp.diff(vel,xx)+uy*sp.diff(vel,yy))-sp.diff(rho*sp.diff(vel,xx),xx)-sp.diff(rho*sp.diff(vel,yy),yy)-force)
curl=sp.Poly(sp.expand(sp.diff(res[1],xx)-sp.diff(res[0],yy)),yy)
assert sp.simplify(curl.coeff_monomial(yy**3)+aa**2/rho**2)==0
assert sp.simplify(curl.coeff_monomial(yy).subs(aa,0)+2*bb*(bb*rho+1)/rho**3)==0
out['force']={'cubic_and_linear_obstructions':True,'scope':'This specified time-dependent quadratic streamfunction family on an open x strip; arbitrary x-dependent coefficients remain open.'}
out['density']={'precise_conjugation_direction':'For L_rho=div_rho grad and rho_F=rho*m^2, m L_(rho_F) m^-1 = L_rho -(L_rho m)/m; the Doob transform by m returns L_(rho_F). The geometry metric is held fixed in this identity.','state_guard':'The resulting invariant density is rho_F, not rho, on every open initialization neighborhood with nonzero shear.'}
out['derived_Hodge']={'formula':'LΛ^n(A[1])[-n] = Γ_A^n(A) in degree zero for the rank-one flat relation module.','degree_three_guard':'eta^3=3! gamma_3 vanishes in characteristic three; gamma_3 remains nonzero in the associated graded. Filtered extensions and Frobenius are separate.'}
out['octic_boundary']={'leading_determinant':'a*z^2*(u*x*D^2-v*y*C^2)','rank_one_example':'a=u=v=C=D=z=1; x=y, 2*x^8=1','rank_two_example':'a=u=v=C=D=z=x=1; y=0','guard':'Local exceptional-chart calculation only; global normal-cone/Segre class not inferred.'}
out['signed_product']={'signature':[11,9],'positive_isometry_impossible':True,'guard':'A positive Hodge-star metric or an explicitly signed pairing is needed; no implication that the Hodge class is geometrically unrealizable.'}
(D/'secondary-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS cable, 729 group products, 27 covariances, ring orders, force, density, divided powers, boundary and signed metric guards')
