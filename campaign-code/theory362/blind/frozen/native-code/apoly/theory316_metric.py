"""Unimodular transport and lattice-aware Schur residuals on the native form."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import sympy as sp
from theory315_metric import A,receive_family,receive_minimum
from theory257_adjudication import ROOT,install,json_data,file_sha

def ints(x,n,bits):
    if type(x) is not list or len(x)!=n or any(type(v) is not int or abs(v).bit_length()>bits for v in x):
        raise ValueError('literal bounded integer vector required')
    return x

def transport(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','basis','covector','boundary'}:
        raise ValueError('exact integral lattice transport input required')
    if packet['coefficient']!='Z' or packet['receiver']!='unimodular-native-three-state-transport':
        raise ValueError('integral native lattice receiver required')
    rows=packet['basis']
    if type(rows) is not list or len(rows)!=3:raise ValueError('literal basis rows required')
    V=sp.Matrix([ints(r,3,16) for r in rows]);b=ints(packet['covector'],3,24);n=packet['boundary']
    if type(n) is not int or abs(n).bit_length()>128:raise ValueError('literal bounded boundary required')
    if abs(V.det())!=1:raise ValueError('basis must be unimodular over Z, not just rationally invertible')
    # Early guards precede the inherited primitive-basis and residue enumeration.
    base=receive_minimum(receive_family({'coefficient':'Z','receiver':'positive-three-state-integral-lattice',
        'covector':b,'boundary':n}))
    Ap=V.T*A*V;bp=sp.Matrix([b])*V
    ys=[V.inv()*sp.Matrix(x) for x in base['minimizers']]
    assert all(all(v.q==1 for v in y) and (bp*y)[0]==n and (y.T*Ap*y)[0]==base['minimum'] for y in ys)
    return {'schema':'NativeIntegralLatticeTransport-v1','input':deepcopy(packet),
      'transformed_Gram':[[int(v) for v in Ap.row(i)] for i in range(3)],
      'transformed_covector':[int(v) for v in bp],
      'minimum':base['minimum'],'all_transformed_minimizers':[[int(v) for v in y] for y in ys],
      'native_minimizers':base['minimizers'],'period':base['period'],'correction':base['correction'],
      'coordinate_relation':'x=V y; all lattice points retained because det(V)=+/-1',
      'automatic_promotions':0}

def schur(packet):
    if type(packet) is not dict or set(packet)!={'coefficient','receiver','retained'}:
        raise ValueError('exact lattice Schur input required')
    if packet['coefficient']!='Z' or packet['receiver']!='native-first-coordinate-integral-Schur':
        raise ValueError('declared native integral Schur receiver required')
    y=ints(packet['retained'],2,32);C=A[1:,1:];B=A[:1,1:];a=A[0,0]
    S=C-B.T*B/a;center=-(B*sp.Matrix(y))[0]/a
    lo=int(sp.floor(center));candidates=[lo] if center==lo else [lo,lo+1]
    vals=[(sp.Matrix([z,*y]).T*A*sp.Matrix([z,*y]))[0] for z in candidates]
    best=min(vals);arg=[z for z,v in zip(candidates,vals) if v==best]
    continuous=(sp.Matrix(y).T*S*sp.Matrix(y))[0];correction=best-continuous
    assert correction>=0
    return {'schema':'NativeIntegralSchurMinimum-v1','input':deepcopy(packet),
      'Schur_Gram':[[str(v) for v in S.row(i)] for i in range(2)],
      'eliminated_continuous_center':str(center),'continuous_energy':str(continuous),
      'integer_energy':int(best),'arithmetic_correction':str(correction),
      'all_eliminated_minimizers':arg,'correction_class':(y[0]-y[1])%3,
      'zero_correction_iff':'retained[0]-retained[1] divisible by 3',
      'automatic_promotions':0}

def fixture():
    return {'coefficient':'Z','receiver':'unimodular-native-three-state-transport',
      'basis':[[1,1,0],[0,1,1],[0,0,1]],'covector':[0,2,3],'boundary':7}

def certificate():
    r=transport(fixture());S=A[1:,1:]-A[1:,:1]*A[:1,1:]/A[0,0]
    assert S==sp.Matrix([[sp.Rational(44,3),sp.Rational(-14,3)],[sp.Rational(-14,3),sp.Rational(59,3)]])
    examples=[schur({'coefficient':'Z','receiver':'native-first-coordinate-integral-Schur','retained':list(y)})
      for y in product(range(-3,4),repeat=2)]
    assert {r['arithmetic_correction'] for r in examples}=={'0','16/3'}
    bad=sp.diag(2,1,1);assert bad.det()==2
    # Original e0 is the unique primitive-port minimizer at boundary1 for b=e0^T?
    # Use only the exact lattice failure, independent of a minimization claim.
    return {'schema':'Theory316LatticeTransport-v1','transport':r,'Schur_samples':examples,
      'Schur_correction_values':['0','16/3'],'Schur_congruence_index':3,
      'Schur_congruence_kernel_basis':[[1,0],[1,3]],
      'hostile_rational_basis':[[2,0,0],[0,1,0],[0,0,1]],
      'hostile_lost_native_point':[1,0,0],'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory316_metric.py','sha256':file_sha(ROOT/'apoly/theory316_metric.py')}
    install('theory316-metric.json',json_data(out));print('PASS unimodular transport and exact lattice Schur correction')
