"""Exact octonionic tensors, central trace modules, and multiplicative fold defects.

The finite tensor calculation is over Q. Trace specialization is over the
declared commutative finite von Neumann algebra, not a fractional basis.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from copy import deepcopy
import json
import re
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha

def conj(a): return (a[0],)+tuple(-x for x in a[1:])
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,b):
    if len(a)!=len(b) or len(a) not in (1,2,4,8):
        raise ValueError('matching Cayley-Dickson dimension 1,2,4,8 required')
    if len(a)==1:return (a[0]*b[0],)
    n=len(a)//2; x,y=a[:n],a[n:]; z,w=b[:n],b[n:]
    return sub(mul(x,z),mul(conj(w),y))+add(mul(w,x),mul(y,conj(z)))

E=tuple(tuple(int(i==j) for j in range(8)) for i in range(8))
def assoc(a,b,c):return sub(mul(mul(a,b),c),mul(a,mul(b,c)))
@lru_cache(maxsize=1)
def table():
    rows=[]
    for i,j in product(range(8),repeat=2):
        v=mul(E[i],E[j]); assert sum(abs(x) for x in v)==1
        k=next(k for k,x in enumerate(v) if x)
        assert k==i^j
        rows.append((i,j,k,v[k]))
    return tuple(rows)

def alpha(i,j):return table()[8*i+j][3]
def phi(i,j,k):return alpha(i,j)*alpha(i^j,k)*alpha(j,k)*alpha(i,j^k)

@lru_cache(maxsize=1)
def tensor_certificate():
    tensor=table(); zero=(0,)*8; aa=[]
    for i,j,k in product(range(8),repeat=3):
        a=assoc(E[i],E[j],E[k]);aa.append(a)
        assert add(a,assoc(E[j],E[i],E[k]))==zero
        assert add(a,assoc(E[i],E[k],E[j]))==zero
    assert any(any(a) for a in aa)
    # Linearized Leibniz equations on ALL 64 unknown matrix entries.
    rows=[]
    for i,j,k in product(range(8),repeat=3):
        row=[0]*64
        for l in range(8):
            row[8*k+l]+=mul(E[i],E[j])[l]
            row[8*l+i]-=mul(E[l],E[j])[k]
            row[8*l+j]-=mul(E[i],E[l])[k]
        rows.append(row)
    L=sp.Matrix(rows); reduced,pivots=L.rref(); rank=len(pivots)
    kernel=L.nullspace(); assert rank==50 and len(kernel)==14
    assert all(L*v==sp.zeros(512,1) for v in kernel)
    lap=L.T*L; spectrum={int(k):int(v) for k,v in lap.eigenvals().items()}
    assert spectrum=={0:14,8:1,20:7,24:35,36:7}
    P=sp.eye(64)
    for eigenvalue in (8,20,24,36): P=P*(sp.eye(64)-lap/eigenvalue)
    assert P*P==P and P.T==P and L*P==sp.zeros(512,64) and sp.trace(P)==14
    # A coboundary associator satisfies the pentagon on every homogeneous tuple.
    for a,b,c,d in product(range(8),repeat=4):
        assert phi(b,c,d)*phi(a,b^c,d)*phi(a,b,c)==phi(a^b,c,d)*phi(a,b,c^d)
    assoc_matrix=sp.Matrix.hstack(*(sp.Matrix(v) for v in aa))
    associator_rank=assoc_matrix.rank()
    assert associator_rank==7
    assert assoc_matrix*assoc_matrix.T==sp.diag(0,*([96]*7))
    mu=sp.Matrix.hstack(*(sp.Matrix(mul(E[i],E[j])) for i,j in product(range(8),repeat=2)))
    assert mu.rank()==8
    assert mu*mu.T==8*sp.eye(8)
    witness=next((i,j,k,aa[64*i+8*j+k]) for i,j,k in product(range(1,8),repeat=3) if any(aa[64*i+8*j+k]))
    return {'structure_constants':[list(r) for r in tensor],
      'associator_nonzero_basis_triples':sum(any(v) for v in aa),
      'associator_witness':[witness[0],witness[1],witness[2],list(witness[3])],
      'alternativity_polarization_checks':1024,'pentagon_checks':4096,
      'multiplication_rank':8,'associator_rank':7,
      'Leibniz_matrix_shape':[512,64],'Leibniz_rank':rank,'derivation_dimension':14,
      'Leibniz_Laplacian_spectrum':[[k,spectrum[k]] for k in sorted(spectrum)],
      'derivation_projection':'P=product_(lambda=8,20,24,36)(I-LstarL/lambda)',
      'derivation_spectral_gap':8,'multiplication_Gram':8,
      'associator_Gram_diagonal':[0]+[96]*7,
      'Leibniz_pivot_columns':list(pivots),
      'derivation_basis':[[str(x) for x in v] for v in kernel],
      'tensor_scope':'rational structure constants; complexification for complex von Neumann coefficients; real sections separately'}

def rational_trace(value):
    if type(value) is not str or len(value)>80:raise ValueError('literal rational trace string required')
    if re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',value) is None:
        raise ValueError('literal integer/fraction syntax; exponents and expressions forbidden')
    try:t=Q(value)
    except (ValueError,ZeroDivisionError):raise ValueError('invalid rational trace')
    if str(t)!=value or not 0<t<=1:raise ValueError('canonical trace in (0,1] required')
    return t

def trace_module(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','trace_parameter'}:
        raise ValueError('exact central octonionic input required')
    if packet['coefficient']!='C' or packet['receiver']!='central-supported-octonionic-module':
        raise ValueError('central complex coefficient receiver required')
    t=rational_trace(packet['trace_parameter']); c=deepcopy(tensor_certificate())
    return {'schema':'NativeOctonionicTraceModule-v1','input':deepcopy(packet),
      'coefficient_algebra':'M=L-infinity([0,1],C), tau=Lebesgue integral',
      'projection':'p=indicator_[0,t]','module':'E=(pM)^8; Hilbert-space completion (pL2(M))^8',
      'multiplication_domain':'bounded sections; balanced self-dual Hilbert M-module tensor',
      'trace_parameter':str(t),'trace_dimensions':{'E':str(8*t),'E_tensor_E':str(64*t),
        'ker_mu':str(56*t),'E_tensor3':str(512*t),'image_associator':str(7*t),
        'ker_associator':str(505*t),'End_M_E':str(64*t),'derivations':str(14*t),'Leibniz_image':str(50*t)},
      'tensor':c,'not_claimed':['fractional basis','division algebra of real dimension 8t',
        'ordinary associativity','bounded multiplication on L2 x L2','noncentral factor projection algebra'],
      'automatic_promotions':0}

def multiplication_residual(packet):
    def literal(x):
        if type(x) is dict:return all(type(k) is str and literal(v) for k,v in x.items())
        if type(x) is list:return all(literal(v) for v in x)
        return x is None or type(x) in (str,int,bool)
    if not literal(packet):raise ValueError('literal JSON packet required')
    if type(packet) is not dict or 'input' not in packet:raise ValueError('derived module required')
    expected=trace_module(packet['input'])
    if json.dumps(packet,sort_keys=True,allow_nan=False)!=json.dumps(expected,sort_keys=True,allow_nan=False):
        raise ValueError('module packet fails exact reconstruction')
    c,d=Q(3,5),Q(4,5);lam=c**3+d**3
    assert c*c+d*d==1 and lam==Q(91,125)
    # Mixed source components multiply to zero; their folded images do not.
    # Same-component unit tests have residual c-c^2 and d-d^2.
    return {'schema':'NativeOctonionicMultiplicationResidual-v1','module':expected,
      'coisometry_coefficients':[str(c),str(d)],'WW_star':1,
      'fold_defect_Wmu_minus_muWW':{'first_unit':str(c-c*c),'second_unit':str(d-d*d),'cross_units':str(-c*d)},
      'compressed_product_scale':str(lam),'compressed_associator_scale':str(lam*lam),
      'compressed_unit_scale':str(1/lam),
      'native_multiplicative_control':'central characteristic partition p=p1+p2, p1*p2=0; restriction/gluing preserves tensor',
      'criterion':'scalar-block real coisometry is multiplicative iff its coefficients are pairwise orthogonal idempotents',
      'scope':'multiplication and associator retained; linear projection resolution alone is insufficient',
      'automatic_promotions':0}

def certificate():
    t=tensor_certificate();w=t['associator_witness'];i,j,k=w[:3]
    A=sp.Matrix([[0,1],[0,0]]);B=sp.Matrix([[0,0],[1,0]])
    noncomm=A*B-B*A;assert noncomm==sp.diag(1,-1)
    return {'schema':'Theory315OctonionicRDIC-v1','tensor':t,
      'central_examples':[multiplication_residual(trace_module({'coefficient':'C',
       'receiver':'central-supported-octonionic-module','trace_parameter':v})) for v in ('1/3','1/2','1')],
      'all_real_example':{'t':'sqrt(2)/2','E_trace':'4*sqrt(2)','derivation_trace':'7*sqrt(2)',
        'actual_projection':'indicator_[0,sqrt(2)/2] in L-infinity([0,1])','authority':'explicit measured construction and written proof'},
      'noncommutative_alternativity_hostile':{'x':f'e{i} tensor E12 + e{j} tensor E21','y':f'e{k} tensor I2',
        'associator_x_x_y':{'octonion_vector':w[3],'matrix_factor':[[1,0],[0,-1]]}},
      'corner_control':{'M':'M3(C)','p':'diag(1,0,0)','E':'O_C tensor pM',
        'complex_dimension':24,'right_M_trace_dimension':'8/3',
        'left_corner':'O_C tensor pMp','tensor':'(O_C tensor pMp) tensor_pMp (O_C tensor pM) -> O_C tensor pM',
        'guard':'nonassociative multiplication-correspondence; not an ordinary associative module action or same-object balanced product'},
      'L2_hostile':'sqrt(n)*indicator_[0,1/n] has L2 norm1 but its square has norm sqrt(n)',
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory315_rdic.py','sha256':file_sha(ROOT/'apoly/theory315_rdic.py')}
    install('theory315-rdic-v5.json',json_data(out));print('PASS octonionic tensor, rank14, exact law spectrum, pentagon4096 and trace/fold controls')
