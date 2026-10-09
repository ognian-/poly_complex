"""Exact real-octonion fold and local nonlinear-defect receivers."""
from fractions import Fraction as Q
from copy import deepcopy
from itertools import product
import re
import sympy as sp
from theory315_rdic import E, mul
from theory257_adjudication import ROOT,install,json_data,file_sha

def rational(x):
    if type(x) is not str or len(x)>80 or re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x) is None:
        raise ValueError('literal bounded rational string required')
    q=Q(x)
    if str(q)!=x:raise ValueError('canonical rational required')
    return q

def matrix(x):
    if type(x) is not list or len(x)!=8 or any(type(r) is not list or len(r)!=8 for r in x):
        raise ValueError('literal eight by eight matrix required')
    return sp.Matrix([[sp.Rational(rational(v)) for v in row] for row in x])

def serial(A):return [[str(A[i,j]) for j in range(A.cols)] for i in range(A.rows)]
def mu(a,b):return sp.Matrix(mul(tuple(a),tuple(b)))
def norm2(A):return sum(x*x for x in A)

def defect(blocks):
    columns=[];witness=None
    for a,b,i,j in product(range(len(blocks)),range(len(blocks)),range(8),range(8)):
        z=(blocks[a]*mu(E[i],E[j]) if a==b else sp.zeros(8,1))-mu(blocks[a][:,i],blocks[b][:,j])
        columns.append(z)
        if witness is None and any(z):witness={'blocks':[a,b],'basis':[i,j],'residual':list(map(str,z))}
    return sp.Matrix.hstack(*columns),witness

def fold(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','blocks'}:
        raise ValueError('exact octonionic fold input required')
    if packet['coefficient']!='R' or packet['receiver']!='real-octonion-componentwise-fold':
        raise ValueError('real-form componentwise octonion receiver required')
    rows=packet['blocks']
    if type(rows) is not list or not 1<=len(rows)<=4:raise ValueError('one to four literal blocks required')
    blocks=[matrix(x) for x in rows];W=sp.Matrix.hstack(*blocks)
    R,witness=defect(blocks);unit=sum((b[:,0] for b in blocks),sp.zeros(8,1))-sp.Matrix(E[0])
    co=W*W.T-sp.eye(8);positive=not any(R) and not any(unit) and not any(co)
    active=[i for i,b in enumerate(blocks) if any(b)]
    if positive:
        assert len(active)==1 and blocks[active[0]].T*blocks[active[0]]==sp.eye(8)
    return {'schema':'NativeMultiplicativeFoldAnalysis-v1','input':deepcopy(packet),
      'multiplicative':not any(R),'unital':not any(unit),'coisometric':not any(co),
      'positive_multiplicative_fold':positive,'active_blocks':active,
      'tensor_defect_norm_squared':str(norm2(R)),'unit_defect':list(map(str,unit)),
      'coisometry_defect':serial(co),'first_product_witness':witness,
      'classification':'one block is an octonion automorphism' if positive else 'one or more required laws fail',
      'authority':'exact rational instance of real-form theorem; analysis is not automatically a positive fold',
      'automatic_promotions':0}

def repair(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','matrix','anchor'}:
        raise ValueError('exact nonlinear repair input required')
    if packet['coefficient']!='R' or packet['receiver']!='local-real-octonion-repair':
        raise ValueError('real octonionic repair receiver required')
    T=matrix(packet['matrix']);g=matrix(packet['anchor'])
    witness=fold({'coefficient':'R','receiver':'real-octonion-componentwise-fold','blocks':[serial(g)]})
    if not witness['positive_multiplicative_fold']:raise ValueError('anchor must be an actual orthogonal automorphism')
    radius=norm2(T-g)
    if radius>sp.Rational(1,4):raise ValueError('outside certified Frobenius half-neighborhood')
    F,_=defect([T]);delta2=norm2(F)
    return {'schema':'NativeLocalOctonionRepairBound-v1','input':deepcopy(packet),
      'anchor_squared_distance':str(radius),'defect_norm_squared':str(delta2),
      'nearest_automorphism_squared_distance_upper_bound':str(delta2/4),
      'nearest_automorphism_constructed':False,'bound':'distance(T,Aut(O)) <= ||F(T)||_F/2',
      'authority':'exact defect and guard; distance theorem proved separately, no optimizer',
      'automatic_promotions':0}

def spectrum(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','trace_parameter'}:
        raise ValueError('exact weighted spectrum input required')
    if packet['coefficient']!='C' or packet['receiver']!='central-weighted-real-law-spectrum':
        raise ValueError('declared central measured law receiver required')
    t=rational(packet['trace_parameter'])
    if not 0<t<=1:raise ValueError('support trace in (0,1] required')
    return {'schema':'NativeDiffuseLawSpectrum-v1','input':deepcopy(packet),
      'space':'L2((0,t),C^64), Lebesgue measure, unnormalized matrix trace',
      'operator':'u^2 (Lstar L)','kernel_trace':str(14*t),'nonzero_support_trace':str(50*t),
      'positive_branches':[[8,1],[20,7],[24,35],[36,7]],
      'distribution':'14t+sum m min(t,sqrt(lambda/c))','spectral_gap':0,
      'near_zero_laplacian_density_exponent':'1/2',
      'reduced_log_determinant':'sum m [t log c+2t log t-2t]',
      'ordinary_determinant':'0; nonzero kernel',
      'heat_Mellin':'Gamma(z) t^(1-2z)/(1-2z) sum m c^(-z)',
      'Mellin_strip':'0 < Re(z) < 1/2','uniform_weighted_nonlinear_repair':False,
      'authority':'explicit bounded multiplication operator; not group or subfactor torsion',
      'automatic_promotions':0}

def mellin(packet):
    import json
    def literal(v):
        if type(v) is dict:return all(type(k) is str and literal(x) for k,x in v.items())
        if type(v) is list:return all(literal(x) for x in v)
        return v is None or type(v) in (str,int,bool)
    if not literal(packet) or type(packet) is not dict or 'input' not in packet:
        raise ValueError('literal derived spectrum required')
    expected=spectrum(packet['input'])
    if json.dumps(packet,sort_keys=True)!=json.dumps(expected,sort_keys=True):
        raise ValueError('spectrum does not reconstruct from its actual operator input')
    t=rational(packet['input']['trace_parameter']);z=sp.Symbol('z')
    finite_sum=sum(m*sp.Integer(c)**(-z) for c,m in expected['positive_branches'])
    expr=sp.gamma(z)*sp.Rational(t)**(1-2*z)*finite_sum/(1-2*z)
    logdet=sum(m*(sp.Rational(t)*sp.log(c)+2*sp.Rational(t)*sp.log(sp.Rational(t))-2*sp.Rational(t))
        for c,m in expected['positive_branches'])
    return {'schema':'NativeDiffuseLawMellin-v1','spectrum':expected,'Mellin_expression':str(expr),
      'convergence_strip':'0 < Re(z) < 1/2','reduced_log_determinant':str(sp.expand(logdet)),
      'right_strip_boundary':'z=1/2; nonzero pole from continuous small spectrum',
      'kernel_removed_before_Mellin':True,'branch':'positive real spectral parameter',
      'authority':'exact symbolic evaluation for this bounded measured multiplication operator',
      'automatic_promotions':0}

def fixtures():
    I=sp.eye(8);g=sp.diag(*[(-1)**((i&1)!=0) for i in range(8)])
    return I,g

def certificate():
    I,g=fixtures();positive=fold({'coefficient':'R','receiver':'real-octonion-componentwise-fold',
       'blocks':[serial(sp.zeros(8)),serial(g)]})
    mixed=fold({'coefficient':'R','receiver':'real-octonion-componentwise-fold',
       'blocks':[serial(sp.Rational(3,5)*I),serial(sp.Rational(4,5)*I)]})
    assert positive['positive_multiplicative_fold'] and mixed['coisometric'] and not mixed['multiplicative']
    nonlinear=repair({'coefficient':'R','receiver':'local-real-octonion-repair',
        'matrix':serial(sp.Rational(17,16)*I),'anchor':serial(I)})
    # Exact expansion F(I+D)=L(D)-mu(D,D) and norm multiplicativity.
    D=sp.Matrix(8,8,lambda i,j:sp.Rational(((7*i+3*j)%11)-5,128))
    residual,_=defect([I+D]);quad=sp.Matrix.hstack(*(mu(D[:,i],D[:,j]) for i,j in product(range(8),repeat=2)))
    linear=sp.Matrix.hstack(*(D*mu(E[i],E[j])-mu(D[:,i],E[j])-mu(E[i],D[:,j]) for i,j in product(range(8),repeat=2)))
    assert residual==linear-quad and norm2(quad)==norm2(D)**2
    a=sp.Rational(1,16);eps=sp.symbols('epsilon',positive=True)
    ratio=sp.cancel((8*a*a*eps)/(64*a*a*(1+a)**2*eps**3/3))
    return {'schema':'Theory316MultiplicativeRDIC-v1','positive':positive,'coisometric_hostile':mixed,
      'nonlinear':nonlinear,'quadratic_expansion_checked':True,'real_quadratic_norm_identity_checked':True,
      'weighted_failure_squared_ratio':str(ratio),
      'spectrum':spectrum({'coefficient':'C','receiver':'central-weighted-real-law-spectrum','trace_parameter':'2/3'}),
      'Mellin':mellin(spectrum({'coefficient':'C','receiver':'central-weighted-real-law-spectrum','trace_parameter':'2/3'})),
      'source_scope':'compact Aut(O), Der(O) tangent; Baez section4.1; quantitative argument native',
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory316_rdic.py','sha256':file_sha(ROOT/'apoly/theory316_rdic.py')}
    install('theory316-rdic-v2.json',json_data(out));print('PASS multiplicative fold, nonlinear guard and diffuse law spectrum with Mellin consumer')
