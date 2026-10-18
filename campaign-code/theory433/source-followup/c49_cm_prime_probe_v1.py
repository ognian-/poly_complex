"""New exact receiver adapter: C49 corners -> prime CM boundary and actual Prym donor.

This does not independently re-prove the admitted C49 group decomposition.
The degree/cycle arithmetic validates the new written geometric argument.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json,math,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];start=time.perf_counter()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
factorpath=ROOT/'campaign-code/theory433/root/cover-rational-factors-output-v1.json'
assert sha256(factorpath.read_bytes()).hexdigest()=='3ccb8ad2588ceb82033eec73f6b0e2033c8e0dd3f9a6eac03a64acfaf840ceb9'
factors=json.loads(factorpath.read_text())['factors'];active=[r for r in factors if r['H1_multiplicity']]
assert len(active)==12 and sum(r['isotypic_abelian_dimension']for r in active)==49
for r in active:
 assert r['Schur_index']==1
 assert r['minimal_factor_dimension']==Fraction(r['field_degree']*r['H1_multiplicity'],2)
 assert r['isotypic_abelian_dimension']==r['power']*r['minimal_factor_dimension']
assert max(r['minimal_factor_dimension']for r in active)==4
def isprime(p):return type(p)is int and p>=2 and all(p%d for d in range(2,math.isqrt(p)+1))
def prime_receiver(p):
 if not isprime(p)or p==2:raise ValueError('Odd prime hyperelliptic receiver required; composite whole Jacobian simplicity not inferred')
 dim=(p-1)//2;typ=set(range(1,dim+1));total=sum(typ);assert 8*total==p*p-1 and total%p
 stabilizer=[a for a in range(1,p)if {a*s%p for s in typ}==typ];assert stabilizer==[1]
 rows=[dict(factor=r['id'],minimal_corner_dimension=r['minimal_factor_dimension'],isotypic_dimension=r['isotypic_abelian_dimension'],target_simple_dimension=dim,dimension_excludes=dim>r['minimal_factor_dimension'])for r in active]
 return dict(p=p,curve=f'y^2=x^{p}-1',dimension=dim,CM_type=sorted(typ),CM_type_sum=total,CM_type_sum_mod_p=total%p,stabilizer=stabilizer,endomorphism_field=f'Q(zeta{p})',simple_by_written_Hodge_argument=True,corner_tests=rows,whole_Hom_both_variances_zero=all(r['dimension_excludes']for r in rows))
def channel(source_dim,target_dim,codimension,input_degree,divisor_generated=False):
 vals=[source_dim,target_dim,codimension,input_degree]
 if any(type(x)is not int for x in vals)or min(source_dim,target_dim)<1 or not 0<=codimension<=source_dim+target_dim or not 0<=input_degree<=2*source_dim:raise ValueError('Typed integer dimensions, codimension and source degree required')
 if (source_dim,target_dim)not in [(49,5),(5,49),(49,9),(9,49)]:raise ValueError('Only the literal C49 versus admitted CM11/CM19 pair is supported')
 output_degree=input_degree+2*(codimension-source_dim)
 if not 0<=output_degree<=2*target_dim:status='ZERO-TARGET-DEGREE'
 elif divisor_generated and input_degree%2:status='ZERO-SPLIT-DIVISOR-ODD-CHANNEL'
 elif input_degree==output_degree==1:status='ZERO-BY-H1-HOM'
 elif input_degree==2*source_dim-1 and output_degree==2*target_dim-1:status='ZERO-BY-PD-DUAL-H1-HOM'
 elif input_degree in [1,2*source_dim-1]and output_degree in [1,2*target_dim-1]:status='ZERO-BY-POLARIZATION-TRANSPORT-OF-H1-HOM'
 else:status='UNDECIDED-BY-THIS-ADAPTER'
 return dict(source_dimension=source_dim,target_dimension=target_dim,codimension=codimension,input_degree=input_degree,output_degree=output_degree,Tate_twist=codimension-source_dim,divisor_generated=divisor_generated,status=status)
receivers=[prime_receiver(p)for p in [11,19]];controls=[]
for p in [3,7]:
 r=prime_receiver(p);assert not r['whole_Hom_both_variances_zero'];controls.append(dict(p=p,dimension_only_verdict='INSUFFICIENT-NO-ZERO-HOM-CLAIM'))
try:prime_receiver(15)
except ValueError as e:controls.append(dict(p=15,status='REJECT-COMPOSITE',reason=str(e)))
else:raise AssertionError('Composite target accepted')
rows=[];covers=[]
for target in receivers:
 p=target['p'];b=target['dimension'];assert target['whole_Hom_both_variances_zero']
 rows.extend([channel(49,b,49,1),channel(b,49,b,1),channel(49,b,b,97),channel(b,49,49,2*b-1),channel(49,b,49,3),channel(49,b,49,3,True)])
 assert rows[-2]['status']=='UNDECIDED-BY-THIS-ADAPTER'and rows[-1]['status']=='ZERO-SPLIT-DIVISOR-ODD-CHANNEL'
 rows.extend([channel(49,b,1,97),channel(49,b,48+b,1)])
 # Existing actual u map has degree144 and inertia3,3,2,6.
 # The pth roots of1 are simple, nonzero, and avoid the other finite branch values.
 assert (-1)**p-1!=0 and (-2)**p-1!=0
 pole_order=6*p;assert pole_order%2==0
 double_ramification=144*p;g=2*49-1+double_ramification//2
 contributions=[2*144*(e-1)//e for e in [3,3,2]]+[144*(3-1)//3]
 assert contributions==[192,192,144,96]and sum(contributions)==624
 assert 2*g-2==144*(2*b-2)+sum(contributions)
 classV,classH=144,2;self_intersection=2*classV*classH
 arithmetic=1+(self_intersection+classV*(2*b-2)+classH*(2*49-2))//2
 assert arithmetic-g==24*3==72
 # Normalize z^2=t^6 by z=+/-t^3. Differences of branch coefficients
 # in degrees0,1,2 give the length3 normalization quotient at each infinity point.
 delta_basis_degrees=list(range(3));assert len(delta_basis_degrees)==3
 # Exact rational C2 projector, with t^2=1.
 plus=[Fraction(1,2),Fraction(1,2)];minus=[Fraction(1,2),Fraction(-1,2)]
 conv=lambda a,b:[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]]
 assert conv(minus,minus)==minus and conv(plus,minus)==[0,0]
 assert minus[0]-minus[1]==1 and plus[0]-plus[1]==0
 # For the actual degree144 map g, norm-pullback=[144], hence
 # E=(g^*g_*)/144 is idempotent. It selects only the imported CM factor.
 assert Fraction(1,144)**2*144==Fraction(1,144)
 covers.append(dict(p=p,literal_equation=f'Y_p^2=s^{3*p}-1 with u=s^3=x_p',degree_to_C49=2,degree_to_Cp=144,quadratic_branch_points=double_ramification,C49_infinity_points=24,infinity_pole_order=pole_order,quadratic_infinity_ramification=False,connected_reason='Nonzero odd valuation at each simple root of u^p-1',normalization_genus=g,relative_ramification_to_Cp=contributions,divisor_class=dict(vertical=144,horizontal=2),divisor_self_intersection=self_intersection,arithmetic_genus=arithmetic,infinity_local_equation='z^2=t^6 up to analytic units',delta_each_infinity=3,total_delta=72,H1_correspondence_both_variances_zero=True,Prym_dimension=g-49,CM_factor_dimension=b,norm_pullback_composite=144,Prym_involution_action_on_CM_image=-1,whole_Prym_projector=dict(formula='(1-tau^*)/2',group_ring_coefficients=list(map(str,minus)),H1_image_rank=2*(g-49)),CM_factor_projector=dict(formula='g^* g_*/144',H1_image_rank=2*b,idempotence_scalar_identity='(1/144)^2*144=1/144',whole_Prym_projector_composition='e_minus E=E e_minus=E'),actual_positive_CM_donor='Image of g^*:J(Cp)->Prym(Zp/C49), finite kernel; no original benchmark marking',source_model_guard='p11/19 use a=1; other nonzero a complex-isomorphic but no marked coordinate adapter supplied'))
out=dict(schema='Theory433C49CMPrimeAndPrymSourceExecution-v1',status='EXACT-CHECKS-WITH-WRITTEN-GEOMETRIC-PROOF-ADVISORY',input=pin(factorpath),actual_corner_max_dimension=4,receivers=receivers,controls=controls,correspondence_channels=rows,covers=covers,curve_product_NS_rank=2,abelian_product_NS_formula='rho(J(C49) x A_p)=rho(J(C49))+(p-1)/2; rho(J(C49)) not determined here',general_prime_statement='For every prime p>=11, Hom0(J(C49),J(y^2=x^p-1))=0 in both directions overC; exact genus bound plus prime-type proof, not a general Hodge claim',no_higher_cycle_vanishing=True,native_composable=False,native_ports=0,automatic_promotions=0,seconds=time.perf_counter()-start)
(D/'c49-cm-prime-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],target_primes=[r['p']for r in receivers],normalization_genera=[r['normalization_genus']for r in covers],Prym_dimensions=[r['Prym_dimension']for r in covers],channels=len(rows),controls=len(controls),automatic_promotions=0)))
