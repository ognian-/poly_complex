"""Actual marked ordinary cellular moment/poly comparison, not a Floer cast."""
from pathlib import Path
from itertools import combinations, permutations
from hashlib import sha256
from collections import defaultdict
import json, sys

R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'apoly'))
import theory348_integral as N

def sign(A,B): return (-1)**sum(a>b for a in A for b in B)
def order_sign(I): return (-1)**sum(I[a]>I[b] for a in range(len(I)) for b in range(a+1,len(I)))
def xi(I):
    return {a:1 for a in range(N.CELL_COUNTS[len(I)])
            if (lambda v,J:J==I and all(v[i]==2 for i in I))(*N.decode_cell(len(I),a))}
def cup(d,A,e,B):
    if d+e>3:return {}
    out={}
    for address in range(N.CELL_COUNTS[d+e]):
        v,J=N.decode_cell(d+e,address);total=0
        for I in combinations(J,d):
            K=tuple(j for j in J if j not in I)
            back=tuple((x+int(k in I))%3 for k,x in enumerate(v))
            total+=sign(I,K)*A.get(N.cell_address(v,I),0)*B.get(N.cell_address(back,K),0)
        if total:out[address]=total
    return out
def enc(chain): return [[a,int(c)]for a,c in sorted(chain.items())]
def scale(c,s):return {a:s*v for a,v in c.items()if s*v}
def guard(permutation,orientation,root,parameters):
    if type(permutation)is not list or len(permutation)!=4 or any(type(x)is not int for x in permutation)or set(permutation)!={0,1,2,3}:raise ValueError('literal four-axis permutation')
    if type(orientation)is not int or orientation not in(-1,1):raise ValueError('literal sphere orientation +/-1')
    N.root_guard(root)
    if type(parameters)is not list or[len(a)if type(a)is list else-1 for a in parameters]!=[3,5,83]:raise ValueError('full degreewise integer complement parameters 3,5,83')
    if any(type(a)is not int or abs(a).bit_length()>256 for row in parameters for a in row):raise ValueError('literal integer complement coefficient bound256, no bool/float')

def construct(permutation,orientation,root,parameters):
    guard(permutation,orientation,root,parameters)
    i,j,k,_=permutation
    chosen={0:(),1:(i,),2:tuple(sorted((j,k))),3:tuple(sorted((i,j,k)))}
    eps={0:1,1:1,2:orientation*order_sign((j,k)),3:orientation*order_sign((i,j,k))}
    cochains={d:scale(xi(chosen[d]),eps[d])for d in range(4)}
    bases={d:{I:N.coordinate_inclusion(d,{I:1},N.RETAINED)for I in N.AXIS_SETS[d]}for d in range(3)}
    bases[3]=N.top_basis(root)
    labels={d:list(bases[d])for d in range(4)}
    selected_label={d:chosen[d]for d in range(3)};selected_label[3]=('torus',chosen[3])
    lost={d:[label for label in labels[d]if label!=selected_label[d]]for d in range(1,4)}
    assert[len(lost[d])for d in range(1,4)]==[3,5,83]
    # These actual cycles represent j_* q^! for the oriented T3 span.
    section={d:scale(bases[d][selected_label[d]],eps[d])for d in range(4)}
    checks=0
    for d in range(1,4):
        for a in range(N.CELL_COUNTS[d]):
            assert N.evaluate(cochains[d-1],N.boundary(d,{a:1}))==0
            checks+=1
    for d in range(4):
        assert not N.boundary(d,section[d])
        assert N.evaluate(cochains[d],section[d])==1
        for label,c in bases[d].items():
            assert N.evaluate(cochains[d],c)==(eps[d]if label==selected_label[d]else 0)
            checks+=1
    # Minimal S1xS2 CW carrier has 1,a,b,ab, all boundaries zero.
    for d in range(4):
        for e in range(4-d):
            if d==0 or e==0:expected=cochains[d+e]
            elif {d,e}=={1,2}:expected=cochains[3]
            else:expected={}
            assert cup(d,cochains[d],e,cochains[e])==expected
            checks+=1
    # A cohomological module retraction has the displayed affine fibre.
    retractions={}
    for d in range(1,4):
        coeff={label:a for label,a in zip(lost[d],parameters[d-1])}
        coeff[selected_label[d]]=eps[d]
        retractions[d]=[[label,int(coeff.get(label,0))]for label in labels[d]]
    defect=dict(source_factors=[(j,),(k,)],source_product=chosen[2],
                retracted_product_coefficient=orientation,
                product_of_retracted_degree1_classes=0,
                nonzero_for_every_complement_choice=True)
    return dict(schema='Theory367MarkedMomentPolyConstruction-v1',input=dict(permutation=permutation,orientation=orientation,omitted_ambient_root=root,complement_parameters=parameters),
        source_receiver='Actual 81/324/486/324 cubical X3=T4^(3); no original C4',
        target_receiver='Oriented S1xS2 CW carrier, 1/1/1/1 cells and zero cellular boundaries',
        coefficient='Z',source_cell_counts=list(N.CELL_COUNTS[:4]),target_cell_counts=[1]*4,
        chain_map_rows={d:enc(cochains[d])for d in range(4)},cochain_pullback_rows={d:enc(cochains[d])for d in range(4)},
        primitive_marked_homology_section={d:enc(section[d])for d in range(4)},
        section_variance='j_* q^! from actual oriented T3 span; not a continuous inverse and not a ring section',
        lost_homology_basis={d:[dict(label=label,native_cycle=enc(bases[d][label]))for label in lost[d]]for d in range(1,4)},
        lost_ranks=[3,5,83],cohomology_pullback_injective=True,cohomology_cokernel_ranks=[3,5,83],
        all_complement_fibres='Hom_Z(Z3,Z) x Hom_Z(Z5,Z) x Hom_Z(Z83,Z); complements are graphs k-g*A(k), homological sections are dual choices',
        chosen_cohomological_retractions=retractions,universal_multiplication_defect=defect,
        chain_and_cup_exact_checks=checks,original_C4_added=0,automatic_promotions=0,
        nonclaims=['No Floer/quantum product, continuous inverse, arbitrary original recorder adapter or benchmark discharge.','Ambient d4 names actual retained cycles only; it is never added as an original differential.'])

def main():
    O=Path(__file__).resolve().parent
    standard=construct([0,1,2,3],1,79,[[0]*3,[0]*5,[0]*83])
    basis=N.top_basis(79);duals=N.top_dual(79)
    pairings=0
    for a,c in basis.items():
        for b,f in duals.items():assert N.evaluate(f,c)==int(a==b);pairings+=1
    families=[];spans={1:set(),2:set(),3:set()}
    for perm in permutations(range(4)):
        for eps in(-1,1):
            params=[[(-1)**t*(t%5)for t in range(n)]for n in(3,5,83)]
            x=construct(list(perm),eps,79,params)
            for d in range(1,4):spans[d].add(tuple(sorted(perm[:1]if d==1 else perm[1:3]if d==2 else perm[:3])))
            families.append(dict(permutation=list(perm),orientation=eps,checks=x['chain_and_cup_exact_checks']))
    assert[len(spans[d])for d in(1,2,3)]==[4,6,4]
    rejects=[]
    hostile=[([0,0,2,3],1,79,[[0]*3,[0]*5,[0]*83]),([0,1,2,3],True,79,[[0]*3,[0]*5,[0]*83]),([0,1,2,3],1,81,[[0]*3,[0]*5,[0]*83]),([0,1,2,3],1,79,[[0]*3,[0]*5,[0]*82]),([0,1,2,3],1,79,[[0]*3,[0]*5,[True]*83])]
    for args in hostile:
        try:construct(*args)
        except ValueError as e:rejects.append(str(e))
        else:raise AssertionError('hostile admitted')
    packet=dict(schema='Theory367MomentPolyExactControls-v1',status='PASS',literal_standard_map=standard,
        families=families,coordinate_family_span_ranks=[4,6,4],ambient_lost_rank=80,
        necessary_top_basis_input_pairings=pairings,hostile_guard_rejections=rejects,
        mathematical_authority='Finite addressed chain/cup/splitting checks; universal topology/choice statements have a separate written proof.',automatic_promotions=0)
    for name,data in [('moment-poly-matrices-v1.json',standard),('moment-poly-exact-controls-v1.json',packet)]:
        p=O/name;assert not p.exists();p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    print('PASS actual moment/poly48families native maps/cups; full lost3/5/83 and ambient80; primitive top7056pairings; five hostile guards',flush=True)

if __name__=='__main__':main()
