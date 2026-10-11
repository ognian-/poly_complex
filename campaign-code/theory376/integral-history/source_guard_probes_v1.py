"""Fresh exact bounded probes of the literal source-to-receiver guards."""
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent
rows=[]

# Signed LEFT exterior syzygies: f1=2x,f2=y, y f1+2x f2=0.
def wedge(a,b):
    if set(a)&set(b):return 0,()
    sign=(-1)**sum(i>j for i in a for j in b)
    return sign,tuple(sorted(a+b))
yx=wedge((1,),(0,));xy=wedge((0,),(1,))
assert 2*yx[0]+2*xy[0]==0
assert 2*yx[0]-2*xy[0]==-4
rows.append(dict(id='left-exterior-nonunit-syzygy',source_action=8,
    declared_ring='Exterior_Z(x,y), LEFT coefficients; source theorem remains field-scoped',
    f=['2x','y'],syzygy=['y','2x'],correct_image=0,wrong_sign_image='-4xy',
    division_control='(y/2,x) is not an integral coefficient vector',
    square_relations=['x*x=0','y*y=0'],native_receiver_map_supplied=False))

# Non-diagonal integral filling control, with actual half-unit correction.
d2=(2,4);d1=(-2,1)
assert sum(x*y for x,y in zip(d1,d2))==0
f=(Q(1,3),Q(1,3)); witness=(1,0);htilde=-Q(1,3)
corrected=tuple(f[i]+d1[i]*htilde for i in range(2))
assert corrected==witness
assert sum(d2[i]*f[i] for i in range(2))==sum(d2[i]*witness[i] for i in range(2))==2
error=max(abs(corrected[i]-f[i])for i in range(2));assert error==Q(2,3)<=1
rows.append(dict(id='nondiagonal-integral-half-unit-correction',source_action=19,
    d2=d2,d1=d1,f=list(map(str,f)),integral_filler=witness,g=(0,0),
    quotient_primitive=str(htilde),corrected=list(map(str,corrected)),
    lifting_volume_H1_real=0,boundary_norm=2,error=str(error),bound=1,
    hostile_f=['1/2','0'],hostile_integral_coboundary_value=1,
    hostile_no_integral_filler_reason='2a+4b is always even',
    scope='marked three-term free Z complex; not an original affine/native adapter'))

# Distinguished OLD candidate position, same clipped difference, same continuation.
def old_history(initial):
    O=0;I=initial;candidate={'old'};accepted=set();trace=[]
    for time,score in enumerate([3,3],1):
        if I>=O-4:candidate=candidate|{time}
        else:candidate=accepted|{time}
        I=max(O+score-4,I+score)
        if I>=O:accepted=set(candidate)
        O=max(O,I)
        trace.append(dict(O=O,I=I,candidate=sorted(map(str,candidate)),accepted=sorted(map(str,accepted))))
    return trace,'old'in accepted
a=old_history(-4);b=old_history(-5)
assert a[1] and not b[1]
assert [(r['O'],r['I'])for r in a[0]]==[(r['O'],r['I'])for r in b[0]]
rows.append(dict(id='old-position-tie-history-same-future-scores',source_action=16,
    initial_differences=[-4,-5],scores=[3,3],traces=[a[0],b[0]],old_accepted=[a[1],b[1]],
    conclusion='same subsequent numerical score pairs do not recover old-position acceptance'))

# The two-component endpoint control for the relative chain quotient.
rows.append(dict(id='two-endpoint-relative-component-control',source_action=15,
    carrier='([0,1],{0,1})',absolute_H1_rank=0,relative_H1_rank=1,
    absolute_boundary_column=[-1,1],relative_boundary_column=[],
    proof='C1=Z,C0=Z2,d1=(-1,1) injective; relative C0=0 so H1=Z',
    whole_box_attachment_map_supplied=False))

# Incoming homological d2: cokernel, with an explicit torsion survivor.
rows.append(dict(id='incoming-d2-quotient-six-control',source_action=20,
    incoming_matrix=[[6]],outgoing_matrix=[[0]],
    next_page_group='Z/6',kernel_of_incoming='0',
    proof='ker(outgoing)/im(incoming)=Z/6Z; ker(incoming) has different source and is zero',
    source_printed_kernel_correction_required=True,actual_integral_filtration_supplied=False))

# Actual stopped-source minimal valid m=2,v=2 word00 has s=4.
# P(0)=1, P(1)=empty is a declared finite tag system, not a universal machine.
def encode_word(w):return 2**len(w)+sum(d*2**i for i,d in enumerate(w))
s=encode_word([0,0]);v=2;n=s.bit_length()-1
production={0:[1],1:[]};d=s%2;q=s//(2**v)
F=q+2**(n-v)*(encode_word(production[d])-1)
assert (s,n,d,q,F)==(4,2,0,1,3)
rows.append(dict(id='minimal-tag-domain-and-marker-control',source_action=44,
    m=2,v=2,B=4,word=[0,0],s=s,N=s,
    quotient=q,length=n,residue=d,production_encoding=3,next_state=F,
    stopped_below_B=True,compiled_constant_1='log_4(4)=1',
    compiled_constant_minus1='log_4(log_256(4))=log_4(1/4)=-1',
    domain_guards=['N>1','all powers of positive N positive','quotient denominator4 nonzero',
                   'marker retains both initial zero digits','compiled term not evaluated after stop'],
    native_receiver_binding=False,universal_machine_claim=False))

# Source cylinder retains both constants in each simplicial degree.
cylinder=[]
for n in range(3):
    labels=[(0,)*cut+(1,)*(n+1-cut)for cut in range(n+2)]
    assert len(labels)==n+2 and (0,)*(n+1)in labels and (1,)*(n+1)in labels
    for x in labels:
        if n:
            for i in range(n+1):assert x[:i]+x[i+1:]in [(0,)*cut+(1,)*(n-cut)for cut in range(n+1)]
    cylinder.append(dict(degree=n,labels=labels))
rows.append(dict(id='endpoint-complete-cylinder-degrees012',source_action=32,
    degrees=cylinder,actual_resolution_or_continuous_matching_lift=False))

# Conditional averaging requires the fibre distribution.
mu=(Q(3,4),Q(1,4));kernels=((1,0),(0,1))
law=tuple(sum(mu[i]*kernels[i][j] for i in range(2))for j in range(2))
assert law==mu and law!=kernels[0] and law!=kernels[1]
rows.append(dict(id='actual-fibre-law-versus-representative',source_actions=[17,33],
    fine_states=['a','b'],equal_coarse_value=0,fine_next_coarse_kernels=kernels,
    conditional_fibre_weights=list(map(str,mu)),next_coarse_law=list(map(str,law)),
    lumpable=False,actual_graphical_or_recorder_fibre_supplied=False))

# Positive norm equality does not retain a prior density: same event comparison.
rows.append(dict(id='same-event-Jacobian-likelihood',source_action=22,
    map='x -> x^3 on [0,1]',jacobian='3x^2',event='[0,1/2]',
    cube_event_mass='1/2',geometric_event_mass='1/8',
    cube_conditional_mean='1/4',geometric_conditional_mean='3/8',
    proof='integrate1 and3x², then integrate x times each normalized density',
    actual_Fermat_geometric_adapter=False))

out=dict(schema='Theory376LiteralSourceExactGuardControls-v1',status='PASS',rows=rows,
         automatic_promotions=0,full_parents_closed=0,
         universal_source_theorem_imported=False)
p=OUT/'source-guard-probes-receipt-v1.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',families=len(rows),sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
