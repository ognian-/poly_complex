"""Actual changed consumer of shared inverse DAG and full N3 product law."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util,json,hashlib
D=Path(__file__).parent;p=D.parent/'integral-history/observer_dag_v1.py'
s=importlib.util.spec_from_file_location('dag',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
F=lambda x:10*x**3-15*x**4+6*x**5
G=lambda x:3*x**2-2*x**3
rows=[]
for q,b in [(Q(4,9),32),(Q(2,7),28),(Q(0),20),(Q(1),20)]:
 request={'schema':'OriginalObserverDAG-v1','precision_bits':b,'nodes':[{'op':'rational','value':str(q)},{'op':'inverse-cdf','args':[0]}],'output':1}
 out=m.check(request);lo,hi=map(Q,out['interval']);assert F(lo)<=q<=F(hi)
 assert F(hi)-F(lo)<=Q(15,8)*(hi-lo)
 rows.append(dict(request=request,result=out,exact_density_CDF_bounds=[str(F(lo)),str(F(hi))],event_mass_bounds=[str(Q(5,9)*F(lo)),str(Q(5,9)*F(hi))],event_mass_error_bound=str(Q(25,24)*(hi-lo))))
# The second marginal is a different cubic inverse; external exact integer/rational program.
lo,hi=Q(0),Q(1);q=Q(2,7)
for _ in range(36):
 mid=(lo+hi)/2
 if G(mid)<=q:lo=mid
 else:hi=mid
assert G(lo)<=q<=G(hi) and G(hi)-G(lo)<=Q(3,2)*(hi-lo)
raw=p.read_bytes();src=Path('../poly-assist/sources/arxiv/2609.24500v1/source/CCF_oja.tex');bb=src.read_bytes()
x=dict(schema='Theory400N3InverseConsumer-v1',automatic_promotions=0,source=dict(path=str(src),bytes=len(bb),sha256=hashlib.sha256(bb).hexdigest(),read_lines=[1120,1207]),shared_DAG=dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),changed_valid_consumers=rows,second_marginal=dict(CDF='3t²−2t³',probability=str(q),interval=[str(lo),str(hi)],iterations=36,Jacobian='6t(1-t)'),actual_original_density='30t1²(1-t1)²*6t2(1-t2), uniformt3',corrected_initialized_event_mass=str(Q(4,9)*Q(5,9)),event_approximation_error_bound='25/24 timesfirstcoordinatebracketwidth',source_implementation_family='shared algebraic inverse DAG; no duplicate independent paper credit',native_instruction_lowering=False,original_force_clock_observer=False,anisotropic_cover_scales=[9,81],whole_parent_closed=False)
f=D/'n3-inverse-consumer-v1.json';assert not f.exists();f.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');print('PASS changed originalN3 inverse consumers, density/eventerror andcubicsecondmarginal')
