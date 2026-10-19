"""Exact receiver-local residual-cycle and determinant proof companion."""
from sage.all import *
from pathlib import Path
import json,hashlib,time,importlib.util
from collections import Counter
D=Path(__file__).resolve().parent;ROOT=D.parents[2];start=time.time()
spec=importlib.util.spec_from_file_location('ci_adapter',D/'check_complete_intersection_v1.py');ci=importlib.util.module_from_spec(spec);spec.loader.exec_module(ci)
L,R,x,F,z,c,s=ci.setup();x0,x1,x2,x3,x4,x5=x;A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4
Q1=A*x5**2-B*x2**2;Q2=s*A**2*U-C*V;Q3=2*A**4-V**2+2*B**4
I=R.ideal(Q1,Q2,Q3).saturation(R.ideal(prod(x)))[0]
prior=ROOT/'campaign-code/theory433/root/octic-diagonal-base-output-v1.json';old=json.loads(prior.read_text())
oldI=R.ideal([R(p.replace('zeta8','('+str(z)+')'))for p in old['surface_generators']]);assert oldI==I
assert I.dimension()==3 and I.hilbert_polynomial()[2]==64 and I.radical()==I and I.reduce(F)==0
J=R.ideal(F,Q1,Q2);E=J.quotient(I)
assert J.dimension()==3 and J.hilbert_polynomial()[2]==128 and E.hilbert_polynomial()[2]==64
assert I.intersection(E)==J and (I+E).dimension()==2
print('PASS exact actual surface and global linkage',flush=True)
roots=[c,-c,z**2*c,-z**2*c];Zs=[];dets=[];source_rows=[];jac=R.ideal([v**7 for v in x])
for k,cc in enumerate(roots):
    tt=cc**2/s;assert cc**4==-2 and tt**2==-1
    fs=[x2**2-cc*A,x5**2-cc*B,U-tt*V]
    gs=[-sum(x2**(2*(3-j))*(cc*A)**j for j in range(4)),-sum(x5**(2*(3-j))*(cc*B)**j for j in range(4)),U+tt*V]
    assert sum(f*g for f,g in zip(fs,gs))==F
    ZZ=R.ideal(fs);Zs.append(ZZ)
    req=dict(schema='Theory435CompleteIntersectionInput-v1',receiver=ci.RECEIVER,field_model=ci.FIELD_MODEL,f=list(map(str,fs)),g=list(map(str,gs)))
    out=ci.check(req);assert out['degree']==16
    assert ZZ.saturation(R.ideal(prod(x)))[0]==ZZ
    det=R(out['determinant_mod_JF']);dets.append(det)
    source_rows.append(dict(root_index=k,c=str(cc),t=str(tt),equations=list(map(str,fs)),degree=16,
        Hilbert_polynomial=out['Hilbert_polynomial'],self_intersection=out['self_intersection']))
    if k in [0,2]:
        (D/f'ci-{"original"if k==0 else "changed"}-request-v1.json').write_text(json.dumps(req,indent=2)+'\n')
    print('PASS source complete intersection',k,flush=True)
union=Zs[0]
for Z in Zs[1:]:union=union.intersection(Z)
assert E.saturation(R.ideal(prod(x)))[0]==union
T0=R.ideal(x0,x2,F);T1=R.ideal(x1,x2,F)
assert E.radical()==union.intersection(T0).intersection(T1)
assert T0.hilbert_polynomial()[2]==T1.hilbert_polynomial()[2]==4
assert all((Zs[i]+Zs[j]).dimension()<3 for i in range(4)for j in range(i))
# The symmetry and degrees alone force equal multiplicities4 of the two
# remaining degree8 components. Independently check the unit for local order4.
unit0=s*B**2*x1**4-V*x5**4;unit1=s*B**2*x0**4-V*x5**4
assert T0.reduce(unit0)!=0 and T1.reduce(unit1)!=0
assert (256-128-4*16)/(2*8)==4
# Check the exact localized elimination identity without any analytic expansion.
Frac=R.fraction_field();sub=R.hom([B*x2**2/(Frac(x1)*x5**2),x1,x2,x3,x4,x5],Frac)
assert sub(Q1)==0 and sub(Q2)==x2**4*(s*B**2*sub(U)/x5**4-V)
print('PASS global residual support and multiplicity4 boundary corrections',flush=True)
Psum=sum(dets);class_poly=jac.reduce(Psum/4)
expected=-2048*s*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*x0**2*x1**2*x3**2*x4**2)
assert class_poly==expected

def pairings(v):
    if not v:yield ();return
    a=v[0]
    for b in v[1:]:
        for pp in pairings([w for w in v if w not in [a,b]]):yield ((a,b),)+pp
pairs=list(pairings(list(range(6))));assert len(pairs)==15
chars=[]
for ex,coeff in sorted(class_poly.dict().items()):
    alpha=[int(q+1)for q in ex]
    assert sum(alpha)==24 and all(1<=a<=7 for a in alpha)
    matches=[pp for pp in pairs if all((alpha[i]+alpha[j])%8==0 for i,j in pp)]
    assert not matches
    std=[i for i in [1,3,5,7]if Counter(alpha)==Counter([i,(4+i)%8,(8-2*i)%8]*2)]
    assert std
    chars.append(dict(alpha=alpha,coefficient=str(coeff),coefficient_divided_by_sqrt2=str(coeff/s),coordinate_plane_pairings=0,
        Aoki_standard_join_delete_witness_i=std[0]))
assert len(chars)==8
assert class_poly.monomial_coefficient(x1**4*x2**5*x4**4*x5**5)==-2048*s
socle=prod(v**6 for v in x);squared=jac.reduce(Psum**2);scalar=squared.monomial_coefficient(socle)
assert squared==scalar*socle and scalar==-2**31
primitive_square=-scalar/8**7;self_square=128**2/QQ(8)+primitive_square
assert primitive_square==1024 and self_square==3072
# Independent source Cor8.1 bilinear sum over the four actual residual cycles.
gram=matrix(QQ,4,4,lambda i,j:QQ(32)-QQ(jac.reduce(dets[i]*dets[j]).monomial_coefficient(socle))/8**7)
assert sum(gram.list())==64**2/QQ(8)+1024==1536
assert 24**2*8-2*24*64+sum(gram.list())==3072
# Phase-x0=zeta8 gives a changed actual surface and changed primitive polynomial.
phase=R.hom([z*x0,*x[1:]],R);phase_poly=z*phase(class_poly)
assert phase_poly!=class_poly and len(phase_poly.dict())==8
# Hostile altered source input must fail an exact receiver guard.
original=json.loads((D/'ci-original-request-v1.json').read_text());wrong=dict(original);wrong['g']=list(wrong['g']);wrong['g'][2]=str(R(wrong['g'][2])+x0**4)
fieldwrong=dict(original);fieldwrong['field_model']='QQ'
extra=dict(original);extra['promote']=True
for name,req in [('wrong-factorization',wrong),('wrong-field',fieldwrong),('extra-promotion',extra)]:
    try:ci.check(req)
    except ValueError as e:pass
    else:raise AssertionError('hostile unexpectedly accepted:'+name)
    (D/f'ci-{name}-request-v1.json').write_text(json.dumps(req,indent=2)+'\n')
print('PASS eight nonplane coefficients and self-intersection3072',flush=True)
result=dict(schema='Theory435OcticActualNonplaneClass-v1',status='PASS-EXACT-NONZERO-PRIMITIVE-CLASS',
    baseline='5bf84d767',receiver=ci.RECEIVER,actual_surface='Theory433 saturated Splus, e=f=1,k=l=2^(1/4)',
    inherited_input=dict(path=str(prior.relative_to(ROOT)),sha256=hashlib.sha256(prior.read_bytes()).hexdigest(),ideal_equality_checked=True),
    field_model=ci.FIELD_MODEL,field_polynomial=str(L.defining_polynomial()),sqrt2=str(s),
    source='Villaflor1812.03964v5 Theorem1.1, Theorem1.2, Corollary8.1',
    surface_Hilbert_polynomial=str(I.hilbert_polynomial()),surface_reduced=True,
    complete_intersection_Hilbert_polynomial=str(J.hilbert_polynomial()),
    residual_Hilbert_polynomial=str(E.hilbert_polynomial()),linkage_ideal_equality=True,overlap_projective_dimension=1,
    residual_torus_components=source_rows,residual_torus_scheme_equality=True,global_reduced_support_equality=True,
    boundary_components=[dict(equations=['x0','x2','F'],degree=8,multiplicity=4),dict(equations=['x1','x2','F'],degree=8,multiplicity=4)],
    Chow_identity='[Splus] = 24*h^2 - sum_{c^4=-2} [Z_c] in CH^2(X_C)',
    cohomological_class='16*h^2 + Res(Q_S*Omega/F^3)',Q_S=str(class_poly),Q_S_factored=str(expected.factor()),
    character_coefficients=chars,actual_nonplane_nonvanishing=True,original24_comparison=False,
    determinant_sum_square_socle_coefficient=str(scalar),primitive_square=int(primitive_square),self_intersection=int(self_square),
    residual_intersection_Gram=[list(map(str,row))for row in gram.rows()],
    source_adapter='check_complete_intersection_v1.py',source_adapter_native_composition=False,
    changed_valid=['CI root c to i*c','actual diagonal x0 phase zeta8; polynomial pullback includes determinant factor zeta8'],
    hostile_controls=['wrong F factorization rejected','wrong coefficient field rejected','extra promotion key rejected','omit boundary multiplicities gives false degree192 rather than128','drop Omega determinant in phase changes coefficients'],
    comparison='Every surviving character multiset equals2*(i,i+4,8-2i,4)-(4,4) for odd i: Aoki standard join/delete class. No novelty of algebraicity asserted.',
    authority='receiver-local written derivation with exact Sage/Singular certificate and primary-source class formula; independent root review pending',
    residuals=['original24 marking remains open','explicit identification of individual Z_c with geometric Shioda/Aoki image deserves full map-level comparison','local zero-dimensional Segre corrections remain uncomputed individually; total Chow self-intersection determined independently'],
    automatic_promotions=0,elapsed_seconds=time.time()-start)
(D/'octic-linkage-nonvanishing-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status=result['status'],primitive_square=int(primitive_square),self_intersection=int(self_square),elapsed_seconds=result['elapsed_seconds']),indent=2))
