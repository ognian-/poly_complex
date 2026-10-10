"""Own exact checks on changed theta-density and the PDE source obstruction.
No mirrored/source program is executed. Run with theory361/run-python.sh.
"""
import hashlib,json,pathlib
from sage.all import PolynomialRing,QQ,SR,var,sin,cos,exp
out=pathlib.Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('z','w','t'))
z,w,t=R.gens()
r=1+z+z*z
def poisson(a,b):
    return r*(a.derivative(z)*b.derivative(w)-a.derivative(w)*b.derivative(z))
def nambu(a,b,c):
    from sage.all import matrix
    return r*matrix(R,[[a.derivative(q) for q in (z,w,t)],
                       [b.derivative(q) for q in (z,w,t)],
                       [c.derivative(q) for q in (z,w,t)]]).det()
assert poisson(w,poisson(z,w)) == -r*r.derivative(z)
assert nambu(w,t,nambu(z,w,t)) == r*r.derivative(z)
assert poisson(w,poisson(z,w)) != 0
assert nambu(w,t,nambu(z,w,t)) != 0
x=var('x'); rho=exp(-cos(x))
adj=(rho.diff(x,2)-(sin(x)*rho).diff(x)).simplify_full()
assert adj==0
# The literal derivative index set for source P^{1,2,alpha} is empty.
literal_index=[(i,j) for i in range(1,3) for j in range(1,2) if 2*i+j<=1]
assert literal_index==[]
record={
 'schema':'Theory369ChangedDensityAdjointExactReceipt-v1','status':'PASS',
 'automatic_promotions':0,
 'theta_density_changed_input':{'r':'1+z+z^2','domain':'any chart avoiding r=0',
  'poisson_nested':str(poisson(w,poisson(z,w))),
  'nambu_nested':str(nambu(w,t,nambu(z,w,t))),
  'general_proved_identity':'-r*r_prime for Poisson; +r*r_prime for ordered 3D Nambu',
  'old_constant_density_value':0,
  'guard':'This polynomial is an exact symbolic carrier control, not the actual global theta r. The identities hold symbolically for actual r wherever its derivatives exist.'},
 'adjoint_source_control':{'operator':'L=partial_xx+sin(x)partial_x on periodic S1',
  'stationary_dual_density':'rho=exp(-cos x)','L_star_rho':str(adj),
  'forcing':'(1+t)^(-mu) cos x, mu>1',
  'strict_dual_mean_sign':'negative by pairing x,x+pi on cos x>0',
  'zero_initial_state_limit':'nonzero dual mean integral = integral(rho*cos x)/(mu-1)',
  'literal_P_1_2_alpha_derivative_indices':literal_index,
  'nonclaim':'No infinite-time inverse theorem or original prescribed-force adapter.'},
 'executed_exact_checks':5,
}
p=out/'changed-density-and-adjoint-receipt-v1.json'
p.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'status':'PASS','receipt':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))
