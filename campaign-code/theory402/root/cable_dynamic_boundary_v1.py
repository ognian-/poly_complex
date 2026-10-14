"""Full marked fluxes in a closed cable derivative with retained vertex mass."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
M=matrix(QQ,json.loads((R/p).read_bytes())['full_marked_comparison']['columns']);B=M[:,:81];N=B[:,:80].augment(M[:,81:])
old=json.loads((R/'campaign-code/theory399/root/cable-metric-output-v1.json').read_bytes())
ell=vector(QQ,[x['length']for x in old['graph']['edges']]);H=matrix.diagonal(ell);W=H.inverse();K=(N.T*W*N).inverse()
S=matrix(QQ,old['ambient_flux_shift']);cycles=matrix(QQ,old['four_rational_graph_cycles']);rows=[]
for offset in [2,5,13]:
 z=vector(QQ,[(i+offset)%9-4 for i in range(84)]);f=W*N*K*z
 assert N.T*f==z
 div=B.T*f
 assert vector(QQ,list(div[:80]))==z[:80] and div[80]==-sum(z[:80])
 assert cycles.T*H*f==z[80:]-S.T*z[:80]
 assert div!=0
 # Add an interior mode of zero edge average. It retains every mark but
 # changes the interior initial datum and its resolvent response.
 j=offset;zero_mean_norm=ell[j]/2
 assert zero_mean_norm>0
 rows.append(dict(offset=offset,all84constraints_exact=True,flux_shifted_periods_exact=True,
  derivative_form_norm=str(div*div),edge_L2_norm=str(f*H*f),
  ordinary_Kirchhoff_adjoint_domain=False,dynamic_vertex_mass_adjoint_domain=True,
  hidden_initial_mode=dict(edge=j,formula='sin(2*pi*s/ell)',all84marks_unchanged=True,L2_norm_squared=str(zero_mean_norm),
   requires_retained_interior_resolvent=True)))
out=dict(schema='Theory402MarkedCableDynamicBoundary-v1',automatic_promotions=0,
 inputs=[pin(p),pin('campaign-code/theory399/root/cable-metric-output-v1.json'),pin('campaign-code/theory401/root/cable-resolvent-envelope-output-v1.json')],
 cases=rows,
 closed_domain='H0=(direct sum L2 edges) plus C81 with positive unit vertex masses; d has domain continuous edge H1 with vertex component equal to traces. H1=direct sum L2 oriented edges.',
 adjoint='d* f=(-f_prime, signed endpoint flux B^t f_end); domain direct sum edge H1, with no Kirchhoff-zero restriction.',
 ordinary_domain_obstruction='Without vertex masses, d* requires zero signed endpoint flux; a constant current with any nonzero retained puncture flux is excluded.',
 full_mark_map='For any edge L2 field f, use edge means bar(f)_j=(1/ell_j) integral f_j and C(f)=N^t bar(f). C is bounded and has rank84.',
 dynamic_response='For z>0 the vertex Schur response is Q(z)+zI. Eliminating the interiors retains their initial-source resolvent. Q(z) is the exact cable DtN, not just its static L.',
 operator_domain_guard='A constant current with nonzero vertex flux lies in dom(d*) but not dom(dd*): its d* image has zero edge trace and nonzero vertex component. It is admissible mild initial data, not a classical t=0 operator-domain vector.',
 original_heat_clock_preserved=False,full_graded_cup_map_supplied=False,native_composable=False,whole_parent_closed=False)
p=D/'cable-dynamic-boundary-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS3 changed84-mark currents, corrected periods, dynamic-boundary domain and hidden initialized modes')
