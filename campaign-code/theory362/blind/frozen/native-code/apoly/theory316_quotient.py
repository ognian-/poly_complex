"""Polynomial Euler primitive for diagonal mu_m over Q (or cyclotomic cyclic action)."""
from copy import deepcopy
import sympy as sp
from theory316_rdic import rational
from theory257_adjudication import ROOT,install,json_data,file_sha
X,Y=sp.symbols('x y')

def receive_packet(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','order','weights','form'}:
        raise ValueError('exact quotient one-form input required')
    if packet['coefficient']!='Q' or packet['receiver']!='cyclic-polynomial-closed-one-form':
        raise ValueError('rational polynomial one-form receiver required')
    m=packet['order'];weights=packet['weights'];forms=packet['form']
    if type(m) is not int or not 1<=m<=16:raise ValueError('cyclic order1..16 required')
    if type(weights) is not list or len(weights)!=2 or any(type(a) is not int or not 0<=a<m for a in weights):
        raise ValueError('literal cyclic character residues required')
    if type(forms) is not list or len(forms)!=2:raise ValueError('ordered dx,dy components required')
    polys=[];f=0
    for axis,rows in enumerate(forms):
        if type(rows) is not list or len(rows)>121:raise ValueError('bounded polynomial term list required')
        p=0;seen=set()
        for row in rows:
            if type(row) is not list or len(row)!=3:raise ValueError('exponent,exponent,coefficient row required')
            i,j,c=row
            if any(type(a) is not int or not 0<=a<=10 for a in (i,j)):raise ValueError('nonnegative bounded polynomial exponents required')
            if (i,j) in seen:raise ValueError('duplicate term address')
            seen.add((i,j));q=rational(c)
            if q==0:raise ValueError('omit zero terms')
            if (weights[0]*i+weights[1]*j+weights[axis])%m:raise ValueError('form is not invariant for its declared action')
            term=sp.Rational(q)*X**i*Y**j;p+=term
            f+=term*(X if axis==0 else Y)/(i+j+1)
        polys.append(p)
    curl=sp.expand(sp.diff(polys[1],X)-sp.diff(polys[0],Y));closed=curl==0
    if closed:
        assert all(sp.expand(sp.diff(f,z)-p)==0 for z,p in zip((X,Y),polys))
    return {'schema':'NativeInvariantPrimitiveAnalysis-v1','input':deepcopy(packet),
      'closed':closed,'exterior_derivative_dx_wedge_dy':str(curl),
      'primitive':str(sp.expand(f)) if closed else None,
      'quotient_Kahler_realization': 'd of the displayed invariant polynomial' if closed else 'not decided by this exact-primitive test',
      'authority':'exact diagonal mu_m group-scheme instance over Q; equivalently cyclic after cyclotomic base change',
      'automatic_promotions':0}

def fixture():return {'coefficient':'Q','receiver':'cyclic-polynomial-closed-one-form','order':2,'weights':[1,1],
 'form':[[[3,0,'4'],[1,2,'2']],[[2,1,'2'],[0,3,'4']]]}

def certificate():
    positive=receive_packet(fixture());p=fixture();p['form']=[[[0,1,'-1']],[[1,0,'1']]]
    negative=receive_packet(p);p=fixture();p['form']=[[],[[2,1,'2']]];nonclosed_image=receive_packet(p)
    assert positive['closed'] and not negative['closed'] and not nonclosed_image['closed']
    return {'schema':'Theory316InvariantPrimitives-v1','positive':positive,'old_cotorsion_control':negative,
      'nonclosed_but_Kahler_image':{'analysis':nonclosed_image,'witness':'x^2 d(y^2)'},
      'characteristic_p_hostile':'d(x^p)=0; x^(p-1)dx has no polynomial primitive',
      'logarithmic_hostile':'dx/x has residue1; polynomial Euler constructor inapplicable',
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory316_quotient.py','sha256':file_sha(ROOT/'apoly/theory316_quotient.py')}
    install('theory316-quotient-v2.json',json_data(out));print('PASS all-weight Euler theorem instances and closedness/descent separation')
