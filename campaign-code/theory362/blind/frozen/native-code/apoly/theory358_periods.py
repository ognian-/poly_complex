"""Literal actual-X SNC torus cycles with marked native chains and periods.

Thirty triple-point tori are concrete maps into the affine Kummer variety.
Their native class is reconstructed through the new phase comparison. This
does not turn the standard Milnor-fibre Pham simplex into a cycle in X, and
does not supply the remaining lower-weight60 classes or integral MHS split.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import lcm

import theory348_integral as native

SCHEMA='Theory358ActualBoundaryTorusInput-v1'
INPUT_SORT='ActualSNCTripleTorusInput358'
OUTPUT_SORT='ActualSNCTripleTorusConstruction358'
TRIPLES=tuple(combinations(range(5),3))


def det3(a):
    return sum((-1)**len([1 for i in range(3) for j in range(i+1,3) if p[i]>p[j]])*
               a[0][p[0]]*a[1][p[1]]*a[2][p[2]]
               for p in ((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)))


def stratum_guard(I,sheet):
    if type(I) is not tuple or I not in TRIPLES or type(sheet) is not int or not 0<=sheet<3:
        raise ValueError('ordered literal coordinate triple and cube-root sheet0..2 required')
    return tuple(i for i in range(5) if i not in I)


def native_torus(I,sheet):
    """Integral phase image, reconstructed by dual center-edge intersections."""
    j,ell=stratum_guard(I,sheet)
    if 0 not in I:
        # Thenj=0 andell is the single omitted original affine coordinate.
        axis=ell-1;axes=tuple(a for a in range(4) if a!=axis)
        chain={native.cell_address(tuple(sheet if a==axis else v[a] for a in range(4)),axes):1
               for v in product(range(3),repeat=4) if v[axis]==sheet}
    else:
        # Original affine rows1..4; q0 is the first source circle coordinate.
        rows=[[int(r==a)-int(a==0) for a in I] for r in range(1,5)]
        cofactor=[(-1)**r*det3([row for i,row in enumerate(rows) if i!=r]) for r in range(4)]
        normal=[int(r==ell)-int(r==j) for r in range(1,5)]
        orientation=cofactor[j-1]//normal[j-1]
        if cofactor!=[orientation*n for n in normal] or abs(orientation)!=1:
            raise AssertionError('actual parameterorientation/coorientation mismatch')
        chain={}
        for r in (j-1,ell-1):
            axes=tuple(a for a in range(4) if a!=r)
            target=(sheet+1)%3 if r==ell-1 else sheet
            coefficient=orientation*(-1)**r*normal[r]
            for v in product(range(3),repeat=4):
                if (v[ell-1]-v[j-1])%3==target:
                    chain[native.cell_address(v,axes)]=coefficient
    if native.boundary(3,chain):
        raise AssertionError('proposed actual-torus native chain is not a cycle')
    return chain


def top_coordinates(I,sheet):
    return native.top_coordinates(native_torus(I,sheet))


def logarithmic_period(receiver_I,source_I):
    """Normalized torus period: constant Laurent coefficient of the log wedge."""
    j,_=stratum_guard(receiver_I,0)
    stratum_guard(source_I,0)
    return det3([[int(r==a)-int(j==a) for a in source_I] for r in receiver_I])


def normalized_period(receiver_I,power,source_I,sheet):
    """Exact coefficient pair in Q(eta), eta=exp(pi*i/3), eta^2-eta+1=0."""
    stratum_guard(receiver_I,0);stratum_guard(source_I,sheet)
    if type(power) is not int or not 0<=power<=2:
        raise ValueError('supplied monomial power0..2 required')
    if power==0:
        return (logarithmic_period(receiver_I,source_I),0)
    if receiver_I!=source_I:
        return (0,0)
    # eta_sheet=eta^(1+2sheet). The monomial is (Zell/Zj)^power.
    exponent=(power*(1+2*sheet))%6
    return ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))[exponent]


def actual_point(I,sheet,radius,turns):
    """Exact algebraic point on the supplied literal three-torus map."""
    from sage.all import QQ,QQbar,PolynomialRing
    j,ell=stratum_guard(I,sheet)
    radius=F(radius);turns=tuple(F(x) for x in turns)
    if len(turns)!=3 or any(not 0<=a<1 for a in turns) or not 0<3*radius**3<1:
        raise ValueError('three canonical turns and0<3radius^3<1 required')
    conductor=lcm(6,*(a.denominator for a in turns))
    if conductor>120:
        raise ValueError('bounded exact algebraic point conductor at most120')
    zeta=QQbar.zeta(conductor)
    Z={j:QQbar(1)}
    Z.update({i:QQbar(QQ(str(radius)))*zeta**int(a*conductor) for i,a in zip(I,turns)})
    s=QQbar(1)+sum(Z[i]**3 for i in I)
    ring=PolynomialRing(QQbar,'h');h=ring.gen()
    candidates=(h**3-s).roots(multiplicities=False)
    roots=[r for r in candidates if r.real()>0 and r.real()**2>3*r.imag()**2]
    if len(roots)!=1:
        raise AssertionError('unique holomorphic disk root branch failed')
    root=roots[0]
    eta=zeta**(conductor//6*(1+2*sheet))
    Z[ell]=eta*root
    affine=tuple(Z[i]/Z[0] for i in range(1,5))
    residual=1+sum(z**3 for z in affine)
    if residual!=0 or any(z==0 for z in affine):
        raise AssertionError('actual projective-to-affine point failed equation/nonzero guards')
    return {'projective':tuple(Z[i] for i in range(5)),'affine':affine,
            'equation_residual':residual,'all_coordinates_nonzero':True,
            'root_branch_unique_in_sector':True,'conductor':conductor}


def _rational(value):
    if type(value) is not str or len(value)>64:
        raise ValueError('bounded canonical rational strings required')
    try:answer=F(value)
    except (ValueError,ZeroDivisionError) as e:raise ValueError('exact rational required') from e
    if str(answer)!=value or abs(answer.numerator)>10**6 or answer.denominator>10**6:
        raise ValueError('bounded canonical rational required')
    return answer


def fixture():
    return {'schema':SCHEMA,'stratum':[0,1,2],'sheet':0,'radius':'1/4',
            'turns':['0','1/3','2/3'],'receiver_form':{'stratum':[0,1,2],'power':1},
            'automatic_promotions':0,'source_card_cast':False}


def receive_packet(packet):
    fields={'schema','stratum','sheet','radius','turns','receiver_form','automatic_promotions','source_card_cast'}
    if not isinstance(packet,dict) or set(packet)!=fields or packet['schema']!=SCHEMA:
        raise ValueError('literal native boundary-torus packet fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:
        raise ValueError('native period authority guard')
    if not isinstance(packet['stratum'],list) or any(type(i) is not int for i in packet['stratum']):
        raise ValueError('literal ordered coordinate triple required')
    I=tuple(packet['stratum']);j,ell=stratum_guard(I,packet['sheet'])
    if not isinstance(packet['turns'],list) or len(packet['turns'])!=3:
        raise ValueError('three exact turns required')
    form=packet['receiver_form']
    if not isinstance(form,dict) or set(form)!={'stratum','power'} or not isinstance(form['stratum'],list) or any(type(i) is not int for i in form['stratum']):
        raise ValueError('literal receiving logarithmic monomial form required')
    J=tuple(form['stratum']);stratum_guard(J,0)
    period=normalized_period(J,form['power'],I,packet['sheet'])
    radius=_rational(packet['radius']);turns=tuple(map(_rational,packet['turns']))
    point=actual_point(I,packet['sheet'],radius,turns)
    chain=native_torus(I,packet['sheet']);coordinates=top_coordinates(I,packet['sheet'])
    def algebraic(value):
        from sage.all import RealIntervalField
        field=RealIntervalField(128)
        return {'minimal_polynomial':str(value.minpoly()),
                'real_part_interval':str(value.real().interval(field)),
                'imaginary_part_interval':str(value.imag().interval(field))}
    analysis={'stratum':I,'chart_coordinate':j,'branch_coordinate':ell,'sheet':packet['sheet'],
       'radius':str(radius),'turns':list(map(str,turns)),
       'actual_map':'Zi=radius*exp(2pi*i*ti) fori inI; Zj=1; Zell=eta_sheet*(1+sum Zi^3)^(1/3); zi=Zi/Z0',
       'root_domain':'holomorphic disk root Re(h)>0 and Re(h)^2>3Im(h)^2',
       'actual_affine_point':[algebraic(x) for x in point['affine']],
       'actual_equation_exact_zero':point['equation_residual']==0,
       'all_coordinates_nonzero':point['all_coordinates_nonzero'],
       'point_root_branch_unique':point['root_branch_unique_in_sector'],
       'native_chain':{str(a):v for a,v in chain.items()},'native_chain_boundary':{},
       'native_top_coordinates':[{'label':[label[0],list(label[1]) if isinstance(label[1],tuple) else label[1]],'coefficient':v} for label,v in coordinates.items()],
       'form':{'stratum':J,'power':form['power'],'formula':'(Zell/Zj)^power wedge_(i inI increasing) dlog(Zi/Zj)'},
       'normalized_period':{'eta_basis_coefficients':list(period),'eta_minimal_polynomial':'eta^2-eta+1','eta_branch':'exp(pi*i/3)','normalization':'divide by(2pi*i)^3'},
       'homology_marking_authority':'written phase contraction and exact dual-center-edge local intersections; literal native boundary/coordinates checked',
       'all84_period_basis':False,'full_integral_MHS_split':False,'original_C4_added':0,
       'standard_Pham_chain_cast_into_X':False}
    def jsonable(x):
        if isinstance(x,tuple):return [jsonable(v) for v in x]
        if isinstance(x,list):return [jsonable(v) for v in x]
        if isinstance(x,dict):return {k:jsonable(v) for k,v in x.items()}
        return x
    return {'accepted':True,'input_sort':INPUT_SORT,'output_sort':OUTPUT_SORT,
            'analysis':jsonable(analysis),'automatic_promotions':0,
            'authority':'receiver-local exact algebraic point/native cycle and written period/marking argument',
            'source_card_cast':False}
