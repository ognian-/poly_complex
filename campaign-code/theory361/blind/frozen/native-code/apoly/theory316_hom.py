"""Invertible-unary relative higher-Hom comparisons; retain every Taylor map."""
from fractions import Fraction as Q
from copy import deepcopy
import sympy as sp
from theory313_hom import HomMap,native_pair
import theory314_hom as bar
import theory315_hom as old
from theory316_rdic import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def unary_inverse(f):
    old.check_linear(f);n=native_pair()['sdr'].dim
    A=sp.zeros(n)
    for (w,j),q in f.entries.items():A[j,w[0]]=sp.Rational(q)
    if not A.det():raise ValueError('invertible unary chain map required; quasi-isomorphism alone does not suffice')
    B=A.inv()
    return HomMap(1,0,{((i,),j):Q(B[j,i]) for i in range(n) for j in range(n) if B[j,i]})

def inverse(f,through=5):
    bar.validate_family(f,through)
    if 1 not in f:raise ValueError('all unary data required')
    a=unary_inverse(f[1]);normalized=bar.substitute({1:a},f,through)
    assert normalized[1]==bar.identity()
    out=bar.substitute(bar.inverse_coalgebra(normalized,through),{1:a},through)
    for check in (bar.substitute(out,f,through),bar.substitute(f,out,through)):
        assert check[1]==bar.identity() and all(not check[n].entries for n in range(2,through+1))
    return out

def intertwining(f,source='S',target='T',through=5):
    d=native_pair();sdr=d['sdr']
    unary=HomMap(1,1,{((i,),j):q for i,col in enumerate(sdr.differential) for j,q in enumerate(col) if q})
    bs={1:unary,2:d['bs' if source=='S' else 'bt']};bt={1:unary,2:d['bs' if target=='S' else 'bt']}
    left=bar.substitute(bt,f,through);right=bar.compose_coderivations(f,bs,through)
    return {n:left.get(n,bar.empty(n,1)).plus(right.get(n,bar.empty(n,1)).scaled(-1)) for n in range(1,through+1)}

def relative(f,g,through=5):
    if any(v.entries for v in old.defects(f,through).values()) or any(v.entries for v in old.defects(g,through).values()):
        raise ValueError('both full S-to-T comparisons must solve all lower equations')
    h=bar.substitute(g,inverse(f,through),through)
    assert not any(v.entries for v in intertwining(h,'T','T',through).values())
    return h

def encode(f):
    return {str(n):[{'inputs':list(w),'output':j,'coefficient':str(q)} for (w,j),q in sorted(fn.entries.items())]
        for n,fn in sorted(f.items())}

def decode(data,through):
    if type(data) is not dict or set(data)!={str(n) for n in range(1,through+1)}:
        raise ValueError('complete literal lower Taylor family required')
    out={};dim=native_pair()['sdr'].dim
    for k,rows in data.items():
        n=int(k)
        if type(rows) is not list or len(rows)>2048:raise ValueError('bounded sparse Taylor rows required')
        entries={}
        for r in rows:
            if type(r) is not dict or set(r)!={'inputs','output','coefficient'}:raise ValueError('exact Taylor row required')
            w=r['inputs'];o=r['output']
            if type(w) is not list or len(w)!=n or any(type(i) is not int or not 0<=i<dim for i in w) or type(o) is not int or not 0<=o<dim:
                raise ValueError('literal basis addresses required')
            key=(tuple(w),o)
            if key in entries:raise ValueError('duplicate Taylor coordinate')
            q=rational(r['coefficient'])
            if not q:raise ValueError('omit zero coefficients')
            entries[key]=q
        out[n]=HomMap(n,0,entries)
    bar.validate_family(out,through);return out

def receive_packet(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','through','first','second'}:
        raise ValueError('exact relative Hom input required')
    if packet['coefficient']!='Q' or packet['receiver']!='actual-S-T-relative-coalgebra-comparison':
        raise ValueError('native noncommutative S,T receiver required')
    n=packet['through']
    if type(n) is not int or not 2<=n<=5:raise ValueError('literal arity2..5 required')
    f,g=decode(packet['first'],n),decode(packet['second'],n);h=relative(f,g,n)
    return {'schema':'NativeRelativeHigherHom-v1','input':deepcopy(packet),'relative_T_endomorphism':encode(h),
      'identity':'H=G compose F_inverse; B_T H=H B_T through supplied arity',
      'invertible_relative':bool(unary_matrix_determinant(g[1])),
      'all_lower_choices_retained':True,'ordinary_DGA_map_claimed':False,
      'automatic_promotions':0}

def unary_matrix_determinant(f):
    n=native_pair()['sdr'].dim;A=sp.zeros(n)
    for (w,j),q in f.entries.items():A[j,w[0]]=sp.Rational(q)
    return A.det()

def fixture():
    return {'coefficient':'Q','receiver':'actual-S-T-relative-coalgebra-comparison','through':4,
      'first':encode(old.dilation_formula(2,3,4)),'second':encode(old.dilation_formula(3,5,4))}

def certificate():
    p=fixture();r=receive_packet(p)
    # The full lower-choice chart is exercised by a nontrivial source bar-log.
    z=bar.cohomological_log_example();G=bar.exp_coderivation(z,5)
    f=old.dilation_formula(2,3,5);g=bar.substitute(old.dilation_formula(3,5,5),G,5)
    h=relative(f,g,5);assert not any(v.entries for v in intertwining(h,'T','T',5).values())
    return {'schema':'Theory316RelativeHom-v1','receiver':r,'lower_choice_relative':encode(h),
      'first_determinant':str(unary_matrix_determinant(f[1])),
      'quasi_iso_without_strict_coalgebra_inverse':{'scale':'2','contractible_scale':'0','unary_determinant':'0'},
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory316_hom.py','sha256':file_sha(ROOT/'apoly/theory316_hom.py')}
    install('theory316-hom.json',json_data(out));print('PASS invertible unary bar inversion and all-lower relative comparisons')
