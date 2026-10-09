"""Receiver-local EML jets, source-table recorder and smooth routing producers.

These are explicit constructors on their declared inputs. They do not cast
literature records to native objects or decide universal-machine reachability.
The smooth cutoff port is a separate type from analytic strict EML.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from functools import lru_cache


@dataclass(frozen=True)
class Jet:
    value: object
    gradient: tuple
    hessian: tuple


@lru_cache(maxsize=8192)
def exact_local_normalize(expression, *, _factor=False, _logs=True):
    """Cancel using the rational additive lattice of actual exp arguments.

    Generic rational-function cancel treats exp(a), exp(2a), exp(a+b)
    as unrelated generators. Replacing them by powers of exp(a/L_a),
    exp(b/L_b) is an exact real identity, never an affine macro rule.
    All exponent bases retain their actual nonrational expressions.
    """
    import sympy as s
    e=s.powsimp(s.expand_log(expression),combine='exp')
    exponentials={a:s.exp(exact_local_normalize(a.args[0])) for a in e.atoms(s.exp)}
    e=e.xreplace(exponentials)
    e=s.expand_power_exp(e)
    if _logs:
        logarithms={a:s.expand_log(s.log(exact_local_normalize(a.args[0],_factor=True),evaluate=False))
                    for a in e.atoms(s.log)}
        e=e.xreplace(logarithms)
    atoms=list(e.atoms(s.exp)); decompositions={}; denominators={s.S.One:1}
    for atom in atoms:
        terms=[]
        for term in s.Add.make_args(s.expand_mul(atom.args[0])):
            coefficient,base=term.as_coeff_Mul(rational=True)
            if not coefficient.is_Rational:
                coefficient,base=s.S.One,term
            terms.append((coefficient,base))
            denominators[base]=s.ilcm(denominators.get(base,1),coefficient.q)
        decompositions[atom]=terms
    units={base:s.Dummy('exp_lattice_unit',positive=True) if base.is_real is True
           else s.Dummy('exp_lattice_unit') for base in denominators}
    replacements={s.E:units[s.S.One]**denominators[s.S.One]}
    for atom,terms in decompositions.items():
        replacements[atom]=s.prod(units[base]**int(coefficient*denominators[base]) for coefficient,base in terms)
    reduced=s.cancel(e.xreplace(replacements))
    if _factor:reduced=s.factor(reduced)
    restore={units[base]:s.exp(base/denominators[base]) for base in denominators}
    if _factor:
        def held_restore(expr):
            if expr in restore:return restore[expr]
            if expr.is_Mul:return s.Mul(*(held_restore(a) for a in expr.args),evaluate=False)
            if expr.is_Pow:return s.Pow(held_restore(expr.base),held_restore(expr.exp),evaluate=False)
            return expr.xreplace(restore)
        return held_restore(reduced)
    return reduced.xreplace(restore)


def primitive_dag_jets(dag, point, *, progress=None):
    """Execute each actual exp/log gate once, with exact symbolic fields.

    Only local simplification is used. No affine identity or macro derivative
    is substituted, and unknown/nonpositive logarithm domains are rejected.
    SymPy is a computation dependency, not a formal-proof authority.
    """
    import sympy as s
    names = tuple(point)
    n = len(names)
    zero = tuple(s.S.Zero for _ in names)
    hz = tuple(zero for _ in names)
    jets, certificates = [], []
    clean = exact_local_normalize
    for address, node in enumerate(dag['nodes']):
        if node[0] == 'one' and len(node) == 1:
            jet = Jet(s.S.One, zero, hz)
        elif node[0] == 'variable' and len(node) == 2:
            if node[1] not in point:
                raise ValueError('point omits DAG variable')
            value = s.Rational(str(point[node[1]]))
            gradient = tuple(s.S.One if name == node[1] else s.S.Zero for name in names)
            jet = Jet(value, gradient, hz)
        elif node[0] == 'E' and len(node) == 3:
            if any(type(i) is not int or not 0 <= i < address for i in node[1:]):
                raise ValueError('DAG must be topologically ordered')
            u, v = (jets[i] for i in node[1:])
            if v.value.is_positive is not True:
                raise ValueError(f'log domain unproved at node {address}: {v.value}')
            eu = s.exp(u.value)
            jet = Jet(s.simplify(eu-s.log(v.value)),
                      tuple(clean(eu*u.gradient[i]-v.gradient[i]/v.value) for i in range(n)),
                      tuple(tuple(clean(eu*(u.hessian[i][j]+u.gradient[i]*u.gradient[j])
                                        -v.hessian[i][j]/v.value
                                        +v.gradient[i]*v.gradient[j]/v.value**2)
                                  for j in range(n)) for i in range(n)))
            certificates.append({'node': address, 'right_child': node[2],
                                 'right_value': str(v.value),
                                 'positive': True, 'method': 'exact-expression positivity'})
        else:
            raise ValueError('only literal one/variable/E gates admitted')
        jets.append(jet)
        if progress is not None:progress(address,jet)
    if any(type(i) is not int or not 0 <= i < len(jets) for i in dag['outputs']):
        raise ValueError('DAG output outside node table')
    return {'jets': jets, 'outputs': [jets[i] for i in dag['outputs']],
            'log_certificates': certificates, 'node_evaluations': len(jets),
            'primitive_evaluations': len(certificates), 'names': names,
            'macro_derivative_substitutions': 0, 'automatic_promotions': 0}


def serialize_jet(jet):
    return {'value': str(jet.value), 'gradient': list(map(str, jet.gradient)),
            'hessian': [list(map(str, row)) for row in jet.hessian]}


def literal_eml_dag(roots):
    """Serialize actual existing pure E terms by structural sharing."""
    from apoly import eml_safe_compiler as old
    nodes=[];addresses={};identities={}
    def visit(term):
        if id(term) in identities:return identities[id(term)]
        if type(term) is old.EmlOne:key=('one',)
        elif type(term) is old.EmlVariable:key=('variable',term.name)
        elif type(term) is old.EmlNode:key=('E',visit(term.left),visit(term.right))
        else:raise ValueError('literal pure EML terms only')
        if key not in addresses:addresses[key]=len(nodes);nodes.append(list(key))
        identities[id(term)]=addresses[key]
        return addresses[key]
    outputs=[visit(t) for t in roots]
    return {'nodes':nodes,'outputs':outputs}


def activation_reconstruction_dag():
    """Source11210 activation quotient, actually compiled to strict-real E.

    z>0: F(z)=E(z,R(z)); denominator exp(2z)-exp(z)>0. Constants
    1,2,3,log2,log3 are all explicit one/E macro terms. This chart does
    not extend the complex principal logarithm through its negative cut.
    """
    from apoly import eml_safe_compiler as old
    one=old.eml_one();two=old.A(one,one);three=old.A(two,one)
    z=old.eml_variable('z')
    def activation(x):return old.eml(x,old.R(x))
    f1=activation(z);f2=activation(old.M_opt(two,z));f3=activation(old.M_opt(three,z))
    denominator=old.A(old.A(f2,old.N(f1)),old.N(old.L(two)))
    numerator=old.A(old.A(f3,old.N(f1)),old.N(old.L(three)))
    quotient=old.M_opt(numerator,old.R(denominator))
    expz=old.A(quotient,old.N(one));logz=old.A(f1,old.N(expz))
    return literal_eml_dag([f1,denominator,numerator,expz,logz])


def primitive_dag_values(dag,point, *, progress=None):
    """Actual per-gate value execution, with all strict logarithm guards."""
    import sympy as s
    values=[];certificates=[]
    for address,node in enumerate(dag['nodes']):
        if node[0]=='one':v=s.S.One
        elif node[0]=='variable':v=s.Rational(str(point[node[1]]))
        elif node[0]=='E' and all(type(i) is int and 0<=i<address for i in node[1:]):
            a,b=(values[i] for i in node[1:])
            if b.is_positive is not True:raise ValueError(f'log domain unproved at node {address}: {b}')
            v=exact_local_normalize(s.exp(a)-s.log(b))
            certificates.append({'node':address,'right_value':str(b),'positive':True})
        else:raise ValueError('topologically ordered strict EML DAG required')
        values.append(v)
        if progress is not None:progress(address,v)
    return {'values':values,'outputs':[values[i] for i in dag['outputs']],
            'log_certificates':certificates,'node_evaluations':len(values),
            'primitive_evaluations':len(certificates),'macro_value_substitutions':0}


def primitive_dag_ball_values(dag,point,precision=1024):
    """Execute every primitive with outward-rounded Arb interval arithmetic.

    A positive interval lower bound certifies each actual logarithm argument.
    Enclosures are computational evidence. Exact activation identities come
    from the separately written guarded algebraic derivation, not intervals.
    """
    from sage.all import RealBallField,QQ
    if type(precision) is not int or not 256<=precision<=8192:raise ValueError('declared Arb precision256..8192 bits')
    field=RealBallField(precision);values=[];certificates=[]
    for address,node in enumerate(dag['nodes']):
        if node[0]=='one':v=field(1)
        elif node[0]=='variable':v=field(QQ(str(point[node[1]])))
        elif node[0]=='E' and all(type(i) is int and 0<=i<address for i in node[1:]):
            a,b=(values[i] for i in node[1:])
            if not b>0:raise ValueError(f'positive interval domain not certified at node {address}')
            v=a.exp()-b.log()
            certificates.append({'node':address,'right_child':node[2],
                                 'lower':str(b.lower()),'upper':str(b.upper()),'positive':True})
        else:raise ValueError('topologically ordered strict EML DAG required')
        values.append(v)
    return {'values':values,'outputs':[values[i] for i in dag['outputs']],
            'log_certificates':certificates,'node_evaluations':len(values),
            'primitive_evaluations':len(certificates),'precision_bits':precision,
            'backend':'Sage RealBallField / Arb outward-rounded enclosures',
            'macro_value_substitutions':0,'formal_exact_equality_claim':False}


@dataclass(frozen=True)
class RecorderRule:
    state: tuple
    read: tuple
    target: tuple
    written: tuple
    displacement: int
    source_row: int


def compile_recorder(states, alphabet, table, *, start, halt, blank):
    """Literal seven-row source376 compiler for a total augmented machine.

    table[(q,a)] = (qplus,aplus,d), with no halt instructions. Callers must
    supply the fresh-start convention; no universal machine is manufactured.
    """
    states, alphabet = tuple(states), tuple(alphabet)
    if len(set(states)) != len(states) or len(set(alphabet)) != len(alphabet):
        raise ValueError('distinct finite states and alphabet required')
    if start == halt or any(x not in states for x in (start, halt)) or blank not in alphabet:
        raise ValueError('start/halt/blank guards')
    tags = tuple((q, a) for q in states if q != halt for a in alphabet)
    if set(table) != set(tags):
        raise ValueError('augmented nonhalting transition table must be total')
    for q, a, d in table.values():
        if q not in states or a not in alphabet or type(d) is not int or d not in (-1, 0, 1):
            raise ValueError('invalid finite machine instruction')
    start_targets={table[(start,a)][0] for a in alphabet}
    if len(start_targets)!=1 or start in start_targets or any(table[(start,a)][1:]!=(a,0) for a in alphabet):
        raise ValueError('fresh augmented start must preserve symbol/head and enter one old state')
    histories = (('blank-history',), ('frontier',)) + tuple(('tag',)+tag for tag in tags)
    symbols = tuple(product(alphabet, (0, 1), histories))
    rules = []
    def add(i, a, j, b, d, row):
        rules.append(RecorderRule(i, a, j, b, d, row))
    for tag in tags:
        q, a = tag
        qp, ap, direction = table[tag]
        for ell in histories:
            if ell != ('frontier',):
                add(('R',q),(a,0,ell),('A',)+tag,(ap,0,ell),direction,1)
        for data, ell in product(alphabet, histories):
            if ell != ('frontier',):
                add(('A',)+tag,(data,0,ell),('F',)+tag,(data,1,ell),1,2)
                add(('F',)+tag,(data,0,ell),('F',)+tag,(data,0,ell),1,3)
            else:
                add(('F',)+tag,(data,0,ell),('C',qp),(data,0,('tag',)+tag),1,4)
    for q, a in product(states, alphabet):
        add(('C',q),(a,0,('blank-history',)),('L',q),(a,0,('frontier',)),-1,5)
        for ell in histories:
            if ell != ('frontier',):
                add(('L',q),(a,0,ell),('L',q),(a,0,ell),-1,6)
                add(('L',q),(a,1,ell),('R',q),(a,0,ell),0,7)
    lookup = {(r.state,r.read):r for r in rules}
    incoming = {(r.target,r.written):r for r in rules}
    if len(lookup) != len(rules) or len(incoming) != len(rules):
        raise ValueError('determinism or retained incoming-rule guard fails')
    directions = {}
    for r in rules:
        if r.target in directions and directions[r.target] != r.displacement:
            raise ValueError('destination displacement not unique')
        directions[r.target] = r.displacement
    compiled_states = tuple((kind,q) for kind in ('R','C','L') for q in states)
    compiled_states += tuple((kind,)+tag for kind in ('A','F') for tag in tags)
    return {'symbols': symbols, 'states': compiled_states, 'rules': tuple(rules),
            'lookup': lookup, 'incoming': incoming, 'destination_displacements': directions,
            'blank': (blank,0,('blank-history',)), 'initial_state': ('R',start),
            'terminal_state': ('R',halt), 'initial_frontier': (blank,0,('frontier',)),
            'universal_machine_claim': False, 'automatic_promotions': 0}


def recorder_step(compiled, configuration, *, reverse=False):
    state, head, tape = configuration
    tape = dict(tape)
    if reverse:
        if state not in compiled['destination_displacements']:
            raise ValueError('no admitted predecessor state')
        old_head = head-compiled['destination_displacements'][state]
        written = tape.get(old_head, compiled['blank'])
        r = compiled['incoming'].get((state,written))
        if r is None:
            raise ValueError('configuration outside admitted target fibre')
        tape[old_head] = r.read
        return r.state, old_head, tape
    r = compiled['lookup'].get((state,tape.get(head,compiled['blank'])))
    if r is None:
        raise ValueError('undefined source partial-table transition')
    tape[head] = r.written
    return r.target, head+r.displacement, tape


def stack_branch(rule, digits, base, left_symbol=None):
    """Exact full-rectangle diagonal-affine maps; two tails stay independent."""
    a, b = digits[rule.read], digits[rule.written]
    ia = (F(a,base), F(a+1,base)); ib = (F(b,base), F(b+1,base))
    if rule.displacement == 1:
        return {'source': ((F(0),F(1)),ia), 'target': (ib,(F(0),F(1))),
                'diagonal': (F(1,base),F(base)), 'offset': (F(b,base),F(-a))}
    if rule.displacement == 0:
        return {'source': ((F(0),F(1)),ia), 'target': ((F(0),F(1)),ib),
                'diagonal': (F(1),F(1)), 'offset': (F(0),F(b-a,base))}
    if left_symbol not in digits:
        raise ValueError('left-move branch must retain the old left prefix')
    e = digits[left_symbol]
    return {'source': ((F(e,base),F(e+1,base)),ia),
            'target': ((F(0),F(1)),(F(e,base)+F(b,base**2),F(e,base)+F(b+1,base**2))),
            'diagonal': (F(base),F(1,base)), 'offset': (F(-e),F(e,base)+F(b-a,base**2))}


def branch_apply(branch, point, *, inverse=False, check_domain=True):
    box = branch['target' if inverse else 'source']
    point = tuple(map(F,point))
    if check_domain and not all(a <= p <= b for p,(a,b) in zip(point,box)):
        raise ValueError('point outside full admitted rectangle')
    if inverse:
        return tuple((p-o)/d for p,o,d in zip(point,branch['offset'],branch['diagonal']))
    return tuple(d*p+o for p,d,o in zip(point,branch['diagonal'],branch['offset']))


def constant_tail_code(prefix, tail_symbol, digits, base):
    return sum((F(digits[a],base**(i+1)) for i,a in enumerate(prefix)),F(0)) + F(digits[tail_symbol],(base-1)*base**len(prefix))


def rectangle_center(box):
    return tuple((a+b)/2 for a,b in box)


def rectangle_translate(box, vector):
    return tuple((a+v,b+v) for (a,b),v in zip(box,vector))


def rectangle_distance(a, b):
    return max(max(F(0),a0-b1,b0-a1) for (a0,a1),(b0,b1) in zip(a,b))


def recorder_geometry(compiled,input_symbols=()):
    symbols = compiled['symbols']; base = 2*len(symbols)+2
    digits = {a:2*i+1 for i,a in enumerate(symbols)}
    branches = []
    for r in compiled['rules']:
        for e in symbols if r.displacement == -1 else (None,):
            branches.append(dict(stack_branch(r,digits,base,e),rule=r,left_symbol=e))
    m, n = len(compiled['states']),len(branches)
    lam = F(1,100*(m+n+1))
    x0 = constant_tail_code([],compiled['blank'],digits,base)
    allowed={a[0] for a in symbols}
    if any(a not in allowed for a in input_symbols):raise ValueError('input uses a non-machine data symbol')
    initial_right=[(input_symbols[i] if i<len(input_symbols) else compiled['blank'][0],0,
                    ('frontier',) if i==2 else ('blank-history',))
                   for i in range(max(3,len(input_symbols)))]
    y0 = constant_tail_code(initial_right,compiled['blank'],digits,base)
    ax = F(1,4)-lam*x0
    charts = {}; other_index=0
    for i in compiled['states']:
        if i == compiled['initial_state']: height=F(1,4)-lam*y0
        elif i == compiled['terminal_state']:height=F(1,16)
        else:
            other_index += 1; height=F(1,3)+F(other_index,12*(m+1))
        charts[i]=(ax,height)
    for b in branches:
        r=b['rule']; source_origin=charts[r.state]; target_origin=charts[r.target]
        b['actual_source']=tuple((o+lam*a,o+lam*z) for o,(a,z) in zip(source_origin,b['source']))
        b['actual_target']=tuple((o+lam*a,o+lam*z) for o,(a,z) in zip(target_origin,b['target']))
        b['actual_offset']=tuple(t+lam*c-d*u for t,c,d,u in zip(target_origin,b['offset'],b['diagonal'],source_origin))
    return {'branches':branches,'lambda':lam,'base':base,'digits':digits,'charts':charts,
            'initial_code':(x0,y0),'initialized_point':(F(1,4),F(1,4))}


def routing_schedule(geometry):
    """Execute every 5N source376 parking pulse with exact clearance checks.

    Records affine tracking and separately typed smooth Hamiltonian pulse
    parameters. A native singular-chain/forcing adapter remains another port.
    """
    branches=geometry['branches']; n=len(branches)
    if not n:raise ValueError('nonempty finite box family required')
    current=[b['actual_source'] for b in branches]
    targets=[b['actual_target'] for b in branches]
    for boxes in (current,targets):
        if any(rectangle_distance(a,b)<=0 for i,a in enumerate(boxes) for b in boxes[i+1:]):
            raise ValueError('source and target families must be separately disjoint')
    parking=[(F(1,2)+F(i+1,4*(n+1)),F(3,4)) for i in range(n)]
    slots=[]
    def move(index,newbox,kind,parameter):
        old=current[index]
        sweep=tuple((min(a,c),max(b,d)) for (a,b),(c,d) in zip(old,newbox))
        clearance=min([min(a,1-b) for a,b in sweep]
                      +[rectangle_distance(sweep,b) for j,b in enumerate(current) if j!=index])
        if clearance<=0:raise ValueError('swept box collides with stationary box or chart boundary')
        delta=clearance/3
        slots.append({'slot':len(slots),'branch':index,'kind':kind,'parameter':parameter,
                      'source_box':old,'target_box':newbox,'sweep':sweep,
                      'clearance':clearance,'cutoff_margin':delta,
                      'plateau_margin':delta/2,'stationary_boxes_checked':n-1})
        current[index]=newbox
    def translate(index,axis,target,kind):
        center=rectangle_center(current[index]);v=tuple(target-center[k] if k==axis else F(0) for k in range(2))
        move(index,rectangle_translate(current[index],v),kind,v)
    for i in sorted(range(n),key=lambda i:(-rectangle_center(current[i])[0],i)):
        translate(i,0,parking[i][0],'extract-horizontal')
        translate(i,1,parking[i][1],'extract-vertical')
    for i,b in enumerate(branches):
        pi=parking[i]
        new=tuple((p+d*(a-p),p+d*(z-p)) for p,d,(a,z) in zip(pi,b['diagonal'],current[i]))
        move(i,new,'scale',b['diagonal'])
    for i in sorted(range(n),key=lambda i:(rectangle_center(targets[i])[0],i)):
        translate(i,1,rectangle_center(targets[i])[1],'insert-vertical')
        translate(i,0,rectangle_center(targets[i])[0],'insert-horizontal')
    if current!=targets:raise AssertionError('whole-box endpoint tracking failed')
    partial_norm=max([F(1)]+[max(b['diagonal']) for b in branches])
    m=min(s['plateau_margin'] for s in slots)
    return {'slots':slots,'slot_count':len(slots),'branch_count':n,
            'neighborhood_radius':m/(4*partial_norm),'partial_affine_norm_bound':partial_norm,
            'endpoint_boxes_exact':True,'source_target_cross_overlap_allowed':True,
            'native_nonlinear_chain_adapter':False,'full_forcing_or_detector_adapter':False,
            'automatic_promotions':0}


def rho_polynomials(order):
    """P_(j+1)(z)=z²(P_j(z)-P'_j(z)), rho^j=P_j(1/t)exp(-1/t)."""
    if type(order) is not int or order<0:raise ValueError('nonnegative derivative order')
    polys=[{0:1}]
    for _ in range(order):
        out={}
        for k,c in polys[-1].items():
            out[k+2]=out.get(k+2,0)+c
            if k:out[k+1]=out.get(k+1,0)-k*c
        polys.append({k:c for k,c in out.items() if c})
    return polys


def flat_seam_bound(order, power):
    """|rho^(order)(t)| <= C*t^power for t>0; every power is available."""
    if type(power) is not int or power<0:raise ValueError('nonnegative seam power')
    return sum(abs(c)*factorial(k+power) for k,c in rho_polynomials(order)[-1].items())


def rho_mellin_gamma_terms(order):
    """Literal Mellin producer: sum c_m Gamma(m-s), Re(s)<min(m).

    The substitution y=1/t gives this independently of the source paper.
    For j>=1 it reduces to prod_(k=1)^(j-1)(k-s) Gamma(j+1-s).
    The j=0 expression is Gamma(-s), Re(s)<0.
    """
    p=rho_polynomials(order)[-1]
    return {'gamma_terms':[{'coefficient':c,'argument_shift':m} for m,c in sorted(p.items())],
            'absolute_convergence_real_s_less_than':min(p),
            'closed_gamma_shift':0 if order==0 else order+1,
            'closed_linear_factors':list(range(1,order)) if order else [],
            'native_unbounded_operator_cast':False}


def smooth_step_bounds(order):
    """Uniform exact integer derivative majorants for separately typed beta.

    rho+rho(1-t)>=exp(-2)>1/8 globally; differentiating DR=1 gives
    R_n<=8 sum binomial(n,j) D_j R_(n-j). No sampled maxima are used.
    """
    e=[sum(abs(c)*factorial(k) for k,c in p.items()) for p in rho_polynomials(order)]
    reciprocal=[8];beta=[1]
    for n in range(1,order+1):
        reciprocal.append(8*sum(comb(n,j)*2*e[j]*reciprocal[n-j] for j in range(1,n+1)))
        beta.append(sum(comb(n,j)*e[j]*reciprocal[n-j] for j in range(n+1)))
    return {'rho':e,'reciprocal_denominator':reciprocal,'beta':beta,'denominator_lower_bound':F(1,8)}


@dataclass(frozen=True)
class FlatSmoothIntervalCutoff:
    support_left: F
    plateau_left: F
    plateau_right: F
    support_right: F

    def __post_init__(self):
        if not self.support_left<self.plateau_left<self.plateau_right<self.support_right:
            raise ValueError('strict support/plateau interval required')

    def derivative_bound(self,order):
        b=smooth_step_bounds(order)['beta']
        left=self.plateau_left-self.support_left;right=self.support_right-self.plateau_right
        return sum(F(comb(order,j)*b[j]*b[order-j],1)/(left**j*right**(order-j)) for j in range(order+1))

    def expression(self,x):
        import sympy as s
        def rho(z):return s.Piecewise((0,z<=0),(s.exp(-1/z),True))
        def beta(z):return rho(z)/(rho(z)+rho(1-z))
        def rat(x):return s.Rational(x.numerator,x.denominator)
        return beta((x-rat(self.support_left))/rat(self.plateau_left-self.support_left))*beta((rat(self.support_right)-x)/rat(self.support_right-self.plateau_right))


def smooth_pulse_derivative_bound(slot,slot_count,space_order,time_order):
    """A conservative mixed derivative bound for V=theta' J grad(chi G).

    Sup norms use |coordinates-center|<=2 and |log(mu)|<=mu+1/mu.
    G derivatives stop at degree2. Scales are literal rational parameters.
    """
    if any(type(n) is not int or n<0 for n in (space_order,time_order)):
        raise ValueError('nonnegative derivative orders')
    delta=slot['cutoff_margin'];step=smooth_step_bounds(max(space_order+1,time_order+1))['beta']
    def onecut(n):return sum(F(comb(n,j)*step[j]*step[n-j])*F(2,1)**n/delta**n for j in range(n+1))
    if slot['kind']=='scale':
        mu=slot['parameter'][0];logbound=mu+1/mu;g=(4*logbound,2*logbound,logbound)
    else:
        size=sum(abs(v) for v in slot['parameter']);g=(2*size,size,F(0))
    # Product rule in the two coordinate cutoffs and G, uniformly over mixed alpha.
    k=space_order+1
    spatial=sum(comb(k,a)*comb(k-a,b)*onecut(a)*onecut(b)*g[k-a-b]
                for a in range(k+1) for b in range(k-a+1) if k-a-b<=2)
    temporal=F(step[time_order+1])*(3*slot_count)**(time_order+1)
    return spatial*temporal


def restricted_branch_path(geometry,schedule,index,point,time):
    """Actual smooth routed path on a certified source-rectangle neighborhood.

    This restricted path supplies a continuous singular-prism comparison. It
    does not evaluate the ambient flow outside the tracked neighborhoods.
    """
    import sympy as s
    time=F(time);point=tuple(map(F,point))
    if not 0<=index<len(geometry['branches']) or not 0<=time<=1:
        raise ValueError('declared branch and phase interval required')
    box=geometry['branches'][index]['actual_source']
    if not all(a<=p<=b for p,(a,b) in zip(point,box)):
        raise ValueError('restricted path requires admitted whole-source-box point')
    def rat(v):return s.Rational(v.numerator,v.denominator)
    def beta(u):
        if u<=0:return s.S.Zero
        if u>=1:return s.S.One
        return s.exp(-1/rat(u))/(s.exp(-1/rat(u))+s.exp(-1/rat(1-u)))
    p=tuple(map(rat,point));jac=(s.S.One,s.S.One);n=schedule['slot_count']
    for slot in schedule['slots']:
        if slot['branch']!=index:continue
        theta=beta(3*(n*time-slot['slot'])-1)
        if theta==0:continue
        if slot['kind']=='scale':
            pi=rectangle_center(slot['source_box']);diag=slot['parameter']
            a=rat(diag[0])**theta;b=1/a
            p=tuple(s.simplify(rat(v)+d*(x-rat(v))) for v,d,x in zip(pi,(a,b),p))
            jac=(s.simplify(jac[0]*a),s.simplify(jac[1]*b))
        else:p=tuple(s.simplify(x+theta*rat(v)) for x,v in zip(p,slot['parameter']))
    return {'point':p,'diagonal_jacobian':jac,'determinant':s.simplify(jac[0]*jac[1]),
            'restricted_whole_box_domain':True,'ambient_flow_evaluation':False}


def integer_natural_pair(m):return 2*m if m>=0 else -2*m-1


def natural_integer_pair(p):
    if type(p) is not int or p<0:raise ValueError('natural level code required')
    return p//2 if p%2==0 else -(p+1)//2


def dispatch_unpack(x):
    x=F(x);integer=x.numerator//x.denominator;odd=integer_natural_pair(integer)+1;level=0
    while odd%2==0:odd//=2;level+=1
    return F(natural_integer_pair((odd-1)//2))+x-integer,level


def dispatch_pack(payload,level):
    if type(level) is not int or level<0:raise ValueError('nonnegative retained level required')
    payload=F(payload);integer=payload.numerator//payload.denominator
    return F(natural_integer_pair(2**level*(2*integer_natural_pair(integer)+1)-1))+payload-integer


def dispatch_raise(x):
    p,l=dispatch_unpack(x);return dispatch_pack(p,l+1)


def diamond(x,y):
    """Literal source case priority; zero division falls through, not arithmetic."""
    x,y=F(x),F(y)
    if x==y:return dispatch_raise(x),'diagonal-raise'
    if y==dispatch_raise(x):return dispatch_pack(x,0),'encode-original-value'
    p,l=dispatch_unpack(x);q,k=dispatch_unpack(y)
    if k==0:
        if l==1:return p+q,'add'
        if l==2:return p-q,'subtract'
        if l==3:return p*q,'multiply'
        if l==4 and q!=0:return p/q,'divide'
    return x,'fallback'


def diamond_arithmetic(x,y,operation):
    levels={'add':1,'subtract':2,'multiply':3,'divide':4}
    if operation not in levels:raise ValueError('unknown dispatch operation')
    if operation=='divide' and F(y)==0:raise ValueError('nonzero arithmetic divisor required')
    # Literal pure-diamond macro, retaining all intermediate occurrence states.
    raised,first=diamond(x,x);left,second=diamond(x,raised)
    yr,_=diamond(y,y);right,_=diamond(y,yr);trace=[first,second]
    for _ in range(levels[operation]):left,event=diamond(left,left);trace.append(event)
    value,event=diamond(left,right);trace.append(event)
    if event!=operation:raise AssertionError('macro dispatched into the wrong cell')
    return {'value':value,'trace':trace,'left_state':dispatch_unpack(left),
            'right_state':dispatch_unpack(right),'analytic_eml_realization':False}


def dispatch_recorder_transition(geometry,encoded, *, inverse=False):
    """Actual retained-state conjugacy, with floor-cell boundaries explicit."""
    px,level=dispatch_unpack(encoded[0]);py=F(encoded[1]);states=list(geometry['charts'])
    if level>=len(states):raise ValueError('unknown retained recorder state level')
    state=states[level];hits=[]
    for b in geometry['branches']:
        r=b['rule'];bound_state=r.target if inverse else r.state
        box=b['target' if inverse else 'source']
        if bound_state==state and all(a<=v<=z for v,(a,z) in zip((px,py),box)):
            hits.append(b)
    if len(hits)!=1:raise ValueError('encoded point outside unique admitted transition fibre')
    b=hits[0];x,y=branch_apply(b,(px,py),inverse=inverse)
    destination=b['rule'].state if inverse else b['rule'].target
    return dispatch_pack(x,states.index(destination)),y


@dataclass(frozen=True)
class PolynomialExponentialFibre:
    """Unital positive N[X] polynomial summand + one exponential block.

    Exponents with a constant polynomial are positive integers. This is an
    independently supplied source-signature receiver, not complex EML/Fold.
    """
    polynomial: tuple  # coefficients, empty tuple is absence of polynomial part
    exponential: bool=False

    def __post_init__(self):
        if any(type(c) is not int or c<0 for c in self.polynomial):raise ValueError('N coefficients required')
        p=list(self.polynomial)
        while p and p[-1]==0:p.pop()
        object.__setattr__(self,'polynomial',tuple(p))
        if not p and not self.exponential:raise ValueError('positive signature has no nullary zero')

    def __add__(self,other):
        n=max(len(self.polynomial),len(other.polynomial))
        p=tuple((self.polynomial[i] if i<len(self.polynomial) else 0)+(other.polynomial[i] if i<len(other.polynomial) else 0) for i in range(n))
        return type(self)(p,self.exponential or other.exponential)

    def __mul__(self,other):
        p=[0]*(max(0,len(self.polynomial)+len(other.polynomial)-1)) if self.polynomial and other.polynomial else []
        for i,a in enumerate(self.polynomial):
            for j,b in enumerate(other.polynomial):p[i+j]+=a*b
        return type(self)(tuple(p),self.exponential or other.exponential)

    def __pow__(self,other):
        one=type(self)((1,))
        if self==one:return one
        if not other.exponential and len(other.polynomial)==1:
            n=other.polynomial[0]
            if n<=0:raise ValueError('positive constant exponent required')
            result=one
            for _ in range(n):result=result*self
            return result
        return type(self)((),True)


def fibre_fold(term):
    kind=term[0]
    if kind=='one' and len(term)==1:return PolynomialExponentialFibre((1,))
    if kind=='x' and len(term)==1:return PolynomialExponentialFibre((0,1))
    if kind not in ('add','multiply','power') or len(term)!=3:raise ValueError('positive unital one-variable term signature required')
    a,b=fibre_fold(term[1]),fibre_fold(term[2])
    return {'add':lambda:a+b,'multiply':lambda:a*b,'power':lambda:a**b}[kind]()


def constantfree_fibre_fold(term):
    if term[0]=='one':raise ValueError('constant-free polynomial uniqueness chart excludes one')
    if term[0]=='x' and len(term)==1:return PolynomialExponentialFibre((0,1))
    if term[0] not in ('add','multiply','power') or len(term)!=3:raise ValueError('constant-free positive signature required')
    a,b=constantfree_fibre_fold(term[1]),constantfree_fibre_fold(term[2])
    return {'add':lambda:a+b,'multiply':lambda:a*b,'power':lambda:a**b}[term[0]]()


def difference_linear_form(term,names):
    """Exact syntax invariant for the admissible nongenerating f=id pair."""
    if term[0]=='zero' and len(term)==1:return (0,)*len(names)
    if term[0]=='variable' and len(term)==2 and term[1] in names:return tuple(int(n==term[1]) for n in names)
    if term[0]=='difference' and len(term)==3:
        a=difference_linear_form(term[1],names);b=difference_linear_form(term[2],names)
        return tuple(u-v for u,v in zip(a,b))
    raise ValueError('only difference,zero,declared variables in nongenerator signature')


def transported_difference_check(kind,x,y,z):
    """Declared law pair on an actual chart; not generating completeness."""
    if kind=='additive':
        m=lambda a,b:a-b;e=F(0)
    elif kind=='multiplicative-positive':
        if min(x,y,z)<=0:raise ValueError('positive multiplicative chart required')
        m=lambda a,b:a/b;e=F(1)
    elif kind=='symmetric-power-gt-one':
        import sympy as s
        if any(v.is_real is not True or (v-1).is_positive is not True for v in (x,y,z)):
            raise ValueError('log-log chart x>1 required')
        m=lambda a,b:s.exp(s.log(a)/s.log(b));e=s.E
    else:raise ValueError('unsupported law chart')
    return (m(x,e)==x,m(x,x)==e,m(x,m(y,z))==m(z,m(y,x)))


INPUT_SORT='Theory357EMLFoldInput'
OUTPUT_SORT='Theory357EMLFoldConstruction'
SCHEMA='Theory357EMLFoldInput-v1'
MODES=('raw-jet','recorder-routing','dispatch','polynomial-fibre','smooth-cutoff','generator-laws','activation-reconstruction')


def fixture(mode='recorder-routing'):
    if mode not in MODES:raise ValueError('unknown computation mode')
    parameters={
      'raw-jet':{'point':{'X':'3/10','Y':'1/2','t':'1/2'}},
      'recorder-routing':{'states':['start','work','halt'],'alphabet':['blank'],
          'table':[['start','blank','work','blank',0],['work','blank','halt','blank',1]],
          'start':'start','halt':'halt','blank':'blank','input':[],'branch_budget':256},
      'dispatch':{'x':'-2/3','y':'3/5','operation':'divide'},
      'polynomial-fibre':{'term':['add',['x'],['power',['x'],['x']]],'signature':'constant-free-positive-N'},
      'smooth-cutoff':{'interval':['0','1/4','3/4','1'],'order':4},
      'generator-laws':{'chart':'additive','points':['1/3','-2/5','7/11']},
      'activation-reconstruction':{'z':'1/2'},
    }[mode]
    return {'schema':SCHEMA,'mode':mode,'parameters':parameters,'automatic_promotions':0,
            'source_card_cast':False}


def receive_packet(packet):
    """Typed ingress into actual constructors; no metadata hydration.

    Bounds concern the executable finite port, not the mathematical theory.
    A rejected supplied native input remains a guarded failure, never no-path.
    """
    if not isinstance(packet,dict) or set(packet)!={'schema','mode','parameters','automatic_promotions','source_card_cast'}:
        raise ValueError('literal native computation packet fields required')
    if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:
        raise ValueError('native schema/authority guard')
    mode=packet['mode'];p=packet['parameters']
    if mode not in MODES or not isinstance(p,dict):raise ValueError('known mode and parameter object required')
    exact_keys={
       'raw-jet':{'point'},'recorder-routing':{'states','alphabet','table','start','halt','blank','input','branch_budget'},
       'dispatch':{'x','y','operation'},'polynomial-fibre':{'term','signature'},
       'smooth-cutoff':{'interval','order'},'generator-laws':{'chart','points'},'activation-reconstruction':{'z'}}
    if set(p)!=exact_keys[mode]:raise ValueError('literal parameters for selected mode required')
    def rational(value):
        if type(value) not in (str,int):raise ValueError('literal exact rational string/integer required')
        return F(value)
    if mode=='raw-jet':
        from apoly import theory356_computation as old
        if not isinstance(p['point'],dict) or set(p['point'])!={'X','Y','t'}:raise ValueError('actual234-node variable point required')
        if any(abs(rational(x))>2 for x in p['point'].values()):raise ValueError('executed jet point resource window [-2,2]')
        point={name:p['point'][name] for name in ('X','Y','t')}
        r=primitive_dag_jets(old.eml_receipt()['dag'],point)
        result={'dag_sha256':old.eml_receipt()['dag_sha256'],'point':p['point'],
                'variable_order':list(r['names']),
                'outputs':[serialize_jet(j) for j in r['outputs']],
                'node_evaluations':r['node_evaluations'],'primitive_evaluations':r['primitive_evaluations'],
                'log_certificates':r['log_certificates'],'macro_derivative_substitutions':0}
    elif mode=='recorder-routing':
        if not isinstance(p['states'],list) or not isinstance(p['alphabet'],list) or not isinstance(p['table'],list):raise ValueError('actual finite machine lists required')
        if any(not isinstance(x,str) or not x or len(x)>64 for x in p['states']+p['alphabet']):raise ValueError('literal finite symbol names required')
        if not 2<=len(p['states'])<=8 or not 1<=len(p['alphabet'])<=4:raise ValueError('finite native machine port resource bound')
        if not isinstance(p['input'],list) or len(p['input'])>32 or any(a not in p['alphabet'] for a in p['input']):raise ValueError('actual finite machine input of at most32 cells required')
        q,g=len(p['states']),len(p['alphabet']);t=(q-1)*g;ell=t+2;k=2*g*ell
        left=q*g*ell;rules=t*(ell-1)+2*t*g*(ell-1)+t*g+q*g+2*q*g*(ell-1)
        if type(p['branch_budget']) is not int or not 1<=p['branch_budget']<=1024 or rules-left+left*k>p['branch_budget']:
            raise ValueError('declared finite branch resource budget exceeded')
        table={}
        for row in p['table']:
            if not isinstance(row,list) or len(row)!=5 or tuple(row[:2]) in table:raise ValueError('distinct literal five-field instructions required')
            table[tuple(row[:2])]=tuple(row[2:])
        m=compile_recorder(p['states'],p['alphabet'],table,start=p['start'],halt=p['halt'],blank=p['blank'])
        geo=recorder_geometry(m,p['input']);route=routing_schedule(geo)
        result={'compiled_symbol_count':len(m['symbols']),'compiled_state_count':len(m['states']),
                'compiled_rule_count':len(m['rules']),'routing':route,'geometry':geo,
                'universal_machine_claim':False,'native_nonlinear_chain_adapter':False}
    elif mode=='dispatch':result=diamond_arithmetic(rational(p['x']),rational(p['y']),p['operation'])
    elif mode=='polynomial-fibre':
        if p['signature'] not in ('constant-free-positive-N','unital-positive-N-source-uniqueness-import'):
            raise ValueError('declared source signature and uniqueness authority required')
        f=constantfree_fibre_fold(p['term']) if p['signature']=='constant-free-positive-N' else fibre_fold(p['term'])
        result={'polynomial':f.polynomial,'exponential_block':f.exponential,'signature':p['signature'],
                'constantfree_uniqueness_derivation':'theory357-computation-advisory.md',
                'unital_uniqueness_import_required':p['signature'].startswith('unital'),
                'native_original_Fold_adapter':False}
    elif mode=='smooth-cutoff':
        if not isinstance(p['interval'],list) or len(p['interval'])!=4 or type(p['order']) is not int or not 0<=p['order']<=16:raise ValueError('finite derivative order and four interval endpoints required')
        cutoff=FlatSmoothIntervalCutoff(*map(rational,p['interval']))
        result={'interval':cutoff.__dict__,'uniform_derivative_bounds':[cutoff.derivative_bound(j) for j in range(p['order']+1)],
                'rho_polynomial':rho_polynomials(p['order'])[-1],
                'flat_seam_bound_power4':flat_seam_bound(p['order'],4),'strict_analytic_EML_gate':False,
                'rho_mellin_gamma':rho_mellin_gamma_terms(p['order'])}
    elif mode=='generator-laws':
        if p['chart'] not in ('additive','multiplicative-positive') or not isinstance(p['points'],list) or len(p['points'])!=3:raise ValueError('actual rational chart law input required')
        values=tuple(map(rational,p['points']));result={'chart':p['chart'],'points':values,'law_checks':transported_difference_check(p['chart'],*values),'generating_completeness':False,'nongenerating_pair':{'M':'subtraction','f':'identity','inverse':'identity','constant':'0','all_terms':'integer-linear'}}
    else:
        z=rational(p['z'])
        if not 0<z<=1:raise ValueError('strict positive real activation execution window (0,1]')
        dag=activation_reconstruction_dag();r=primitive_dag_ball_values(dag,{'z':str(z)})
        from sage.all import RealBallField,QQ
        field=RealBallField(r['precision_bits']);v=field(QQ(str(z)));expected=[v.exp()+v.log(),(2*v).exp()-v.exp(),(3*v).exp()-v.exp(),v.exp(),v.log()]
        comparisons=[bool(abs(a-b)<field(2)**(-128)) for a,b in zip(r['outputs'],expected)]
        if not all(comparisons):raise ValueError('native activation comparison precision insufficient')
        result={'point':str(z),'output_enclosures':list(map(str,r['outputs'])),'node_evaluations':r['node_evaluations'],
                'primitive_evaluations':r['primitive_evaluations'],'log_certificates':r['log_certificates'],
                'complex_branch_extension':False,'macro_value_substitutions':0,
                'precision_bits':r['precision_bits'],'absolute_error_comparison_less_than_2_pow_minus128':comparisons,
                'guarded_exact_identity_derivation':'theory357-computation-advisory.md',
                'computational_enclosure_is_formal_proof':False}
    def jsonable(data):
        if isinstance(data,F):return str(data)
        if isinstance(data,dict):return {str(k):jsonable(v) for k,v in data.items()}
        if isinstance(data,(list,tuple)):return [jsonable(v) for v in data]
        if hasattr(data,'__dict__'):return jsonable(data.__dict__)
        return data
    return {'accepted':True,'input_sort':INPUT_SORT,'output_sort':OUTPUT_SORT,'mode':mode,
            'analysis':jsonable(result),'automatic_promotions':0,'authority':'receiver-local constructor/finite computation; written mathematical derivations retain stated guards','source_card_cast':False}
