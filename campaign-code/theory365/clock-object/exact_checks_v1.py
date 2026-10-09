from pathlib import Path
import copy
import hashlib
import json
import importlib.util
import sympy as s
import mpmath as mp

P = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ports365', P/'exact_local_ports.py')
ports = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ports)
mp.mp.dps = 50
rows = []


def check(name, condition, **data):
    assert condition, name
    rows.append(dict(name=name, status='PASS', **data))


def rejected(name, function, packet, goal):
    try:
        function(packet, goal)
    except (ValueError, KeyError) as exc:
        rows.append(dict(name=name, status='PASS', rejected=True, reason=str(exc)))
    else:
        raise AssertionError(name+' did not reject')


packet = dict(kind='positive-marked-GEM-map', coefficient='Q', clock=ports.CLOCK,
              source_card_cast=False, alpha='1', g='2', v=['1/2'], x=['1'],
              state='independent Gamma(alpha,1); Beta(1,alpha) sticks; Exp(1) marks',
              orientation='positive', variance='coordinate pushforward')
goal = dict(output_sort='MarkedGEMMapMetricArithmetic365', alpha='1', dimension=3,
            marks=['1/2', '1'], scale='3/8', z='3/4', residual_stick_mass='1/2',
            gradient=['3/4', '-3/4'],
            jacobian=[['3/8', '3/2', '-3/2'], ['0', '1', '0'], ['0', '0', '1']],
            jacobian_determinant='3/8',
            metric=[['9/64', '9/16', '-9/16'], ['9/16', '13/4', '-9/4'],
                    ['-9/16', '-9/4', '13/4']],
            inverse_metric=[['352/9', '-4', '4'], ['-4', '1', '0'], ['4', '0', '1']],
            metric_determinant='9/64')
check('independent literal one-stick full metric', ports.marked_sampling(packet, goal)['status']=='constructed')
for name, key, val in [('false Beta mass/state', 'state', 'Beta(n,alpha) total mass'),
                       ('source-card cast', 'source_card_cast', True),
                       ('boolean alpha', 'alpha', True), ('zero mark', 'x', ['0']),
                       ('endpoint stick', 'v', ['1']),
                       ('missing literal marks', 'v', None),
                       ('finite sampling resource guard', 'v', ['1/2']*65),
                       ('wrong original clock', 'clock', 'Psi(a)+Psi(b)')]:
    bad=copy.deepcopy(packet);bad[key]=val;rejected(name, ports.marked_sampling,bad,goal)
badgoal=copy.deepcopy(goal);badgoal['metric'][0][1]='0'
rejected('scalar Jacobian is not full metric',ports.marked_sampling,packet,badgoal)
rejected('missing independent goal',ports.marked_sampling,packet,{})

# A separate symbolic differential reconstruction supplies the two-stick goal.
g,v1,v2,x1,x2=s.symbols('g v1 v2 x1 x2')
M=s.Rational(3,4)*(v1/x1**2+(1-v1)*v2/x2**2)
coords=[g,v1,v2,x1,x2];F=s.Matrix([g*M,v1,v2,x1,x2]);J=F.jacobian(coords)
point={g:3,v1:s.Rational(1,3),v2:s.Rational(1,2),x1:2,x2:1}
Js=J.subs(point);Ms=M.subs(point);met=Js.T*Js
packet2=copy.deepcopy(packet);packet2.update(g='3',v=['1/3','1/2'],x=['2','1'],alpha='2')
goal2=dict(output_sort='MarkedGEMMapMetricArithmetic365',alpha='2',dimension=5,
           marks=['1/3','1/2','2','1'],scale=str(Ms),z=str((g*M).subs(point)),
           residual_stick_mass='1/3',gradient=[str(s.diff(M,t).subs(point)) for t in coords[1:]],
           jacobian=[[str(t) for t in row] for row in Js.tolist()],
           jacobian_determinant=str(Js.det()),metric=[[str(t) for t in row] for row in met.tolist()],
           inverse_metric=[[str(t) for t in row] for row in met.inv().tolist()],
           metric_determinant=str(met.det()))
check('independent symbolic two-stick Schur metric',ports.marked_sampling(packet2,goal2)['status']=='constructed')

metric=dict(kind='original-graph-local-metric',coefficient='Q',clock=ports.CLOCK,
            source_card_cast=False,epsilon_cubed='1/6',phase=[['1','0']]*3,
            phase_convention='exp(6*pi*i*theta); Arg in (-pi,pi]',theta_lift=[0,1,2],cover_sheet=2)
metricgoal=dict(output_sort='OriginalGraphLocalMetricArithmetic365',epsilon_cubed='1/6',
                phase=[['1','0']]*3,theta_lift=[0,1,2],cover_sheet=2,h=['3/2','0'],
                c=[['1/9','0']]*3,H=[['82/81','1/81','1/81'],['1/81','82/81','1/81'],['1/81','1/81','82/81']],
                inverse_H=[['83/84','-1/84','-1/84'],['-1/84','83/84','-1/84'],['-1/84','-1/84','83/84']],
                metric_factor='4*pi^2',positive_volume_squared='28/27',normalized_global_volume='requires actual integral Z')
check('independent full actual graph metric point',ports.graph_metric(metric,metricgoal)['status']=='constructed')
metric2=copy.deepcopy(metric);metric2['phase']=[['0','1'],['0','-1'],['1','0']]
metricgoal2=copy.deepcopy(metricgoal);metricgoal2.update(phase=metric2['phase'],h=['7/6','0'],
  c=[['0','1/7'],['0','-1/7'],['1/7','0']],H=[['50/49','-1/49','0'],['-1/49','50/49','0'],['0','0','50/49']],
  inverse_H=[['50/51','1/51','0'],['1/51','50/51','0'],['0','0','49/50']],positive_volume_squared='2550/2401')
check('independent rank-two complex graph cross terms',ports.graph_metric(metric2,metricgoal2)['status']=='constructed')
for name,key,val in [('nonunit phase','phase',[['1','1']]*3),('missing angle lifts','theta_lift',[0,1]),
                     ('boolean cover sheet','cover_sheet',True),('critical metric wall','epsilon_cubed','1/3')]:
    bad=copy.deepcopy(metric);bad[key]=val;rejected(name,ports.graph_metric,bad,metricgoal)

vari=dict(kind='original-clock-smooth-variational-ceiling',coefficient='Q',clock=ports.CLOCK,
          source_card_cast=False,epsilon_cubed='1/6',q='2/3',rate_convention='I_Psi>=c*D_E; decay exp(-c*u)',
          deck_marking='affine z1,z2,z3,z4 independent phase rotations')
varigoal=dict(output_sort='OriginalClockVariationalArguments365',epsilon_cubed='1/6',q='2/3',
              C_squared='1/3',volume_upper='7/6',clock_arguments=['3','21/2'],entropy_prefactor=2,
              deck_marking='affine z1,z2,z3,z4 independent phase rotations',
              trial_functions=['cos(2*pi*theta1)','cos(6*pi*theta1)-actual_dm_mean'],
              interpretation='written proof needed; no optimal/eigenpair claim')
check('independent variational rational operands',ports.variational_arguments(vari,varigoal)['status']=='constructed')
bad=copy.deepcopy(vari);bad['q']='0';rejected('q zero cannot certify positive joint client',ports.variational_arguments,bad,varigoal)
bad=copy.deepcopy(varigoal);bad['entropy_prefactor']=1
rejected('entropy normalization mismatch',ports.variational_arguments,vari,bad)
bad=copy.deepcopy(vari);bad['deck_marking']='projective r0,r1,r2,r3 with r4=0'
rejected('projective generator marking cannot be cast to original walk',ports.variational_arguments,bad,varigoal)
bad=copy.deepcopy(vari);bad['hidden_domain']='singular normal-state extension'
rejected('unknown context field is not wildcard',ports.variational_arguments,bad,varigoal)

# Physical-source formula versus the ORIGINAL integral; numerical control only.
for b in [mp.mpf('0.001'),mp.mpf('0.02'),mp.mpf('0.3'),mp.mpf('2')]:
    val=mp.quad(lambda x:mp.exp(-x)*mp.log1p(b*b/(x*x)),[0,b,1,mp.inf])
    formula=2*mp.log(b)+2*mp.euler+mp.exp(1j*b)*mp.e1(1j*b)+mp.exp(-1j*b)*mp.e1(-1j*b)
    check('principal E1 pair b='+str(b),abs(val-formula)<mp.mpf('1e-44'),error=str(abs(val-formula)))

# Exact finite top-log coefficients; no receipt claims the all-order theorem.
t,L,u=s.symbols('t L u');cap=8
H=sum((-1)**(k+1)*s.Rational(3,4)**k*t**(2*k)/(2*s.factorial(2*k)) for k in range(1,cap+1))
for n in range(1,cap+1):
    coeff=s.expand((-u*H)**n/s.factorial(n)).coeff(t,2*n)
    check('exact finite highest log coefficient n='+str(n),s.simplify(coeff-(-3*u/s.Integer(16))**n/s.factorial(n))==0,
          expected=str((-3*u/s.Integer(16))**n/s.factorial(n)),meromorphic_pole_order=n,
          actual_moment_claim=False)

for alpha in [mp.mpf('0.5'),mp.mpf('1'),mp.mpf('3')]:
    c=alpha**alpha*mp.exp(-alpha)/mp.gamma(alpha)
    lhs=mp.quad(lambda z:abs(z-alpha)*z**(alpha-1)*mp.exp(-z)/mp.gamma(alpha),[0,alpha,mp.inf])
    check('Gamma log-scale L1 alpha='+str(alpha),abs(lhs-2*c)<mp.mpf('1e-24'))
    for ratio in [mp.mpf('1.01'),mp.mpf('2'),mp.mpf('10')]:
        cross=alpha*mp.log(ratio)/(1-1/ratio)
        tv=(mp.gammainc(alpha,0,cross)-mp.gammainc(alpha,0,cross/ratio))/mp.gamma(alpha)
        check('Gamma TV scale ratio='+str(ratio)+' alpha='+str(alpha),tv<=min(1,c*mp.log(ratio))+mp.mpf('1e-45'),
              numeric_tv=str(tv),analytic_upper=str(min(1,c*mp.log(ratio))))

# Normal-state norm convergence does not uniformly control relative entropy.
for n in [10,100]:
    mass=mp.mpf(1)/n
    entropy=(1-mass)*mp.log(2*(1-mass))+mass*(-mp.log(n)+(n*n+1)*mp.log(2))
    check('normal entropy continuity hostile n='+str(n),entropy>mp.mpf(n)/2,
          state_l1_distance=str(2*mass),fixed_reference='pi(k)=2^(-k-1)',entropy=str(entropy))

fixtures=[('sampling',packet,goal),('sampling-two',packet2,goal2),('metric',metric,metricgoal),
          ('metric-complex',metric2,metricgoal2),('variational',vari,varigoal)]
for name,inp,gol in fixtures:
    (P/(name+'-input-v1.json')).write_text(json.dumps(inp,indent=2)+'\n')
    (P/(name+'-goal-v1.json')).write_text(json.dumps(gol,indent=2)+'\n')
report=dict(schema='Theory365ClockObjectExactReceipts-v1',status='PASS',checks=rows,
            source_pin_sha256=hashlib.sha256((P/'source-physical-pins-v1.json').read_bytes()).hexdigest(),
            automatic_promotions=0,authority='exact bounded arithmetic plus numerical hostile controls',
            analytic_claims='four separately written arguments; not certified by this receipt',
            native_atlas_executor_registered=False)
(P/'exact-receipt-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS',len(rows),'checks; analytic proofs remain separate')
