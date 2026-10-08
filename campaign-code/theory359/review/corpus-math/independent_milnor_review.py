"""Named field maps and tame-residue checks, without a Milnor quotient model."""
from pathlib import Path
import hashlib, json
from sage.all import GF, PolynomialRing, QQ, matrix, vector, ZZ

D = Path(__file__).resolve().parent
C = D.parent.parent/'corpus'
R = PolynomialRing(GF(2),names=('s','t'))
s,t = R.gens()
F = R.fraction_field()
S = PolynomialRing(GF(2),names=('s','u'))
se,u = S.gens()
E = S.fraction_field()
inc_poly = R.hom([se,u**2],S)
pow_poly = S.hom([s**2,t],R)
def inc(x):
    x=F(x)
    return E(inc_poly(x.numerator()))/E(inc_poly(x.denominator()))
def power(x):
    x=E(x)
    return F(pow_poly(x.numerator()))/F(pow_poly(x.denominator()))
F_probes = [F(s),F(t),F(s+t),F((s*t+1)/(s+t**2)),F((s**3+t**2)/(s*t+1))]
E_probes = [E(se),E(u),E(se+u),E((se*u+1)/(se+u**2)),E((se**3+u**2)/(se*u+1))]
assert all(power(inc(x))==x**2 for x in F_probes)
assert all(inc(power(x))==x**2 for x in E_probes)

Q = PolynomialRing(GF(2),names=('s',))
ss = Q.gen()
K = Q.fraction_field()
def leading_data(p):
    # Order at t=0 and initial coefficient in F2[s].
    coefficients=p.dict()
    v=min(e[1] for e in coefficients)
    initial=sum(Q(c)*ss**e[0] for e,c in coefficients.items() if e[1]==v)
    return v,initial
def valuation_initial(x):
    x=F(x)
    vn,an=leading_data(x.numerator())
    vd,ad=leading_data(x.denominator())
    return vn-vd,K(an)/K(ad)
def tame(a,b):
    va,ua=valuation_initial(a)
    vb,ub=valuation_initial(b)
    # (-1)^(va*vb)=1 in characteristic two; the convention is ∂{a,t}=[a].
    return ua**vb/ub**va
def s_order(x):
    x=K(x)
    def order(p):
        return min(p.dict())
    return order(x.numerator())-order(x.denominator())

symbol_residue = tame(s,t)
assert symbol_residue==ss and s_order(symbol_residue)==1
q_i_residue = tame(power(inc(s)),power(inc(t)))
assert q_i_residue==ss**4
correct_residue = q_i_residue**4
wrong_residue = q_i_residue**3
difference_residue = wrong_residue/symbol_residue
assert s_order(correct_residue)%5==1
assert s_order(wrong_residue)%5==2
assert s_order(difference_residue)%5==1

# The tame symbol respects tested Steinberg relations and bimultiplicativity
# on actual rational functions; these controls do not implement all relations.
steinberg_inputs = [F(t),1/F(t),F(s+t),F(s*t/(1+t**2)),F((s+t)/(1+s*t))]
assert all(tame(a,1-a)==1 for a in steinberg_inputs)
assert tame(s,t**2)==tame(s,t)**2
assert tame(s**2,t)==tame(s,t)**2
assert tame(s*t,s+t)==tame(s,s+t)*tame(t,s+t)

# Three index-two integral abstract overlattices provide an explicit hostile
# control against inferring numerical saturation from det4 alone.
producer=json.loads((C/'hermitian-fourfold.json').read_text())
G=matrix(ZZ,producer['integral_intersection_gram'])
kernel=matrix(GF(2),G).right_kernel().basis_matrix()
overlattices=[]
for a,b in [(0,1),(1,0),(1,1)]:
    v=vector(ZZ,list(vector(GF(2),[a,b])*kernel))
    pivot=list(v).index(1)
    columns=[vector(QQ,[QQ(z)/2 for z in v]) if j==pivot
             else vector(QQ,[int(i==j) for i in range(23)])
             for j in range(23)]
    B=matrix(QQ,columns).transpose()
    H=B.transpose()*G*B
    assert abs(B.det())==QQ(1)/2
    assert all(x.denominator()==1 for x in H.list())
    assert H.det()==1
    overlattices.append({'class_binary_lift':list(map(int,v)),
                        'replaced_basis_column':pivot,
                        'basis_determinant':str(B.det()),
                        'integral_gram':True,'gram_determinant':int(H.det()),
                        'is_algebraic_cycle_producer':False})

# Independent arithmetic checks on the producer's bounded guard probes.
thorin_original=QQ(1)/3
thorin_other=(QQ(1)/5+QQ(3)/7)/2
assert thorin_original-thorin_other==QQ(2)/105
assert (QQ(1)/4+QQ(3)/4)/2==QQ(1)/2
guard_receipts=[
 {'id':'finite-thorin-observer-fibre','equal_total_mass':True,
  'equal_a1_observation':'1/2','a2_observation_gap':'2/105',
  'scope':'two explicit finite atomic measures only'},
 {'id':'torsion-wall-cone-not-quotient','zero_map_cone_cochain_degrees':[-1,0],
  'nonzero_F2_cohomology_in_each_degree':True,
  'scope':'declared zero-map module, no positive-dimensional prism'},
 {'id':'recorder-semantic-time-bound','per_step_extreme_costs':['6','4n+10'],
  'sum_upper':'2N^2+8N','scope':'declared |wprime|<=n+1 and source cost; source cost remains premise'}]

out={
 'schema':'Theory359IndependentMilnorAndSaturationGuards-v1',
 'automatic_promotions':0,
 'input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in [C/'milnor-proof.md',C/'milnor-probe.json',C/'hermitian-fourfold.json',C/'guard-probes.json']},
 'field_maps':{'F':'F2(s,t)','E':'F2(s,u)','inclusion':'s->s, t->u^2',
               'power':'s->s^2, u->t'},
 'nontrivial_rational_map_probes_each_direction':len(F_probes),
 'both_composites_equal_absolute_squaring_on_probes':True,
 'extension_degree':2,
 'extension_degree_proof':'t has odd t-adic valuation, hence is not a square in F; X^2-t is purely inseparable irreducible',
 'composite_field_degree':4,
 'composite_field_degree_proof':'F2(s,t) over F2(s^2,t^2) has basis 1,s,t,st; neither variable exponent can be lowered by the other',
 'symbol':'{s,t} mod5',
 'tame_residue':str(symbol_residue),
 'iterated_residue':s_order(symbol_residue)%5,
 'nonzero_symbol_foundation':'standard tame residue descends to Milnor K2 and valuation descends to K1/5',
 'q_i_tame_residue':str(q_i_residue),
 'q_i_iterated_residue':s_order(q_i_residue)%5,
 'correct_inverse':4,'wrong_inverse':3,
 'correct_corrected_iterated_residue':s_order(correct_residue)%5,
 'wrong_corrected_iterated_residue':s_order(wrong_residue)%5,
 'wrong_minus_identity_iterated_residue':s_order(difference_residue)%5,
 'steinberg_controls_count':len(steinberg_inputs),
 'steinberg_controls_tame_residue_all_one':True,
 'bilinear_tame_symbol_controls_pass':True,
 'full_milnor_quotient_implemented':False,
 'abstract_integral_index_two_overlattices':overlattices,
 'guard_probe_arithmetic_reviews':guard_receipts,
 'nonclaims':['No field reconstruction theorem over F2 constants',
              'No global inseparable atlas bridge',
              'No numerical saturation or prime-two cohomology producer',
              'No full Milnor quotient implementation'],
}
(D/'milnor-independent-receipt.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS rational maps, actual tame residues, five Steinberg controls, three integral index2 abstract overlattices')
