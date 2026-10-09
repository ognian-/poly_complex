"""Independent complete positive wire results; no author or native receiver imports."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def wire(x): return json.loads(json.dumps(x,sort_keys=True))
def order_sign(x): return (-1)**sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def moment_result(permutation,orientation,root,parameters):
    vertices=list(product(range(3),repeat=4)); axes=[list(combinations(range(4),d)) for d in range(5)]
    def address(v,a): return vertices.index(tuple(v))*len(axes[len(a)])+axes[len(a)].index(tuple(a))
    def inclusion(a):
        return [[address(tuple(v.get(i,0) for i in range(4)),a),1]
                for positions in product(range(3),repeat=len(a)) for v in [dict(zip(a,positions))]]
    def sphere(v):
        terms={}
        for k,axis in enumerate(range(4)):
            a=tuple(i for i in range(4) if i!=axis)
            shifted=tuple((z+int(i==axis))%3 for i,z in enumerate(vertices[v]))
            for origin,sign in ((shifted,(-1)**k),(vertices[v],-(-1)**k)):
                slot=address(origin,a);terms[slot]=terms.get(slot,0)+sign
        return [[a,c] for a,c in sorted(terms.items()) if c]
    i,j,k,_=permutation
    chosen={0:(),1:(i,),2:tuple(sorted((j,k))),3:tuple(sorted((i,j,k)))}
    signs={0:1,1:1,2:orientation*order_sign((j,k)),3:orientation*order_sign((i,j,k))}
    cochains={d:[[address(v,chosen[d]),signs[d]] for v in vertices if all(v[t]==2 for t in chosen[d])]
              for d in range(4)}
    bases={d:[(a,sorted(inclusion(a))) for a in axes[d]] for d in range(3)}
    bases[3]=[(('boundary',v),sphere(v)) for v in range(81) if v!=root]+[(('torus',a),sorted(inclusion(a))) for a in axes[3]]
    selected={d:chosen[d] for d in range(3)};selected[3]=('torus',chosen[3])
    lost={d:[(label,chain) for label,chain in bases[d] if label!=selected[d]] for d in range(1,4)}
    section={d:[[a,signs[d]*c] for label,chain in bases[d] if label==selected[d] for a,c in chain] for d in range(4)}
    retractions={}
    for d in range(1,4):
        values={label:c for (label,_),c in zip(lost[d],parameters[d-1])};values[selected[d]]=signs[d]
        retractions[d]=[[label,values.get(label,0)] for label,_ in bases[d]]
    return wire(dict(schema='Theory367MarkedMomentPolyConstruction-v1',
        input=dict(permutation=permutation,orientation=orientation,omitted_ambient_root=root,complement_parameters=parameters),
        source_receiver='Actual 81/324/486/324 cubical X3=T4^(3); no original C4',
        target_receiver='Oriented S1xS2 CW carrier, 1/1/1/1 cells and zero cellular boundaries',
        coefficient='Z',source_cell_counts=[81,324,486,324],target_cell_counts=[1]*4,
        chain_map_rows=cochains,cochain_pullback_rows=cochains,primitive_marked_homology_section=section,
        section_variance='j_* q^! from actual oriented T3 span; not a continuous inverse and not a ring section',
        lost_homology_basis={d:[dict(label=label,native_cycle=chain) for label,chain in lost[d]] for d in range(1,4)},
        lost_ranks=[3,5,83],cohomology_pullback_injective=True,cohomology_cokernel_ranks=[3,5,83],
        all_complement_fibres='Hom_Z(Z3,Z) x Hom_Z(Z5,Z) x Hom_Z(Z83,Z); complements are graphs k-g*A(k), homological sections are dual choices',
        chosen_cohomological_retractions=retractions,
        universal_multiplication_defect=dict(source_factors=[(j,),(k,)],source_product=chosen[2],
            retracted_product_coefficient=orientation,product_of_retracted_degree1_classes=0,nonzero_for_every_complement_choice=True),
        chain_and_cup_exact_checks=324+486+324+1+4+6+84+10,original_C4_added=0,automatic_promotions=0,
        nonclaims=['No Floer/quantum product, continuous inverse, arbitrary original recorder adapter or benchmark discharge.',
                  'Ambient d4 names actual retained cycles only; it is never added as an original differential.']))


def nygaard_result(p,d,r,s,torsion_exponent=None):
    rows=[]
    for i in range(d+1):
        a=s*max(r-i,0);m=p**a
        row=dict(internal_degree=i,external_degree=i,total_degree=2*i,cone_degrees=[2*i-1,2*i],
            differential=m,valuation=a,scalar_twist='sigma_*^s below r',raynaud_F='sigma',raynaud_V='p sigma^-1',crystalline_F='p^i sigma')
        if torsion_exponent is None:row.update(kernel_order=1,cokernel_order=m,cokernel_length=a)
        else:
            modulus=p**torsion_exponent;kernel=sum((m*x)%modulus==0 for x in range(modulus))
            image=len({(m*x)%modulus for x in range(modulus)})
            assert kernel==gcd(m,modulus)
            row.update(sector_modulus=modulus,kernel_order=kernel,cokernel_order=modulus//image,
                kernel_length=min(a,torsion_exponent),cokernel_length=min(a,torsion_exponent),kernel_generator=modulus//kernel)
        rows.append(row)
    return dict(schema='Theory367FiniteProjectiveRaynaudCones-v1',input=dict(p=p,d=d,r=r,s=s,torsion_exponent=torsion_exponent),rows=rows,
        authority='Exact finite integer/cone arithmetic; actual geometry requires separately supplied reviewed antecedents.',automatic_promotions=0)


def clock_result(operation,r,branch=None,weight_min=None,weight_max=None):
    r=Q(r);c2=3*r*r/(1-3*r)**2;D=1+c2/2
    if operation=='normal_order_bound':
        lo,hi=Q(weight_min),Q(weight_max);factor=3 if branch=='anchored' else 1
        M=factor*Q(964,961)*D*Q(11,7)**3*hi/lo
        return dict(input_r=str(r),branch=branch,branch_factor=factor,cube_J_upper='964/961',original_graph_mu_upper=str(D),
            pi_upper='22/7',square_three_phase_upper='(11/7)^3',selection_min=str(lo),selection_max=str(hi),order_M=str(M),
            reference='original weighted graph canonical crossed trace tau=omega composed E',fixed_algebra='C[C3^4], all81 displacement coefficients retained',
            ancilla='Any separately supplied normal state eta; output omega tensor eta',analytic_state_existence_proof_separate=True,automatic_promotions=0)
    if operation=='invariant_ceiling':
        delta=r*r/((1+3*r)**2*(1+c2));mean2=c2*c2/4;ceiling=9*(1-delta)/(1-mean2)
        return dict(r=str(r),C_squared=str(c2),D=str(D),delta_r=str(delta),weighted_mean_square_upper=str(mean2),
            lambda_inv_lower=str(9/(D*(1+c2))),lambda_inv_trial_upper=str(ceiling),old_upper=str(9*D),
            strict_below_flat_9=delta>mean2,improves_old_upper=ceiling<9*D,
            trial='e^(6pi i theta1) minus its ORIGINAL weighted mean',eigenpair_claim=False,entropy_optimality_claim=False,automatic_promotions=0)
    a=1-r*r/((1+3*r)**2+3*r*r);b=1-r*r/((1-r)**2+3*r*r)
    return dict(r=str(r),same_scalar_coordinate='cos(2pi theta1)=1 at both points',point_A=['0','0','0'],point_B=['0','1/6','1/6'],
        positive_geometric_generator_A=str(a),positive_geometric_generator_B=str(b),difference=str(a-b),
        autonomous_scalar_heat_rejected=True,fullmetric_tensors_retained=True,automatic_promotions=0)


def reachability_result():
    # Work input[1]. Enumerated original microsteps: work, mark, scan, scan,
    # append, return, return, return, erase; Rh at absolute head-1 after9.
    def tail(prefix,last): return sum(Q(d,49**(i+1)) for i,d in enumerate(prefix))+Q(last,48*49**len(prefix))
    initial=[str(Q(1,8)+tail([],4)/72),str(Q(1,4)+tail([28,4],1)/72),'1/4']
    final=[str(Q(3,4)+tail([],4)/72),str(Q(1,4)+tail([4,4,4,10],1)/72),'1/4']
    return dict(status='certified-reachable',work_steps=1,microsteps=9,max_microstep_theorem_bound=9,
        initial_point=initial,final_point=final,head=-1,control='Rh',ordered_history=['i1'],
        replay=[dict(instruction='i1',old_head=0,new_head=-1,microsteps=9,all_complete_affine_squares=True)],
        absolute_tape_not_translation_quotiented=True,finite_support_interval=[-1,2],
        initial_work_cells=[[-1,0],[0,1],[1,0],[2,0]],initial_left_work_tail=0,initial_right_work_tail=0)


def build():
    parameters=[[0]*3,[0]*5,[0]*83]
    families=[('moment', 'marked-moment-poly-cellular-construction','MarkedMomentPolyInput367','MarkedMomentPolyConstruction367',
        dict(permutation=[0,1,2,3],orientation=1,root=79,parameters=parameters,source_card_cast=False),moment_result([0,1,2,3],1,79,parameters)),
        ('nygaard','finite-projective-nygaard-cones','FiniteProjectiveNygaardInput367','FiniteProjectiveNygaardCones367',
         dict(p=2,d=1,r=3,s=2,source_card_cast=False),nygaard_result(2,1,3,2)),
        ('nygaard-torsion','finite-projective-nygaard-cones','FiniteProjectiveNygaardInput367','FiniteProjectiveNygaardCones367',
         dict(p=2,d=0,r=2,s=1,torsion_exponent=3,source_card_cast=False),nygaard_result(2,0,2,1,3))]
    nonzero=[[(-1)**i*(i%5+1) for i in range(n)] for n in (3,5,83)]
    families.append(('moment-nonzero-oriented','marked-moment-poly-cellular-construction','MarkedMomentPolyInput367','MarkedMomentPolyConstruction367',
        dict(permutation=[3,2,1,0],orientation=-1,root=0,parameters=nonzero,source_card_cast=False),
        moment_result([3,2,1,0],-1,0,nonzero)))
    for operation in ('normal_order_bound','invariant_ceiling','cosine_nonlumpability'):
        branches=('anchored','uniform') if operation=='normal_order_bound' else (None,)
        for branch in branches:
            packet=dict(operation=operation,r='1/8',source_card_cast=False)
            if branch:packet.update(branch=branch,branch_producer='supplied-'+branch+'-normal-state',weight_min='1',weight_max='1',selection_scope='global-positive-weight-bounds')
            families.append(('clock-'+operation+('-'+branch if branch else ''),'original-weighted-angular-exact-arithmetic',
                'OriginalWeightedAngularExactInput367','OriginalWeightedAngularExact367',packet,clock_result(operation,'1/8',branch,'1','1')))
    # r1/4 is valid for normal-order/cosine but invalid for the trial variance.
    for operation in ('normal_order_bound','cosine_nonlumpability'):
        packet=dict(operation=operation,r='1/4',source_card_cast=False)
        if operation=='normal_order_bound':packet.update(branch='anchored',branch_producer='supplied-anchored-normal-state',
            weight_min='1',weight_max='1',selection_scope='global-positive-weight-bounds')
        families.append(('clock-high-r-'+operation,'original-weighted-angular-exact-arithmetic','OriginalWeightedAngularExactInput367',
            'OriginalWeightedAngularExact367',packet,clock_result(operation,'1/4','anchored','1','1')))
    result=reachability_result()
    families.append(('reachability','initialized-ready-history-reachability','InitializedReadyHistoryInput367','InitializedReadyHistoryReachability367',
        dict(point=result['final_point'],expected_initial=result['initial_point'],source_card_cast=False,
             budgets=dict(rational_bits=8192,prefix_cells=1024,work_steps=256,microsteps=140000)),result))
    for name,rule,ins,out,packet,result in families:
        object_id='input_t367_'+name.replace('-','_')
        given=[dict(id=object_id,type=ins,value=dict(input_sort=ins,packet=packet,expected_goal=result))]
        request=dict(interface=rule,inputs=[object_id])
        # Independent fixed AST shape and literal rule/object names; never envelope-derived.
        goal=dict(output_type=out,alternatives=[dict(rule=rule,inputs=[dict(object=object_id)])],
                  accepted_statuses=['constructed','obstructed'],label=rule)
        for suffix,data in (('inputs',given),('request',request),('independent-result',result),('live-goal',goal)):
            (HERE/'examples'/('t367-'+name+'-'+suffix+'.json')).write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    return [name for name,*_ in families]


if __name__=='__main__': print(json.dumps(dict(fixtures=build(),automatic_promotions=0,authority='independently reconstructed finite wire fixtures')))
