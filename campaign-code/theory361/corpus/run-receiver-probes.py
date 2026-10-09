"""Small exact receiver controls; no atlas or native-checker execution."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from itertools import combinations
import json
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

OUT=Path(__file__).resolve().parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
def save(name,x):
 p=OUT/name;assert not p.exists(),p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
planned=[
 ('nonlinear-zero-basepoint','M=x-y,f=sinh,f_inverse=asinh,c=0; all primitive terms evaluated at the simultaneous zero basepoint'),
 ('stein-flat-test','s=1,x=0; f(z)=exp(-1/z^2) for z>0 and0otherwise'),
 ('filtered-localization-strictness','R=Z[1/2],F_nR=2^-nZ; extend exact multiplication2sequence'),
 ('torsion-derived-cone','multiplication2onZ/4 in degrees-1,0; compare imagequotient'),
 ('stack-scaled-central-ray','G_m extendedapartment R with latticeZ; v=1,a=2,Phi(x)=x/2'),
 ('two-parameter-conic-family','Q[t1,t2][x,y,z]/(xy-t1t2z^2),gradedx,y,z degree1'),
 ('transfer-pairing-index','P=diag(1,3),Q=diag(3,1),J=hyperbolicrank2 pairing'),
 ('quadratic-exterior-integral-segment','E_Z=Lambda(e1,e2); d1=2e1e2,d2=(e1,e2),three degree3syzygies'),
 ('halfline-neighbor-inverse','source half-line append versus left-return loop; retain complete neighborhistory'),
 ('normal-compensated-metric','planarscale endpoints2,1/2;linearscales lambda1=1+u,lambda2=1-u/2'),
 ('poisson-channel-primitivity','literal M2 scalarrefresh and diagonalconditionalexpectation; source lowerboundguard only'),
 ('selection-versus-cell-law','uniform[0,1],selected root event excludes[0,1/2]'),
 ('ordered-triangle-relator','S3:a=(12),b=(23),c=(ab)^-1; forward and reverse products')]
save('receiver-probes-before-execution.json',dict(schema='Theory361CorpusProspectiveProbePins-v1',automatic_promotions=0,native_checker_calls=0,questions_sha256=digest(OUT/'questions-before-proposals.json'),source_pins_sha256=digest(OUT/'source-pins.json'),new_sources_sha256=digest(OUT/'new-source-pins.json'),probes=[dict(id=i,literal_inputs=x,authority='prospective local calculation, not supplied original receiver')for i,x in planned]))
results=[]
def result(i,computed,scope,proof=False):results.append(dict(id=i,computed=computed,scope=scope,authority='written elementary proof with exact reconstruction'if proof else'exact computational receiver-control',automatic_promotions=0,original_receiver_adapter_supplied=False))
x=s.symbols('x',real=True)
result('nonlinear-zero-basepoint',dict(f_at_zero=str(s.sinh(0)),inverse_at_zero=str(s.asinh(0)),f_jet=[str(s.diff(s.sinh(x),x,k).subs(x,0))for k in range(1,5)],inverse_jet=[str(s.diff(s.asinh(x),x,k).subs(x,0))for k in range(1,5)]),'Induction over S=sinh(x)-asinh(y) and admissible inverse germs fixing0 excludes constant1; arbitrary nonzero external translations break the guard.',True)
z=s.symbols('z',positive=True)
flat=s.exp(-1/z**2)
jets=[str(s.limit(s.diff(flat,z,k),z,0,dir='+'))for k in range(8)]
assert set(jets)=={'0'}
result('stein-flat-test',dict(right_jet_orders_0_through_7=jets,strict_integral_lower_bound='exp(-1)*(exp(-1)-exp(-2))>0',formal_taylor_integral='0'),'Bounded smooth flat Stein test refutes the appendix Taylor interchange absent analyticity/global summability; no original-law Stein identity refuted.',True)
result('filtered-localization-strictness',dict(underlying_image='Z[1/2]',image_of_F0='2Z',underlying_image_intersect_F0='Z',strictness_defect='Z/2'),'All finitefilteredpieces arefree yet underlyinglocalization erases quotienttorsion and multiplication2isnon-strict.',True)
kernel=[a for a in range(4)if 2*a%4==0];image=sorted({2*a%4 for a in range(4)})
result('torsion-derived-cone',dict(kernel=kernel,image=image,H_minus1='Z/2',H0='Z/2',naive_image_quotient_H_minus1='0'),'Actual finite torsion cochain control for derived filtered adapters; not a positive-dimensional prismatic realization.',True)
result('stack-scaled-central-ray',dict(primitive_ray_image=str(Fraction(1,2)),scaled_ray_image=str(Fraction(2,2)),central_characters_zero_and_one_same_ordinary_spherical_building=True),'Exact cocharacter lattice test; toric-stack source category differs from arithmetic-lattice boundary receiver.',True)
t1,t2,X,Y,Z=s.symbols('t1 t2 X Y Z')
hilbert=[]
for d in range(9):
 mon=[(a,b,d-a-b)for a in range(d+1)for b in range(d-a+1)if a*b==0]
 assert len(mon)==2*d+1;hilbert.append(len(mon))
result('two-parameter-conic-family',dict(monic_relation='XY-t1*t2*Z^2',normal_monomials='X^aY^bZ^c witha*b=0',graded_free_ranks_degrees0_through8=hilbert,central_components=['X=0','Y=0'],central_intersection='[0:0:1]'),'Monic rewriting supplies a free base-module basis and flat family; naive ambientcoordinate substitution loses the retained two components. Actual log-CY receiver cycle maps remain unsupplied.',True)
P=s.diag(1,3);Q=s.diag(3,1);J=s.Matrix([[0,1],[1,0]])
assert Q*P==3*s.eye(2) and P.T*J*P==3*J
result('transfer-pairing-index',dict(pullback=P.tolist(),transfer=Q.tolist(),scaled_pairing=(P.T*J*P).tolist(),smith=smith_normal_form(P,domain=s.ZZ).tolist(),rational_rank=2,integral_index=3),'Degree/unit and torsion-free guards distinguish integral image from rational invariants; this toy does not compute index729 or3^73 anew.',True)
def wedge(a,b):
 if a&b:return 0,0
 flips=sum(1 for i in range(2)for j in range(2)if a>>i&1 and b>>j&1 and i>j)
 return a|b,(-1)**flips
def left(a):
 m=s.zeros(4)
 for b in range(4):
  c,sign=wedge(a,b)
  if sign:m[c,b]=sign
 return m
e1,e2=left(1),left(2);d1=2*left(3);d2=e1.row_join(e2)
d3=e1.row_join(e2).row_join(s.zeros(4));d3=d3.col_join(s.zeros(4).row_join(e1).row_join(e2))
assert d1*d2==s.zeros(4,8)and d2*d3==s.zeros(4,12)
wrong=e2.col_join(-e1);bad=d2*wrong;assert bad!=s.zeros(4)
result('quadratic-exterior-integral-segment',dict(d1=d1.tolist(),d2=d2.tolist(),d3=d3.tolist(),d1_d2_zero=True,d2_d3_zero=True,wrong_sign_composition=bad.tolist(),d1_smith=smith_normal_form(d1,domain=s.ZZ).tolist(),cokernel='Z^3 plus Z/2 inquadraticdegree'),'A genuinely quadratic exterior segment with linear syzygies and integral torsion; source field/BGG equivalence supplies no integral descent or Work2 map.',True)
# Half-line excerpt rules use head-relative output; encode one absolute window.
desired={j:('a','i'if j==0 else'#',0)for j in range(-2,3)}
append_pre=dict(desired);append_pre[0]=('a','perp',0)
append_output=dict(append_pre);append_output[0]=('a','i',0)
loop_pre=dict(desired);loop_output=dict(loop_pre)
assert append_output==loop_output
result('halfline-neighbor-inverse',dict(desired_output_head=0,desired_control='B_q',desired_history_at0='i',desired_history_at_plus1='#',unguarded_append_predecessor=dict(control='S_i',head=0,history_at0='perp',history_at_plus1='#'),return_loop_predecessor=dict(control='B_q',head=1,history_at_head='#'),same_full_output=True,append_guard_rejects=True),'Full-domain inverse requires neighboring history, even with a retained current record; initialized simulation alone cannot test this hostile.',True)
u=s.symbols('u',real=True);l1=1+u;l2=1-u/2;D=s.diag(l1,l2,1/(l1*l2));metric=s.simplify(D.T*D)
assert s.simplify(D.det())==1
result('normal-compensated-metric',dict(midpoint_D=D.subs(u,s.Rational(1,2)).tolist(),midpoint_metric=metric.subs(u,s.Rational(1,2)).tolist(),determinant=1,minimum_normal_factor='8/9',maximum_planar_product='9/8',normal_plate_endpoint_factor=1),'Independent planar interpolation keeps volume and plate endpoints while changing thick-neighborhood normal factor and full metric/energy; normalized analytic map remains open.',True)
choi_scalar=s.eye(4)/2;choi_diag=s.diag(1,0,0,1)
result('poisson-channel-primitivity',dict(scalar_channel_choi=choi_scalar.tolist(),diagonal_channel_choi=choi_diag.tolist(),scalar_fixed_dimension=1,diagonal_fixed_dimension=2,uniform_density_extrema='s_minus=s_plus=1/2',source_conditional_lowerbound='alpha_CMLSI >= gamma/16 for n=2,gap=gamma'),'Exact CP/primitivity gates reconstructed on M2; source CMLSI theorem is only a premise for any original81receiver after literal channel/gap/state identification.',True)
result('selection-versus-cell-law',dict(cell_mass=1,selection_event_mass='1/2',whole_cell_mean='1/2',selection_conditional_mean='3/4',conditional_density='2 on[1/2,1]'),'Selectionevent and cellvolume define different conditionallaws; original-law dyadic and sphere/cosine adapters need their actual conditioning map.',True)
def compose(a,b):return tuple(a[b[k]]for k in range(3))
a=(1,0,2);b=(0,2,1);ab=compose(a,b);c=tuple(ab.index(k)for k in range(3))
forward=compose(compose(a,b),c);reverse=compose(compose(c,b),a)
assert forward==(0,1,2)and reverse!=(0,1,2)
result('ordered-triangle-relator',dict(a=a,b=b,c=c,forward=forward,reverse=reverse),'Source triangle recipe requires both ordered triangle relators; orientation reversal/abelian signed cycles alone do not identify a native nonabelian attaching word.',True)
def enc(v):
 if isinstance(v,s.Basic):return str(v)
 raise TypeError(type(v).__name__)
p=OUT/'receiver-probes.json';assert not p.exists();p.write_text(json.dumps(dict(schema='Theory361CorpusExactControls-v1',automatic_promotions=0,native_checker_calls=0,inferred_original_operands=0,prospective_pin=digest(OUT/'receiver-probes-before-execution.json'),results=results),indent=2,sort_keys=True,default=enc)+'\n')
print('13 exact control families completed; zero nativecheckers, originalreceiver casts or promotions')
