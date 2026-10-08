"""Bounded skeptical reconstruction after the final Theory355 math freeze.

SymPy reconstructs universal geometric identities independently of the owner
polynomial engine. Separate tuple arithmetic and character enumeration rebuild
selected native quantum matrices/rates. This is advisory; no owner census,
old top-cycle replay, runtime activation or automatic promotion occurs.
"""
from argparse import ArgumentParser
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import html
import json
import re
import sys
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'apoly'))
BASELINE = '52bd98d4025c07a32714eeb6282bd5df09f7ed95'
V = tuple(product(range(3),repeat=4))
INDEX = {v:i for i,v in enumerate(V)}
Z = ((F(1),F(0)),(F(0),F(1)),(F(-1),F(-1)))
ZERO = (F(0),F(0))


def pin(path):
    return dict(path=path,sha256=sha256((ROOT/path).read_bytes()).hexdigest())


def qadd(a,b): return a[0]+b[0],a[1]+b[1]
def qmul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]
def qconj(a): return a[0]-a[1],-a[1]
def qscale(a,b): return a[0]*b,a[1]*b
def qnorm(a):
    result=qmul(a,qconj(a));assert result[1]==0
    return result[0]
def char(c,v): return Z[sum(a*b for a,b in zip(c,v))%3]
def shift(v,i): return INDEX[tuple((a+b)%3 for a,b in zip(v,V[i]))]


def matrix(records):
    return {(i,j):(F(c[0]),F(c[1])) for i,j,c in records}


def average(x):
    result={}
    for v in V:
        for (i,j),c in x.items():
            ij=shift(v,i),shift(v,j)
            result[ij]=qadd(result.get(ij,ZERO),qscale(c,F(1,81)))
    return {ij:c for ij,c in result.items() if c!=ZERO}


def multiply(a,b):
    rows={}
    for (i,j),c in b.items():rows.setdefault(i,[]).append((j,c))
    result={}
    for (i,k),c in a.items():
        for j,d in rows.get(k,[]):
            result[i,j]=qadd(result.get((i,j),ZERO),qmul(c,d))
    return {ij:c for ij,c in result.items() if c!=ZERO}


def projection_kernel(shell,v):
    total=ZERO
    for chi in V:
        if sum(x!=0 for x in chi)==shell:total=qadd(total,char(chi,v))
    assert total[1]==0
    return total[0]/81


def reject(module,packet,field,value):
    packet=deepcopy(packet);packet[field]=value
    try:module.receive_packet(packet)
    except ValueError:return dict(field=field,value=value,rejected=True)
    raise AssertionError('guard accepted '+field)


def geometry_review():
    import theory355_geometry as owner
    a,b,c,d,t,x0,x1,z,alpha,beta=S.symbols('a b c d t x0 x1 z alpha beta')
    f=S.Matrix((2*t*a*c,2*t*b*d,t*(a*d-b*c),a*d+b*c))
    assert S.expand(f[0]*f[1]+f[2]**2-t**2*f[3]**2)==0
    m=S.Matrix(((x0,z+t),(t-z,x1)));j=S.diag(1,-1)
    assert S.expand(m.det())==x0*x1+z*z-t*t
    assert m.subs(t,-t)-j*m.T*j==S.zeros(2)
    image=m.subs({x0:f[0],x1:f[1],z:f[2],t:t*f[3]},simultaneous=True)
    assert S.simplify(image-2*t*S.Matrix((a,b))*S.Matrix(((c,d),)))==S.zeros(2)
    assert S.simplify(f.subs({a:c,b:-d,c:a,d:-b,t:-t},simultaneous=True)+f)==S.zeros(4,1)
    # Solve the incidence, rather than translating the owner's chart code.
    incidence=(x0+(z+t)*alpha,t-z+x1*alpha)
    solved=S.solve(incidence,(x0,z),dict=True)[0]
    assert solved=={x0:-2*alpha*t-alpha**2*x1,z:t+alpha*x1}
    assert S.expand((x0*x1+z*z-t*t).subs(solved))==0
    inverse=S.solve((x0*beta+z+t,(t-z)*beta+x1),(x1,z),dict=True)[0]
    assert S.simplify(inverse[x1].subs({x0:solved[x0],beta:1/alpha})-x1)==0
    # Central divisor orders use polynomial factorization in the independent chart.
    assert S.factor(inverse[x1].subs(t,0))==-beta**2*x0
    hyperplane=S.groebner((x1,x1+z*z),x1,z)
    line=S.groebner((x1,z,x1+z*z),x1,z)
    assert [n for n in range(5) if hyperplane.reduce(z**n)[1]!=0]==[0,1]
    assert [n for n in range(5) if line.reduce(z**n)[1]!=0]==[0]
    generators=S.Matrix(((1,1),(1,-1)))
    assert abs(generators.det())==2
    snf=smith_normal_form(generators,domain=S.ZZ)
    assert sorted(abs(snf[i,i]) for i in range(2))==[1,2]
    delta=S.Matrix((1,-1));pairing=S.Matrix(((0,1),(1,0)))
    reflection=S.eye(2)+delta*(delta.T*pairing)
    assert reflection==pairing and (delta.T*pairing*delta)[0]==-2
    X,Y=S.symbols('X Y',real=True);r=X*X+Y*Y
    antipode=S.Matrix((-X/r,-Y/r))
    jac=S.simplify(antipode.jacobian((X,Y)).det())
    assert S.simplify(jac+1/r**2)==0
    # eta+r*eta=0, the receiver-local Lagrangian corollary's actual input.
    assert S.simplify(jac/(1+1/r)**2+1/(1+r)**2)==0
    sphere=S.Matrix((2*X/(1+r),-2*Y/(1+r),(1-r)/(1+r)))
    assert S.simplify(sphere.dot(sphere)-1)==0
    assert S.simplify(sphere.diff(X).cross(sphere.diff(Y)).dot(sphere)+4/(1+r)**2)==0
    # Two paths to one source point have different forced target kernel limits.
    limits=[]
    for k in (0,1):
        transported=S.Matrix(((0,0),(-2*t,k*t)))
        assert transported*S.Matrix((k,2))==S.zeros(2,1)
        limits.append([k,2])
    assert S.Matrix.hstack(*map(S.Matrix,limits)).det()!=0
    out=owner.receive_packet(owner.fixture('local-kernel-resolution'))['analysis']['result']['construction']
    resolution=out['actual_local_kernel_resolution']
    assert resolution['strict_transform_line_closures']['hyperplane']['generic_multiplicities_E_F']==[1,2]
    assert resolution['deck_nonlift']['distinct_target_limits']==[[0,1],[1,2]]
    sp=owner.specialization((1,1));assert sp['central_Weil_coefficient']==2
    guards=[reject(owner,owner.fixture(),'split_coordinate','0'),
            reject(owner,owner.fixture(),'automatic_promotions',False),
            reject(owner,owner.fixture(),'coefficient','rational projectors made integral'),
            reject(owner,owner.fixture(),'orientation','outward sphere without sign correction')]
    return dict(symbolic_engine='SymPy '+S.__version__,universal_quadric_deck_and_rank_one_identity=True,
        incidence_solved_independently=True,central_quotient_lengths=[1,2],central_resolution_cycle=[1,2],
        smith_invariants=[1,2],Picard_Lefschetz_reflection=[[0,1],[1,0]],delta_square=-2,
        sphere_orientation='negative of outward; positive first-factor complex orientation',
        anti_density_and_Lagrangian_pullback_zero=True,
        Kahler_corollary='omega0=pr1*eta+pr2*eta on P1xP1; pullback by holomorphic inverse S_t, t!=0',
        deck_nonlift_two_target_limits=[[0,1],[1,2]],local_resolution_only=True,hostile_guards=guards)


def entropy_review():
    import theory355_entropy as owner
    b={0:Z[0],1:Z[1]}
    rho={(i,i):(F(81,83),F(0)) for i in range(81)}
    for i,c in b.items():
        for j,d in b.items():rho[i,j]=qadd(rho.get((i,j),ZERO),qscale(qmul(c,qconj(d)),F(81,83)))
    sigma=average(rho)
    assert average(sigma)==sigma
    assert multiply(rho,sigma)!=multiply(sigma,rho)
    data=owner.density(owner.factor_fixture())
    assert matrix(owner.entries(data['rho']))==rho and matrix(owner.entries(data['sigma']))==sigma
    spectrum=Counter()
    for chi in V:
        amp=ZERO
        for i,c in b.items():amp=qadd(amp,qmul(qconj(char(chi,V[i])),c))
        spectrum[(81+qnorm(amp))/83]+=1
    assert spectrum==Counter({F(82,83):54,F(85,83):27})
    assert Counter(e['eigenvalue'] for e in data['fourier'])==spectrum
    coefficients=[F(0)]*4;overlaps=Counter()
    for v in V[1:]:
        moved={shift(v,i):c for i,c in b.items()};overlap=ZERO
        for i,c in b.items():overlap=qadd(overlap,qmul(qconj(c),moved.get(i,ZERO)))
        square=qnorm(overlap)/4;overlaps[square]+=1
        term=F(2,83)*(1-square)
        for s in range(1,5):coefficients[s-1]-=term*projection_kernel(s,v)
    assert overlaps==Counter({F(0):78,F(1,4):2})
    assert coefficients==[F(7,2241),F(2,249),F(20,2241),F(8,2241)]
    witness=owner.faithful_witness_production(data)
    assert witness['production_Psi_coefficients']==coefficients and witness['log_ratio']==3
    q4=[-projection_kernel(s,(1,1,1,1)) for s in range(1,5)]
    assert q4==[F(4,81),F(-2,27),F(4,81),F(-1,81)]
    lower=81*F(19,288)*F(7,24)**4
    assert lower==F(45619,1179648)
    # Independent polynomial integral behind the rational lower certificate.
    x=S.symbols('x');assert S.integrate((1-x-S.Rational(8,3)*x*x)/4,(x,0,S.Rational(1,2)))==S.Rational(19,288)
    # Exact E-relative capacity witness; this trace is Tr81/81.
    vertex={(0,0):(F(81),F(0))}
    assert average(vertex)=={(i,i):Z[0] for i in range(81)}
    # Proper fixed support retains original trace, not Tr(rank P)/rank P.
    fixed_packet=owner.fixture('entropy-dissipation');fixed_packet['u']='0'
    fixed_packet['factor']=dict(kind='gram-plus-identity',columns=1,epsilon='0',
        entries=[[i,0,[str(c[0]),str(c[1])]] for i,v in enumerate(V) for c in [char((1,0,2,1),v)]])
    fixed=owner.receive_packet(fixed_packet)['analysis']['result']['construction']
    assert fixed['density']['rho_rank']==fixed['density']['E_rho_rank']==1
    assert fixed['dissipation']['log_formula_admitted_at_supplied_time'] is True
    singular=owner.fixture('entropy-dissipation');singular['u']='0';singular['factor']['epsilon']='0'
    singular_out=owner.receive_packet(singular)['analysis']['result']['construction']
    assert singular_out['density']['rho_rank']==1 and singular_out['density']['E_rho_rank']==81
    assert singular_out['dissipation']['log_formula_admitted_at_supplied_time'] is False
    # Independent literal entangled n2 group average, using no owner ancilla routine.
    entangled={(i,j):(F(81),F(0)) for i in (0,3) for j in (0,3)}
    reference={};supports=[]
    for v in V:
        support=(2*shift(v,0),2*shift(v,1)+1);supports.append(set(support))
        for i in support:
            for j in support:reference[i,j]=qadd(reference.get((i,j),ZERO),Z[0])
    assert len(set.union(*supports))==sum(map(len,supports))==162
    assert sum(reference.get((i,i),ZERO)[0] for i in range(162))/162==1
    amp=owner.finite_amplification_witness()
    assert matrix(amp['actual_rho'])==entangled and matrix(amp['actual_E2_rho'])==reference
    assert amp['rho_rank']==1 and amp['E2_rank']==81 and amp['E2_positive_eigenvalue']==2
    assert amp['native_ancilla_allocation_api'] is False
    decay=owner.receive_packet(owner.fixture('entropy-decay'))['analysis']['result']
    assert decay['written_complete_finite_amplification_entropy_bound'] is True
    assert decay['native_ancilla_allocation_api'] is False
    # Fixed nonscalar spectrum follows directly from the literal translation polynomial.
    hostile=owner.nonprimitive_hostile()
    fixed_spectrum=Counter(1+F(2,5)*(char((0,0,0,1),v)[0]+qconj(char((0,0,0,1),v))[0]) for v in V)
    assert fixed_spectrum==Counter({F(9,5):27,F(3,5):54})
    assert hostile['relative_entropy_to_E_exact_zero'] is True
    guards=[reject(owner,owner.fixture(),'trace','Tr81'),reject(owner,owner.fixture(),'reference','scalar-I'),
            reject(owner,owner.fixture(),'automatic_promotions',False),reject(owner,owner.fixture(),'u',0.5)]
    return dict(independent_field_arithmetic='(a,b)=a+b*zeta; zeta^2+zeta+1=0',
        actual81_term_E_average_matches=True,default_noncommutation=True,
        default_rho_spectrum={'243/83':1,'81/83':80},default_reference_spectrum={str(k):v for k,v in sorted(spectrum.items())},
        production_log3_Psi_coefficients=list(map(str,coefficients)),q4_Psi_coefficients=list(map(str,q4)),
        c_star_Psi_coefficients=list(map(lambda a:str(81*a),q4)),rational_c_lower=str(lower),
        rate_order_proof_reviewed='A>B>0 for each t>0; differences of finite positive integrals',
        q0_integral_divergent=True,EP_convention='EP>=cD; source alpha>=c/2',
        sharp_capacity='log81; attained by pure vertex',
        support_corner_trace_preserved=True,singular_u0_finite_log_withheld=True,
        uniform_finite_ancilla_proof_reviewed=True,ancilla_trace='Tr/(81n); no corner renormalization',
        entangled_n2={'rho_rank':1,'reference_rank':81,'reference_positive_eigenvalue':2,'D':'log81','actual_trace':'Tr162/162'},
        native_ancilla_allocation=False,infinite_amplification=False,
        nonscalar_fixed_spectrum={'9/5':27,'3/5':54},primitive_scalar_decay_false=True,hostile_guards=guards)


def source_review():
    packet=json.loads((ROOT/'theory355-source-packet.json').read_text());pins=[];anchors=0
    for row in packet['sources']+packet['official_standard_premises']:
        for key in ('source','metadata','archive'):
            blob=row.get(key)
            if not isinstance(blob,dict) or 'path' not in blob:continue
            raw=(ROOT/blob['path']).read_bytes();assert sha256(raw).hexdigest()==blob['sha256']
            pins.append(dict(path=blob['path'],sha256=blob['sha256']))
            for anchor in blob.get('anchors',[]):
                if 'html_article_id' in anchor:
                    pattern='<article class="env-(?:lemma|definition)" id="'+anchor['html_article_id']+'">[\\s\\S]*?</article>'
                    selected=re.search(pattern,raw.decode()).group().encode()
                    rendered=html.unescape(re.sub('<[^>]+>','',selected.decode())).strip().encode()
                    assert sha256(rendered).hexdigest()==anchor['selected_rendered_text_sha256']
                else:selected=b''.join(raw.splitlines(keepends=True)[anchor['start_line']-1:anchor['end_line']])
                assert sha256(selected).hexdigest()==anchor['passage_sha256'];anchors+=1
    assert len(pins)==25 and anchors==18
    supplement=json.loads((ROOT/'theory355-standard-premise-supplement.json').read_text())
    assert supplement['source']==pin(supplement['source']['path'])
    setup=(ROOT/supplement['source']['path']).read_text()
    article=re.search('<article[^>]*id="02QL"[\\s\\S]*?</article>',setup).group()
    rendered=html.unescape(re.sub('<[^>]+>','',article)).strip()
    assert 'locally Noetherian' in rendered and 'universally catenary' in rendered and 'dimension function' in rendered
    pins.append(supplement['source'])
    return dict(pins=pins,selected_anchors_rehashed=anchors,
        exact_hypotheses_reviewed=['finite type over dimension-function field base','reduced complement for localization',
            'proper immersion degree detector','rank4 bundle; k=-2; i=2','normal integral Noetherian Pic-to-Cl injection'],
        CH1_Cl_Pic_local_global_proof_reviewed=True,
        height_one_divisorial_bridge='normality gives I=O(-ell); local Cartier would make I invertible and principal',
        source_authority='selected premises only; no full paper absorption or automatic theorem transport',
        extra_fresh_reader='bounded read-only standard-premise adversary; no counterexample; advisory only',
        upstream_setup_article=dict(tag='02QL',article_sha256=sha256(article.encode()).hexdigest(),
                                   rendered_sha256=sha256(rendered.encode()).hexdigest(),receiver='SpecQ/C, delta0'),
        unread_debt='unread paper regions and inherited prelog version ambiguity; no recursively complete source closure',mirrors_read_only=True)


def review():
    source=source_review();spec=json.loads((ROOT/'theory355-publication-spec.json').read_text())
    assert spec['main_review']==pin('theory355-main-integration.md')
    assert type(spec['automatic_promotions']) is int and spec['automatic_promotions']==0
    expected={'relative-quadric-cycle-family':('Theory355RelativeQuadricMonodromyInput','Theory355RelativeQuadricMonodromyConstruction'),
              'fixed-algebra-relative-entropy':('Theory355FixedAlgebraEntropyInput','Theory355FixedAlgebraEntropyConstruction')}
    assert {row['executor'] for row in spec['schemas']}==set(expected)
    for row in spec['schemas']:assert (row['inputs'][0],row['output'])==expected[row['executor']] and len(row['inputs'])==1
    tests=json.loads((ROOT/'theory355-mathematical-tests.json').read_text());assert tests['tests']==27 and tests['status']=='PASS'
    paths=['AGENTS.md','theory355-scope.md','theory355-baseline.json','theory355-blind-halo.json',
        'theory355-source-packet.json','theory355-source-reading.md','campaign-code/theory355/source-reader.py',
        'apoly/theory355_geometry.py','theory355-geometry.md','theory355-geometry-evidence.json','tests/test_theory355_geometry.py',
        'apoly/theory355_entropy.py','theory355-entropy.md','theory355-entropy.json','theory355-entropy-evidence.json',
        'theory355-entropy-evidence-alias.json','tests/test_theory355_entropy.py','theory355-entropy-validation.json',
        'theory355-entropy-validation-advisory-v1.json','campaign-code/theory355/geometry-validation.json',
        'theory355-main-integration.md','theory355-publication-spec.json','theory355-mechanism-contracts.json',
        'theory355-mathematical-tests.json','theory355-closure.md','next-campaign-after-theory355.md',
        'theory355-standard-premise-supplement.json',
        'theory353-levy.md','apoly/theory353_levy.py','theory354-clock.md','apoly/theory354_clock.py',
        'campaign-code/theory355/independent-review.py','theory355-independent-review.md']
    allpins=[pin(path) for path in paths]+source['pins']
    assert len({p['path'] for p in allpins})==len(allpins)
    return dict(schema='Theory355IndependentMathematicalReview-v1',status='PASS',baseline=BASELINE,
        automatic_promotions=0,formal_kernel_checked=False,runtime_audit=False,owner_censuses_replayed=False,
        old_signed_incidence_or_top_cycle_replayed=False,mathematical_family_count=2,
        authority='advisory independent exact reconstruction and written-proof review; root alone adjudicates',
        reconstruction={'geometry':geometry_review(),'entropy':entropy_review()},primary_premise_check=source,
        root_specification_review={'two_literal_sorts':True,'root_Lagrangian_corollary':True,
            'finite_amplification_vs_native_M81_separated':True,'27_current_tests_not_41':True,'all15_standing_gates_unchanged':True},
        issues_found_and_resolved=['root clarified source/product notation explicitly for omega0 before final freeze',
            'local ideal-to-divisor normal height-one bridge independently supplied',
            'nested runtime authority guard hardened before freeze; actual activation audit remains separate'],
        residuals=['global/semistable model and cycle tracking','integral thimble/Floer adapter','optimal conditional/complete constant',
            'native ancillary allocation and infinite/diffuse bridge','all15 standing hard gates','selective formal kernels'],
        reopening=['changed pinned proof/dependency','new global modification or comparison producer',
            'new native ancilla/infinite receiver','concrete proof or guard failure'],
        producer=pin('campaign-code/theory355/independent-review.py'),pins=allpins)


if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--output',default='theory355-independent-review.json');parser.add_argument('--check',action='store_true')
    args=parser.parse_args();result=review();rendered=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.check:assert (ROOT/args.output).read_text()==rendered;print('PASS frozen independent mathematical review')
    else:
        with (ROOT/args.output).open('x') as stream:stream.write(rendered)
        print('PASS independently reconstructed relative geometry and complete finite entropy')
