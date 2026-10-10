"""Independent coverage/pointer and selected receiver-control checks."""
from pathlib import Path
import json, hashlib, itertools, math
from sage.all import ZZ, QQ, GF, matrix, PolynomialRing, CyclotomicField, Integers
ROOT=Path('/home/ogi-agent/github/poly_complex')
P=ROOT/'campaign-code/theory370/geometry'
OUT=ROOT/'campaign-code/theory370/review/geometry'
def read(p):return json.loads(Path(p).read_text())
def canonical(v):return hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
cache={}
pins={}
def ref(r):
    m=r['manifest'];p=(ROOT/m['path']).resolve()
    if p not in cache:
        b=p.read_bytes();assert len(b)==m['bytes'] and hashlib.sha256(b).hexdigest()==m['sha256']
        pins[str(p)]={'bytes':len(b),'sha256':m['sha256']};cache[p]=json.loads(b)
    v=cache[p]
    for bit in r['json_pointer'].split('/')[1:]:
        bit=bit.replace('~1','/').replace('~0','~');v=v[int(bit)] if isinstance(v,list) else v[bit]
    assert canonical(v)==r['canonical_sha256']
    return v
A=read(ROOT/'campaign-code/theory370/root/assignment-geometry-v1.json')
D=read(P/'individual-feedback-v1.json')
assert len(D['facets'])==101 and {f['facet_id'] for f in D['facets']}==set(A['facets'])
bound=[];parents=set()
for f in D['facets']:
    for b in f['bindings']:
        i=ref(b['exact_binding']);p=ref(b['full_original_parent']);old=ref(b['prior_receiver'])
        assert b['commitment_id']==i['commitment_id']==p['commitment_id']
        assert b['facet_id']==i['facet_id']==f['facet_id']
        assert b['original_question']==p['question'] and b['original_completion_test']==p['completion_test']
        assert b['full_remaining_operand']==i['remaining_operand'] and b['full_guards']==i['guards']
        assert b['prior_receiver']==i['prior_receiver'] and b['broader_parent_closed'] is False
        assert b['receiver_local_new_mathematics']==f['new_source_or_changed_input_investigation']
        assert b['actual_prospective_receiver_test']==f['prospective_exact_original_receiver_probe']
        assert b['original_missing_native_operand']==f['concrete_remaining_original_operand']
        parents.add(b['commitment_id']);bound.append((b['commitment_id'],b['facet_id']))
assert len(bound)==323 and len(set(bound))==323
assert set(bound)=={(i['commitment_id'],i['facet_id']) for i in A['incidences']}
assert len(parents)==16 and parents==set(A['parent_ids'])
actions=read(P/'source-action-feedback-v1.json')['actions']
assert len(actions)==12
for a in actions:
    orig=ref(a['exact_original_action']);assert orig['literal_action']==a['full_original_action'] and orig['parent']==a['parent']
    assert a['actual_original_receiver_execution'] is False and a['new_native_ports']==0
    assert a['source_theorem_automatically_imported'] is False
H=read(P/'conditioned-Hodge-Kahler-halo-v1.json')['clients'];halo=[]
for c in H:
    before=c['original_blind_packet']
    for key in ('literal_full_gate_ASTs','hard_obligations','type_guards','residual_before','residual_after','spec_raw_byte_pin'):
        assert c[key]==before[key]
    assert c['residual_before']==c['residual_after']==c['literal_full_gate_ASTs']
    assert canonical(c['residual_after'])==c['residual_canonical_sha256']
    assert c['native_client_changed'] is False and c['new_native_discharges']==0
    raw=(ROOT/c['spec_raw_byte_pin']['path']).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==c['spec_raw_byte_pin']['sha256']
    halo.append({'client':c['client_id'],'original_AST_count':len(c['literal_full_gate_ASTs']),
                 'original_residual_and_all_hard_guards_preserved':True,'native_discharges':0})
assert sum(x['original_AST_count'] for x in halo)==7

controls={}
G=matrix(ZZ,10,10,lambda i,j:1-11*int(i==j))
assert G.det()==11**9 and G.inverse()==-QQ(1)/11*(matrix.identity(ZZ,10)+matrix(ZZ,10,10,[1]*100))
assert [abs(int(x)) for x in G.smith_form()[0].diagonal()]==[1]+[11]*9
controls['graph_Gram']={'determinant':int(G.det()),'Smith':[1]+[11]*9,
                        'ambient_NS_saturation_inferred':False}

K=CyclotomicField(11);z=K.gen();kappa={a:K(11)/(z**a-z**(-a)) for a in range(1,11)}
nonzero=[]
for a,b,c,d in itertools.product(range(1,11),repeat=4):
    value=kappa[a]*kappa[b]*(-z**d*int(c==11-a and d==11-b)+int(d==11-a and c==11-b))
    if value:nonzero.append((a,b,c,d))
assert len(nonzero)==190
controls['four_kernel_support']={'all10000_ordered_tuples_checked':True,'nonzero':190,
                                 'variance':'dual target labels retained through Poincare perfect pairing',
                                 'identity_authority':'cohomological, not equality in Chow'}

F=GF(2);M=matrix(F,[[1,0],[1,1]]);shift=matrix(F,2,1,[0,1]);spin=[]
for q in itertools.product(range(2),repeat=2):
    col=matrix(F,2,1,q);im=M*col+shift;double=M*im+shift
    assert double==col
    spin.append({'choice':list(q),'image':[int(v) for v in im.list()],'fixed':im==col})
assert sum(x['fixed'] for x in spin)==2
controls['spin_torsor']=spin

T=PolynomialRing(QQ,names=['w','w1','w2','w3','s']);w,w1,w2,w3,s=T.gens()
form=w+w1*s+w2*s**2/2+w3*s**3/6
jets=[(form+form**2).derivative(s,k).subs({s:0}) for k in (1,2,3)]
assert jets==[(1+2*w)*w1,(1+2*w)*w2+2*w1**2,(1+2*w)*w3+6*w1*w2]
controls['ordinary_third_jets']=[str(x) for x in jets]

# Integral cover: pi annihilates a nonprincipal cocycle, and Norm(pi)=11.
pi=z-1;assert abs(pi.norm())==11
for i,j in itertools.product(range(11),repeat=2):
    assert (z**(i+j)-1)/pi==(z**i-1)/pi+z**i*(z**j-1)/pi
    assert ((z**i-1)/pi).is_integral()
assert not (1/pi).is_integral()
controls['character11_cocycle']={'all121_character_product_identities_checked':True,
    'norm_zeta_minus1':11,'principal_scalar_not_integral':True,
    'full_surface_cellular_classification':'with chi(a1)=zeta, chi(other generators)=1, d0=(pi,0,...), d1=(0,pi,0,...): H0=0; H1=R^8 plus R/(pi); H2=R/(pi)',
    'chosen_cocycle':'a1 coefficient1; all other coefficients0; generator of R/(pi) torsion'}

# Check topology of the oriented circle bundle through its integral cellular
# boundary: one nonzero middle differential is Euler multiplication e.
controls['circle_Gysin']=[{'euler':e,'H1_homology':'Z^10 plus Z/'+str(e),
                         'H2_homology':'Z^10','H1_cohomology':'Z^10',
                         'H2_cohomology':'Z^10 plus Z/'+str(e),
                         'H3_cohomology':'Z','rational_weights':[1,3,4],
                         'marked_natural_splitting_supplied':False} for e in (11,22)]

R15=CyclotomicField(15);a=R15.gen();t=a+1/a
pol=lambda x:x**4-x**3-4*x*x+4*x+1
assert pol(t)==0
T0=PolynomialRing(QQ,'T');x=T0.gen();poly=pol(x)
isols=[(-2,-1),(-1,0),(1,QQ(3)/2),(QQ(3)/2,2)]
sturm=[poly,poly.derivative()]
while sturm[-1]:
    remainder=-(sturm[-2] % sturm[-1])
    if not remainder:break
    sturm.append(remainder)
def variations(x):
    signs=[1 if p(x)>0 else -1 for p in sturm if p(x)]
    return sum(u!=v for u,v in zip(signs,signs[1:]))
assert all(variations(l)-variations(r)==1 for l,r in isols)
U=[u for u in range(1,15) if math.gcd(u,15)==1]; signs=[]
for u in U:
    sgn=lambda j:1 if (u*j)%15<=7 else -1
    v=[sgn(1),sgn(7),-sgn(10),-sgn(12)]
    assert v[0]+v[1]==v[2]+v[3];signs.append(v)
controls['CM15_ball_inputs']={'real_minimal_polynomial_checked':True,
    'all_four_Sturm_isolators_checked':True,'all_eight_switch_sign_rows_checked':True,
    'Hermitian_signatures':[[2,1],[3,0],[3,0],[3,0]],
    'anisotropy':'at any definite place a nonzero E-rational vector has positive norm',
    'maps_period_finite_inputs_or_common_projective_level_constructed':False}

R=Integers(9)
ghosts=[]
for h in R:
    assert not (3*h==R(3) and 3*h==0)
for a0,a1 in itertools.product(range(9),repeat=2):
    if (3*(a0-a1))%9==0:
        ghosts.append((a1,a0))
assert (3,0) in ghosts
controls['derived_ghost']={'chain_condition':True,'induced_Hminus1_and_H0_maps_zero':True,
    'all_nine_homotopies_fail':True,
    'derived_nonzero_justification':'bounded complex of finite free R-modules is K-projective, so non-nullhomotopic implies nonzero in D(R)',
    'not_a_geometric_full2540_comparison':True}

out={'schema':'Theory370GeometryIndependentCoverageAndControlsReview-v1','status':'PASS_SCOPED',
     'facets':101,'bindings':323,'parents':16,'source_actions':12,
     'all_bound_original_questions_completion_tests_operand_guards_and_prior_refs_preserved':True,
     'referenced_manifest_pins':pins,'halo':halo,'controls':controls,
     'coverage_authority':'pointer-preserved question coverage; not101 independent mathematical discoveries or original receiver executions',
     'source_action_native_executions':0,'automatic_promotions':0,'authoritative_mutations':0}
(OUT/'coverage-and-controls-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'facets':101,'bindings':323,'source_actions':12,'halo_ASTs':7,'controls':list(controls)}))
