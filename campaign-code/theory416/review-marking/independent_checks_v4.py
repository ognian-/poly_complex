"""Independent reconstruction, using fixed artifact choices and stronger intervals.

Run with ./campaign-code/theory361/run-python.sh. Writes only to its own review directory. This does not
re-run the long continuation and does not promote any result.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, time

D=Path(__file__).parent
R=D.parent/'root'/'marking'
t0=time.monotonic()
paths=[R/'cofactor-catalog24-v1.json',R/'pair-relation-span-v4.json',
       Path('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'),
       Path('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'),
       R/'anti-family-specialization-v1.json',R/'anti-conic-family-v2.json',
       R/'anti_monodromy_certificate_v7.py',R/'anti_monodromy_certificate_v6.py',
       Path('../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex')]
co,span,old,cat,special,family=[json.loads(p.read_text()) for p in paths[:6]]
checks={}
for obj in [co,span,old,special,family]:
    pins=obj.get('pins',[])+([obj['input']] if 'input' in obj else [])
    for pin in pins:
        p=Path(pin['path']);assert sha256(p.read_bytes()).hexdigest()==pin['sha256']
checks['input_pins_valid']=True

# Compare the actual modules, not just their ranks or an ambient saturation.
A=matrix(ZZ,old['NS_class_matrix']);M0=matrix(ZZ,old['relation_basis'])
M=M0.stack(matrix(ZZ,[r['vector'] for r in span['selected']]))
L=M.row_module();ids=old['subcatalog_indices'];sub=A.matrix_from_rows(ids).left_kernel()
embedding=matrix(ZZ,len(ids),192)
for i,j in enumerate(ids):embedding[i,j]=1
expected=(sub.basis_matrix()*embedding).row_module()
assert M*A==0 and M0.rank()==90 and L.rank()==114 and L==expected
full=A.left_kernel();coords=matrix(ZZ,[full.coordinate_vector(v) for v in L.basis()])
assert L==L.saturation() and all(abs(x)==1 for x in coords.elementary_divisors() if x)
assert full.rank()-L.rank()==60
checks['lattices']=dict(old_rank=90,new_rank=114,subcatalog_size=len(ids),
  exact_embedded_subkernel_equality=True,full_kernel_rank=int(full.rank()),
  free_residual_rank=60,all_nonzero_smith_invariants_one=True)
print('PASS independent integral modules',flush=True)

# Retain exactly the original lexicographic algebraic places. Numerical
# descriptors are checked against exact algebraic roots, never used as roots.
CI=ComplexIntervalField(768)
P=PolynomialRing(QQ,co['coefficient_symbols']);env=dict(zip(P.variable_names(),P.gens()))
J=P.ideal([P(sage_eval(s,locals=env)) for s in co['coefficient_relations']])
Q=PolynomialRing(QQ,'w');w=Q.gen();roots={};values=[];individual={}
for name in P.variable_names():
    if name.startswith('g'):
        model,index=map(int,name[1:].split('_'))
        source=next(c for n,c in enumerate(cat['generators'][:96]) if (n//48,c['coefficient_field']['g_root_index'])==(model,index))
        f=source['coefficient_field'];gp=Q(sage_eval(f['g_polynomial'],locals={'w':w}))
        import re
        descriptor=f['g_isolating_rectangle']
        match=re.fullmatch(r'(.+) ([+-]) (.+)\*I',descriptor)
        place=CI(RealIntervalField(768)(match[1]),RealIntervalField(768)(match[3])*(1 if match[2]=='+' else -1)) if match else CI(descriptor)
        ga=QQbar.polynomial_root(gp,place)
        print('isolated retained place',name,flush=True)
        ca=-sage_eval(f['c_equation'],locals={'g':ga,'c':QQbar(0)}) if model==0 else (ga*ga)**(QQ(1)/3)
        individual[model,index]=(ga,ca);values.append(CI(ga))
    elif name.startswith('c1_'):values.append(CI(individual[1,int(name[3:])][1]))
    else:values.append(CI({'ii':QQbar(I),'rt2':QQbar(2).sqrt(),'zz3':QQbar.zeta(3)}[name]))
for place,v in zip(co['exact_algebraic_places'],values):
    # Artifact interval strings have decimal uncertainty syntax; Sage preserves it.
    text_interval=place['certified_interval']
    import re
    mm=re.fullmatch(r'(.+) ([+-]) (.+)\*I',text_interval)
    recorded=CI(RealIntervalField(768)(mm[1]),RealIntervalField(768)(mm[3])*(1 if mm[2]=='+' else -1)) if mm else (CI(0,RealIntervalField(768)(text_interval[:-2])) if text_interval.endswith('*I') else CI(text_interval))
    assert recorded.real().lower() <= v.real().lower() <= v.real().upper() <= recorded.real().upper()
    assert recorded.imag().lower() <= v.imag().lower() <= v.imag().upper() <= recorded.imag().upper()
checks['retained_places']=dict(exact_root_isolation_at_catalog_places=True,places=len(values),precision_bits=768)
print('PASS exact retained catalog places',flush=True)

# Reconstruct polynomial restrictions independently by division by the monic
# u² relation, and compare every stored coefficient modulo its defining ideal.
S=PolynomialRing(P,['t','u','z','V']);t,u,z,V=S.gens();local=dict(env,t=t,u=u,z=z,V=V)
mons=[S(sage_eval(a,locals=local)) for a in co['weighted_degree4_basis']]
assert len(mons)==18 and len(set(mons))==18
assert set(mons)==set([t**a*u**b*z**(4-a-b) for a in range(5) for b in range(5-a)]+[V*t,V*u,V*z])
blocks={};curve_checks=[]
for key,row in co['curves'].items():
    idx=int(key);src=cat['generators'][idx];model=idx//48;index=src['coefficient_field']['g_root_index']
    gs=env['g%d_%d'%(model,index)]
    cc=-sage_eval(src['coefficient_field']['c_equation'],locals={'g':gs,'c':P(0)}) if model==0 else env['c1_%d'%index]
    loc=dict(local,g=gs,c=cc)
    q,vmB=[S(sage_eval(x,locals=loc)) for x in src['ideal_generators']]
    storedq=S(sage_eval(row['q'],locals=local));storedv=S(sage_eval(row['V_minus_B'],locals=local))
    assert all(J.reduce(x)==0 for x in (q-storedq).coefficients())
    assert all(J.reduce(x)==0 for x in (vmB-storedv).coefficients())
    AA=q-u*u;BB=V-vmB
    ac=q.monomial_coefficient(t*t);bc=q.monomial_coefficient(t*z);dc=q.monomial_coefficient(z*z)
    disc=CI((bc*bc-4*ac*dc)(*values));assert not disc.contains_zero()
    remainders=[]
    for mon in mons:
        (et,eu,ez,ev),=mon.exponents()
        assert ev in [0,1]
        result=t**et*z**ez*u**(eu%2)*(-AA)**(eu//2)*(BB if ev else 1)
        remainders.append(S({e:J.reduce(c) for e,c in result.dict().items()}))
    saved=co['restriction_blocks'][key]
    assert len(saved['monomials'])==9
    for j,exp in enumerate(saved['monomials']):
        coeffs=[f.monomial_coefficient(S.monomial(*exp)) for f in remainders]
        assert all(J.reduce(a-P(sage_eval(b,locals=env)))==0 for a,b in zip(coeffs,saved['rows'][j]))
    assert set(tuple(e) for e in saved['monomials'])==set(tuple(e) for f in remainders for e in f.exponents())
    blocks[idx]=[[CI(P(sage_eval(a,locals=env))(*values)) for a in row] for row in saved['rows']]
    curve_checks.append(idx)
checks['restriction_blocks']=dict(all_stored_blocks_reconstructed=True,curve_indices=curve_checks,
  nine_coefficients_each=True,all_projection_conics_nonsingular=True)
print('PASS all polynomial restrictions and smooth conics',flush=True)

# Audit the stored 17x17 selections. Fresh higher precision, no QR or changed
# rows; exact permutation bookkeeping. Cofactor sign is immaterial to divisors.
minors=[]
for cert in co['certificates']:
    rows=[blocks[i][j] for i,j in cert['cofactor_matrix_row_references']]
    columns=cert['certified_minor_columns'];assert len(set(columns))==17
    assert set(columns)==set(range(18))-{cert['nonzero_cofactor_index']}
    B=[[rows[i][j] for j in columns] for i in range(17)]
    det=CI(1)
    for k in range(17):
        pivot=next(i for i in range(k,17) if not B[i][k].contains_zero())
        if pivot!=k:B[k],B[pivot]=B[pivot],B[k];det=-det
        p=B[k][k];det*=p
        for i in range(k+1,17):
            factor=B[i][k]/p
            for j in range(k+1,17):B[i][j]-=factor*B[k][j]
    assert not det.contains_zero()
    rel=cert['relation'];assert rel==span['selected'][cert['relation_number']]
    assert len(set(rel['effective_support']))==4
    minors.append(dict(relation=cert['relation_number'],determinant_interval=str(det),zero_excluded=True))
checks['all24_minors']=minors
print('PASS all24 independently certified stored minors',flush=True)

# Generic parameter change in a fresh rational function / quartic quotient.
F=FunctionField(QQ,'r');r=F.gen();U=PolynomialRing(F,'y');y=U.gen();L=(r*r-1)**2/r**2
f=y**4+6*L*y*y+16*L*y-3*L*L
K=F.extension(f,'yy');yy=K.gen();b=yy+2
ee=(b**3-6*b*b+(6+3*(r*r+r**(-2)))*b-8)/(2*L)
assert 2*ee-3*b==yy**3/L
assert r**5/(2*ee-3*b)==r**3*(r*r-1)**2/yy**3
assert f.discriminant()==-110592*r**(-12)*(r-1)**8*(r+1)**8*(r*r+1)**4
T=PolynomialRing(F,'k');k=T.gen()
cleared=T((r**4*k**8)*(r**4/k**8+6*L*r*r/k**4+16*L*r/k**2-3*L*L))
assert cleared==r**8+6*r**4*(r*r-1)**2*k**4+16*r**3*(r*r-1)**2*k**6-3*(r*r-1)**4*k**8
checks['generic_parameter_change']=dict(depressed_quartic=True,scale=True,k_polynomial=True,
  discriminant=True,nonzero_guard='r*(r²−1)*(r²+1) != 0')

def pin(p):
    raw=p.read_bytes();return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
out=dict(schema='Theory416IndependentMarkingReview-v4',automatic_promotions=0,
  status='PASS_BOUNDED_RECONSTRUCTION',pins=[pin(p) for p in paths]+[pin(Path(__file__))],
  checks=checks,seconds=time.monotonic()-t0,
  scope='Exact artifact lattice/modules, retained places, all restriction blocks, all24 minors and generic algebra. Full path execution is not duplicated.',
  authority='independent computational reconstruction plus separate written mathematical audit; root adjudication required')
(D/'independent-checks-v4.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent marking reconstruction',time.monotonic()-t0,flush=True)
