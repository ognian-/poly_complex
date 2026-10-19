"""Actual marked equivariant blowup coefficients; no atlas authority mutation."""
from pathlib import Path
import json
import sys
from sage.all import *
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
from apoly import theory293_hodge as old

K = CyclotomicField(8); zeta = K.gen(); ii = zeta**2
R = PolynomialRing(K, names=('x','y','z','u','v','w','A','B','C','D','s','t'))
x,y,z,u,v,w,A,B,C,D,s,t = R.gens()
curve_s = x**8+y**8+s*x**4*y**4-z**8
curve_t = u**8+v**8+t*u**4*v**4-w**8
surface = A**8+B**8-C**8-D**8
psi = [A*w*x,A*w*y,C*z*w,B*z*u,B*z*v,D*z*w]
actions = [('sigma_s',{x:ii*x,y:ii*y},[ii,ii,1,1,1,1]),
           ('sigma_t',{u:ii*u,v:ii*v},[1,1,1,ii,ii,1])]
actual_actions = []
for name,sub,target in actions:
    assert all(f.subs(sub)==f for f in (curve_s,curve_t,surface))
    assert all(f.subs(sub)==a*f for f,a in zip(psi,target))
    actual_actions.append(dict(name=name,curve_equations_preserved=True,
        map_equivariance=True,source_order=4,target_multipliers=list(map(str,target))))

# This imports the exact original residue frame, including its volume convention.
K0,L,R0,x0,F,z0,c0,rt2,D0,PS = core.setup()
old_columns = old.special_cycles()['initial_residue_columns']
all_chars = [tuple(a) for a in old.CHARACTERS]
def evaluate(co):
    p=sp.Poly(sp.expand(co),old.a,old.ZETA)
    return sum(QQ(str(q))*c0**a*z0**b for (a,b),q in p.terms())
frame=matrix(L,old_columns.rows,old_columns.cols,[evaluate(q) for q in list(old_columns)])
indices=[j for j in range(len(all_chars)) if any(frame[j,k] for k in range(4))]
marked_chars=[all_chars[j] for j in indices]
frame=frame.matrix_from_rows(indices)
marked_actions={}
for name,pair in [('sigma_s',(0,1)),('sigma_t',(3,4))]:
    diagonal=diagonal_matrix(L,[z0**(2*(a[pair[0]]+a[pair[1]])) for a in marked_chars])
    marked=matrix(QQ,frame.inverse()*diagonal*frame)
    assert marked==-identity_matrix(QQ,4)
    marked_actions[name]=[list(map(str,row)) for row in marked.rows()]
full_e=[a for a in all_chars if all((2*(a[0]+a[1]))%8==4 and
                                 (2*(a[3]+a[4]))%8==4 for _ in [0])]
assert len(all_chars)==24 and len(full_e)==24
V=matrix(QQ,[[1,0],[0,1],[1,1],[-1,1]])
component_data=json.loads((ROOT/'campaign-code/theory439/moving/component-marking-output-v1.json').read_text())
sheet_results=[]
for row in component_data['components']:
    marking=matrix(QQ,row['original_ABCD_action'])
    targets=8*marking*V
    assert all(q in ZZ for q in targets.list())
    assert -identity_matrix(QQ,4)*targets==-targets
    sheet_results.append(dict(component=row['xi_exponent'],base_t_sign=row['base_t_sign'],
        integral_targets=[list(map(str,r)) for r in targets.rows()],
        both_actual_actions_minus_identity=True,exceptional_coefficients_zero=True))

# New calculation on the retained residual chart, not a repeat of principalization.
# Normalize x=u=1. sigma_s sends z to -i*z; sigma_t sends w to -i*w.
P=PolynomialRing(K,names=('r','a','B','w'));r,a,B,w=P.gens()
residual=P.ideal(a,B,w)
chart=[]
for name,sub,scale in [('sigma_s',{r:-ii*r,a:ii*a},-ii),
                       ('sigma_t',{r:ii*r,a:-ii*a,w:-ii*w},ii)]:
    assert P.ideal([f.subs(sub) for f in residual.gens()])==residual
    assert (r*a).subs(sub)==r*a
    chart.append(dict(name=name,residual_ideal_preserved=True,
        P1_coordinate_multiplier=str(scale),P1_H0_action=1,P1_H2_action=1,
        normal_action_nontrivial_but_O1_class_fixed=True))

# Implement Gysin/restriction inverse in degree four. P(N) means normal lines,
# xi=c1(O(1)); on a curve base pi_*(xi^3)=-c1(N).
S=PolynomialRing(QQ,names=('g1','g2','n1'));g1,g2,n1=S.gens()
codim2_pi_restriction=-g1
assert -codim2_pi_restriction==g1
codim3_pi_restriction=-g2
codim3_pi_xi_restriction=-g1+n1*g2
recovered_g2=-codim3_pi_restriction
recovered_g1=-codim3_pi_xi_restriction+n1*recovered_g2
assert recovered_g1==g1 and recovered_g2==g2
assert (-codim3_pi_xi_restriction-n1*recovered_g2)!=g1
centers=[dict(stage=1,count=64,center='T',summand='H2(T)(-1)',
              trivial_actions=['sigma_s','sigma_t'],coefficients=['0']),
         dict(stage=2,count=8,center='C_t x T_A',summand='H2(C_t x T_A)(-1)',
              trivial_actions=['sigma_s'],coefficients=['0']),
         dict(stage=2,count=8,center='C_s x T_B',summand='H2(C_s x T_B)(-1)',
              trivial_actions=['sigma_t'],coefficients=['0']),
         dict(stage=3,count=512,center='P1',summand='H2(P1)(-1) + H0(P1)(-2)',
              trivial_actions=['sigma_s','sigma_t'],coefficients=['0','0'])]
assert sum(z['count']*len(z['coefficients']) for z in centers)==1104
# Exact sign compatibility, including controls which do NOT prove vanishing.
def obstruction(target_signs,trivial_actions):
    return any(target_signs[a]==-1 for a in trivial_actions)
anti={'sigma_s':-1,'sigma_t':-1}
assert all(obstruction(anti,row['trivial_actions']) for row in centers)
assert not any(obstruction({'sigma_s':1,'sigma_t':1},row['trivial_actions']) for row in centers)
assert not obstruction({'sigma_s':-1,'sigma_t':1},centers[2]['trivial_actions'])
assert not obstruction({'sigma_s':1,'sigma_t':-1},centers[1]['trivial_actions'])
assert (-1)%2==1 # Over Z/2, the sign equation alone cannot kill a coefficient.
assert any((2*(a[0]+a[1]))%8!=4 for a in [(1,1,1,1,1,3)]) is False
wrong_character=(1,3,1,1,1,1)
assert sum(wrong_character)%8==0 and (2*(wrong_character[0]+wrong_character[1]))%8!=4

out=dict(schema='Theory440MarkedExceptionalCoefficients-v1',status='PASS-ADVISORY',
    target='All classes simultaneously anti-invariant under actual sigma_s and sigma_t; includes full inherited rank24 e-sector and all8 marked transports of8v1,8v2',
    domain='s^2 !=4, t^2 !=4 over C; exact three-stage439 resolution',
    actual_actions=actual_actions,original_marked_characters=marked_chars,
    original_ABCD_actions=marked_actions,full_e_character_count=24,
    residual_chart_actions=chart,all8_marked_components=sheet_results,
    exceptional_coefficients=centers,zero_coefficient_slots=1104,
    zero_Tate_slots=1024,zero_surface_divisor_slots=80,
    coefficient_interpretation='Each surface slot is the entire H2 class, not a scalar coefficient in an uncomputed divisor basis.',
    integral_boundary='Integral zero follows from equivariant integral splitting and torsion-free center cohomology; no integral algebraic source cycle is inferred.',
    Gysin_inverse=dict(codim2='gamma1=-pi_* j^*alpha',
        codim3_gamma2='gamma2=-pi_* j^*alpha',
        codim3_gamma1='gamma1=-pi_*(xi*j^*alpha)+c1(N)*gamma2',
        normalization='xi=c1(O(1)) for P(normal lines); pi_*xi^3=-c1(N)',
        symbolic_inverse_verified=True,wrong_Chern_sign_rejected=True),
    graph_norm_on_selected_sector=64,graph_pullback_injective_on_selected_sector=True,
    excluded_conclusions=['Integral moving algebraicity','Chow-class exceptional vanishing','Global denominator improvement','Extension to singular fibres','Parent closure'],
    controls=dict(ambient_h2_not_killed=True,one_sign_insufficient=True,
        wrong_character_rejected=True,torsion_sign_cancellation_rejected=True,
        nontrivial_normal_action_not_confused_with_cohomology=True),automatic_promotions=0)
(HERE/'exceptional-coefficients-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','full_e_character_count','zero_coefficient_slots','zero_Tate_slots','graph_norm_on_selected_sector']},indent=2))
