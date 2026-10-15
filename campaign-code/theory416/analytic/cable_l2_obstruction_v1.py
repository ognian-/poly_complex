"""Boundary-layer witness: graph-star action has no bounded original-L2 extension."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
x=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));starts=x['edge_starts'];ends=x['edge_ends'];fib=x['outgoing_fibers'];ell=list(map(QQ,x['lengths']))
P=PolynomialRing(QQ,'s');s=P.gen()
h0=[s*(1-s/l)**2 for l in ell];h1=[s*s/l*(s/l-1)for l in ell]
endsel=[int(j in fib[0])for j in range(324)];v=[QQ(0)]*81
for j in range(324):v[starts[j]]-=endsel[j];v[ends[j]]+=endsel[j]
correction=[-v[starts[j]]*h0[j]-v[ends[j]]*h1[j]for j in range(324)]
def norm2(fs):return sum((f*f).integral()(l)-(f*f).integral()(0)for f,l in zip(fs,ell))
cn=norm2(correction);assert cn>0
rows=[]
for n in [4,8,16,32]:
 fs=[(1-s/l)**n*(1+n*s/l)+(s/l)**n*(1+n*(1-s/l))for l in ell]
 assert all(f(0)==f(l)==1 and f.derivative()(0)==f.derivative()(l)==0 for f,l in zip(fs,ell))
 # Constant endpoint values have zero vertex flux, since the actual graph is balanced.
 assert all(starts.count(i)==ends.count(i)==4 for i in range(81))
 out=[endsel[j]*fs[j]+correction[j]for j in range(324)]
 norm=norm2(fs);outnorm=norm2(out)
 bound=4*sum(ell)*(QQ(1)/(2*n+1)+QQ(2*n)/((2*n+1)*(2*n+2))+QQ(2*n*n)/((2*n+1)*(2*n+2)*(2*n+3)))
 assert norm<=bound
 rows.append({'n':n,'original_L2_squared':str(norm),'bound_tending_zero':str(bound),'rho_E00_L2_squared':str(outnorm)})
out={'schema':'Theory416CableL2ExtensionObstruction-v1','status':'PASS','actual_vertices':81,'actual_edges':324,'boundary_layer':'f_n,j=F_n(s/ell_j)+F_n(1-s/ell_j), F_n(x)=(1-x)^n(1+n*x), n>=3. All endpoint values1 and derivatives0, so f_n in original D(Hplus).','L2_limit_input':'0','L2_limit_rhoE00':'fixed nonzero cubic correction -v_start h0-v_end h1','limit_squared_norm':str(cn),'flux_selected_outgoing0':list(map(str,v)),'checks':rows,'conclusion':'rho(E00) is unbounded for the original L2 norm on D(Hplus); it has no bounded L2 extension, hence no original-L2 UCP or star realization extending this same rho.','guard':'This obstructs the particular domain-corrected representation, not every possible original-L2 domain-preserving matrix action. Equivalent graph metric remains available.','state_comparison':'In graph coordinates U:H->H0^81 any faithful sigma_head tensor traceclass tau onH0 gives a graph normal state; no original-L2 normal representation transfer follows.','automatic_promotions':0}
(D/'cable-l2-obstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS unbounded original-L2 extension; fixed correction norm²',cn)
