"""Advisory exact two-star flow and actual nonabelian D8 filtration/cover.

No atlas mutations, no automatic promotion. Literal chosen operands are kept.
Numerical proposals occur only in frozen discovery; these receivers check exact
rational certificates. The original native retained C4 remains absent.
"""
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
from collections import deque
import hashlib
import json
import theory359_work2 as w
import theory348_integral as n
import theory349_integral as p

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'campaign-code/theory360/group-higher'
CERT=OUT/'two-star-unit-certificates.json'
ROOTS=(0,1)
BAD=(0,8)


def stars():
    b0,b1=map(w.star,ROOTS)
    common=set(b0)&set(b1)
    if common!={4} or b0[4]!=-b1[4]: raise ArithmeticError('actual shared face')
    return b0,b1,tuple(sorted(set(b0)-common)),tuple(sorted(set(b1)-common))


@lru_cache(None)
def two_star_certificates():
    b0,b1,a0,a1=stars(); cut=n.add((b0,1),(b1,1)); result={}
    if n.boundary(3,cut) or sum(map(abs,cut.values()))!=14:
        raise ArithmeticError('closed actual fourteen-face cut')
    for row in json.loads(CERT.read_text()):
        edges=tuple(row['edges'])
        if edges in result or edges not in [(i,j) for i in a0 for j in a1]:
            raise ValueError('literal pair certificate coverage')
        f=w.decode_derived(3,row['f']);g=w.decode_derived(3,row['g']);h=w.decode_derived(2,row['h'])
        want={edges[0]:b0[edges[0]],edges[1]:b1[edges[1]]}
        bound=Q(1,4) if edges==BAD else Q(1,7)
        if f!=want or n.inf_norm(g)!=bound or p.periods(f)!=p.periods(g):
            raise ArithmeticError('all85 exact pair periods and norm')
        if p.arithmetic_delta(2,h)!=n.add((g,1),(f,-1)):
            raise ArithmeticError('all324 exact pair primitive equations')
        if edges!=BAD and any(g.get(a,0)!=Q(c,7) for a,c in cut.items()):
            raise ArithmeticError('actual cut saturation')
        result[edges]=(g,h)
    if len(result)!=49: raise ValueError('complete49 pair certificate inventory')
    return result


def avoiding_coupling(left,right):
    """Exact transport around the single forbidden native common-sink pair."""
    aa=dict(left);bb=dict(right);out=[]
    for i in [BAD[0]]+[a for a in sorted(aa) if a!=BAD[0]]:
        for j in sorted(bb):
            if (i,j)==BAD:continue
            value=min(aa[i],bb[j])
            if value:
                out.append((i,j,value));aa[i]-=value;bb[j]-=value
    if any(aa.values()) or any(bb.values()):raise ArithmeticError('forbidden-pair Hall guard violated')
    return out


def two_star_packet(left=None,right=None,dense=True,orientation=1):
    b0,b1,a0,a1=stars()
    if left is None:left={a:Q(i+1,140) for i,a in enumerate(a0)}
    if right is None:right={a:Q(7-i,140) for i,a in enumerate(a1)}
    # T=1/5 on each star, actual14 independent outer-edge operands.
    h0={a:Q((a*11)%29-14,53) for a in range(486) if (a*11)%29!=14} if dense else {}
    j0={a:(a*7)%13-6 for a in range(324) if (a*7)%13!=6} if dense else {}
    base=n.add(({a:orientation*b0[a]*v for a,v in left.items()},1),({a:orientation*b1[a]*v for a,v in right.items()},1))
    f=n.add((base,1),(p.arithmetic_delta(2,h0),1),(j0,1))
    return {'schema':'Theory360NativeTwoStarInput-v1','roots':list(ROOTS),'orientation':orientation,
            'left_amplitudes':w.old_flow.encode(left),'right_amplitudes':w.old_flow.encode(right),
            'input_cochain':w.old_flow.encode(f),'given_primitive':w.old_flow.encode(h0),
            'given_integer_cochain':w.old_flow.encode(j0),'automatic_promotions':0}


def receive_two_star(packet):
    fields={'schema','roots','orientation','left_amplitudes','right_amplitudes','input_cochain','given_primitive','given_integer_cochain','automatic_promotions'}
    if type(packet)is not dict or set(packet)!=fields:raise ValueError('literal two-star fields')
    if packet['schema']!='Theory360NativeTwoStarInput-v1' or packet['roots']!=list(ROOTS) or any(type(v)is not int for v in packet['roots']):raise ValueError('literal chosen adjacent roots0,1')
    if type(packet['automatic_promotions'])is not int or packet['automatic_promotions']!=0:raise ValueError('automatic promotions forbidden')
    orientation=packet['orientation']
    if type(orientation)is not int or orientation not in (-1,1):raise ValueError('literal common orientation')
    b0,b1,a0,a1=stars();left=w.old_flow.decode(3,packet['left_amplitudes']);right=w.old_flow.decode(3,packet['right_amplitudes'])
    if set(left)!=set(a0) or set(right)!=set(a1) or any(t<=0 for t in list(left.values())+list(right.values())):raise ValueError('all14 literal positive outer-face amplitudes')
    total=sum(left.values(),Q(0))
    if sum(right.values(),Q(0))!=total or not 0<total<=Q(1,4):raise ValueError('balanced totals0<T<=1/4')
    if left[BAD[0]]+right[BAD[1]]>total:raise ValueError('native common-sink Hall guard')
    f=w.old_flow.decode(3,packet['input_cochain']);h0=w.old_flow.decode(2,packet['given_primitive']);j0=w.old_flow.decode(3,packet['given_integer_cochain'],integral=True)
    base=n.add(({a:orientation*b0[a]*t for a,t in left.items()},1),({a:orientation*b1[a]*t for a,t in right.items()},1))
    if f!=n.add((base,1),(p.arithmetic_delta(2,h0),1),(j0,1)):raise ValueError('full literal two-star input identity')
    pairs=avoiding_coupling(left,right);certs=two_star_certificates()
    g=n.add(*[(certs[(i,j)][0],orientation*t) for i,j,t in pairs])
    h=n.add(*[(certs[(i,j)][1],orientation*t) for i,j,t in pairs],(h0,-1));integer={a:-v for a,v in j0.items()}
    if g!=n.add((f,1),(p.arithmetic_delta(2,h),1),(integer,1)):raise ArithmeticError('all324 correction equations')
    before,after=p.periods(f),p.periods(g)
    if any((after[k]-v).denominator!=1 for k,v in before.items()):raise ArithmeticError('all85 periods retained')
    cut=n.add((b0,orientation),(b1,orientation));value=n.evaluate(f,cut)
    if abs(p.centered(value))!=2*total or n.inf_norm(g)!=total/7:raise ArithmeticError('global modular cut lower attained')
    # One chargeT plus the12 separate leaves recover13 free phase coordinates.
    recovered=[]
    for source,amps in zip(ROOTS,(left,right)):
        if p.centered(before[('attachment',source)])!=orientation*total:raise ArithmeticError('actual source charge')
        for a,t in amps.items():
            leaf=w.opposite_ambient_address(source,a)
            if a not in BAD:
                if p.centered(before[('attachment',leaf)])!=-orientation*t:raise ArithmeticError('independent leaf phase recovery')
                recovered.append({'face':a,'leaf':leaf,'amplitude':str(t)})
    return {'schema':'Theory360NativeTwoStarConstruction-v1','automatic_promotions':0,'roots':list(ROOTS),'orientation':orientation,
            'left_amplitudes':packet['left_amplitudes'],'right_amplitudes':packet['right_amplitudes'],
            'input_cochain':w.old_flow.encode(f),'output_cochain':w.old_flow.encode(g),'coboundary_primitive':w.old_flow.encode(h),'integral_correction':w.old_flow.encode(integer),
            'coupling':[[i,j,str(t)] for i,j,t in pairs],'total_per_star':str(total),'cut_phase':str(2*total),
            'exact_global_modular_optimum':str(total/7),'lower_cycle':w.old_flow.encode(cut),'input_cycle_period':str(value),
            'independent_phase_parameter_rank':13,'twelve_recovered_leaf_phases':recovered,
            'all85periods_retained':True,'all324literal_equations':True,'retained_four_cells':0,
            'arbitrary_rank84_optimum_supplied':False,'canonical_choice':False}

D8=tuple((a,b) for b in range(2) for a in range(4))
D8_E=(0,0);D8_R=(1,0);D8_S=(0,1)

def d8_mul(x,y):
    a,b=x;c,d=y
    return((a+(-1)**b*c)%4,(b+d)%2)

def d8_inv(x):
    return next(y for y in D8 if d8_mul(x,y)==D8_E and d8_mul(y,x)==D8_E)

def d8_word(word):
    value=D8_E
    for letter in word:
        if type(letter)is not int or not 1<=abs(letter)<=14:raise ValueError('actual based free-generator letter1..14')
        element=D8_R if abs(letter)==1 else D8_S if abs(letter)==2 else D8_E
        value=d8_mul(value,element if letter>0 else d8_inv(element))
    return value

def ring_product(x,y):
    result=[0]*8
    for i,a in enumerate(x):
        if type(a) not in (int,Q):a=int(a)
        for j,b in enumerate(y):
            if type(b) not in (int,Q):b=int(b)
            result[D8.index(d8_mul(D8[i],D8[j]))]+=a*b
    return result

def d8_filtration(max_degree=8):
    """Actual integral lattice enumeration of original weighted source filtration."""
    from sage.all import ZZ,QQ,matrix,vector,FreeModule
    if type(max_degree)is not int or not 3<=max_degree<=8:raise ValueError('finite degree3..8')
    module=FreeModule(ZZ,8)
    unit=[1]+[0]*7
    aug=[]
    for i in range(1,8):
        row=[0]*8;row[0]=-1;row[i]=1;aug.append(vector(ZZ,row))
    previous=module.submodule(aug);grades=[];r2_minus=aug[D8.index((2,0))-1]
    for degree in range(1,max_degree+1):
        current=previous
        following=module.submodule([ring_product(x,y) for x in current.basis() for y in aug])
        rel=matrix(ZZ,[current.coordinate_vector(x) for x in following.basis()]);diag=rel.smith_form(transformation=False).diagonal()
        members=[D8_E]+[D8[i] for i,v in enumerate(aug,start=1) if v in current]
        h=[D8_E]+([x for x in D8 if x!=D8_E] if degree==1 else ([(2,0)] if degree==2 else []))
        hnext=[D8_E,(2,0)] if degree==1 else [D8_E]
        phi_kernel=[x for x in h if x==D8_E or vector(ZZ,[-1 if j==0 else (1 if D8[j]==x else 0) for j in range(8)]) in following]
        if sorted(phi_kernel)!=sorted(hnext):raise ArithmeticError('original phi_n kernel exactlyH_(n+1)')
        if degree==2 and r2_minus not in current:raise ArithmeticError('commutator augmentation membership')
        # Every basis product is checked on both sides; no commutative ring cast.
        for x in current.basis():
            for g in range(8):
                e=[0]*8;e[g]=1
                if vector(ZZ,ring_product(x,e)) not in current or vector(ZZ,ring_product(e,x)) not in current:raise ArithmeticError('two-sided actual group-ring ideal')
        grades.append({'degree':degree,'integral_augmentation_power_basis':[list(map(int,v)) for v in current.basis()],
            'dimension_subgroup':[list(x) for x in members],'H_n':[list(x) for x in h],
            'H_next':[list(x) for x in hnext],'phi_kernel_elements':[list(x) for x in phi_kernel],
            'graded_smith_diagonal':list(map(int,diag)), 'nonunit_smith_factors':[int(t) for t in diag if t!=1],
            'phi_source_order':len(h)//len(hnext),'phi_injective':True,
            'phi_images_coordinates':[list(map(int,current.coordinate_vector(vector(ZZ,[-1 if j==0 else (1 if D8[j]==x else 0) for j in range(8)])))) for x in h if x!=D8_E]})
        previous=following
    rvec=[0]*8;rvec[D8.index(D8_R)]=1;svec=[0]*8;svec[D8.index(D8_S)]=1
    rminus=[x-y for x,y in zip(rvec,unit)];sminus=[x-y for x,y in zip(svec,unit)]
    diff=[x-y for x,y in zip(ring_product(rminus,sminus),ring_product(sminus,rminus))]
    tail=[0]*8;tail[D8.index(d8_mul(d8_inv(D8_R),d8_inv(D8_S)))]=1
    if ring_product(diff,tail)!=list(r2_minus):raise ArithmeticError('literal noncommutative commutator identity')
    central=[Q(7,8)]+[Q(-1,8)]*7
    if ring_product(central,central)!=central:raise ArithmeticError('actual rational augmentation idempotent')
    if any(ring_product(v,central)!=list(map(int,v)) for v in aug):raise ArithmeticError('rational entire augmentation ideal stabilized')
    return {'schema':'Theory360D8WeightedFiltration-v1','automatic_promotions':0,'coefficient_ring':'Z[D8]','group_elements':[list(x) for x in D8],
            'multiplication_table':[[D8.index(d8_mul(x,y)) for y in D8] for x in D8],
            'H_series':'lower central: H1=D8,H2=<r^2>,H_n=1 for n>=3',
            'weighted_A_equals_augmentation_power':True,'literal_commutator_word':[1,2,-1,-2],
            'commutator_value':list(d8_word([1,2,-1,-2])), 'commutator_difference_vector':list(map(int,r2_minus)),
            'weighted_A_equality_proof':'H2-minus1 lies in Delta^2 by explicit (rminus1)(sminus1)-(sminus1)(rminus1) times r^-1s^-1. All higher weighted products lie in ordinary powers, while all degree-one factors supply Delta^n.',
            'grades':grades,'all_n_dimension_subgroups':'D1=D8,D2=<r^2>,D_n=1 for n>=3 by nesting after exactD3 test',
            'rational_hostile':{'coefficient_ring':'Q[D8]','central_augmentation_idempotent':list(map(str,central)),
                'all_positive_powers_equal_augmentation':True,'all_graded_targets_zero':True,
                'D_n_all_D8':True,'phi1_kernel':'D8/H2=C2^2','phi2_kernel':'H2/H3=C2'},
            'finite_degree_not_subgroup_index':True,'general_dimension_subgroup_claim':False}


def free_reduce(word):
    out=[]
    for v in word:
        if out and out[-1]==-v:out.pop()
        else:out.append(v)
    return out


def d8_actual_work2_cover():
    """Actual regular graph cover, based105 free generators and integral action."""
    from sage.all import ZZ,matrix,vector
    incidence=json.loads((ROOT/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence']
    edges=[tuple(x) for x in incidence['face_endpoints']]
    inherited=json.loads((ROOT/'campaign-code/theory358/root/work2-poly-group-comparison.json').read_text())
    chords=inherited['source_chords'];tree=inherited['source_tree']
    if len(chords)!=14 or len(tree)!=40:raise ArithmeticError('original41/54 source choice')
    labels={e:(D8_R if k==0 else D8_S if k==1 else D8_E) for k,e in enumerate(chords)}
    labels.update({e:D8_E for e in tree})
    vertices=sorted({v for e in edges for v in e})
    cover_vertices=[(h,v) for h in D8 for v in vertices]
    lifted_edges=[((h,u),(d8_mul(h,labels[e]),v),e,h) for h in D8 for e,(u,v) in enumerate(edges)]
    adj={v:[] for v in cover_vertices}
    for idx,(u,v,e,h) in enumerate(lifted_edges):
        adj[u].append((v,idx+1));adj[v].append((u,-idx-1))
    base=(D8_E,29);paths={base:()};queue=deque([base]);cover_tree=set()
    while queue:
        u=queue.popleft()
        for v,l in adj[u]:
            if v not in paths:paths[v]=paths[u]+(l,);cover_tree.add(abs(l)-1);queue.append(v)
    if len(paths)!=328 or len(cover_tree)!=327:raise ArithmeticError('actual connected328-vertex cover')
    cover_chords=[e for e in range(432) if e not in cover_tree]
    if len(cover_chords)!=105:raise ArithmeticError('actual kernel free rank105')
    cycles=[];generators=[]
    for e in cover_chords:
        u,v,_,_=lifted_edges[e];walk=paths[u]+(e+1,)+tuple(-l for l in reversed(paths[v]))
        state=base;chain={};native_word=[]
        for l in walk:
            eu,ev,ne,h=lifted_edges[abs(l)-1];start,finish=(eu,ev) if l>0 else(ev,eu)
            if state!=start:raise ArithmeticError('literal based cover adjacency')
            state=finish;chain[abs(l)-1]=chain.get(abs(l)-1,0)+(1 if l>0 else-1)
            native_word.append((ne+1)*(1 if l>0 else-1))
        if state!=base:raise ArithmeticError('literal closed cover kernel loop')
        f14word=free_reduce([(chords.index(abs(l)-1)+1)*(1 if l>0 else-1) for l in native_word if abs(l)-1 in chords])
        if d8_word(f14word)!=D8_E:raise ArithmeticError('nonabelian kernel membership')
        chain={i:c for i,c in chain.items() if c};cycles.append(chain)
        if chain.get(e)!=1 or any(chain.get(j,0) for j in cover_chords if j!=e):raise ArithmeticError('chosen integral H1 basis')
        generators.append({'cover_chord':e,'cover_based_word':list(walk),'native_based_edge_word':native_word,'free_F14_word':f14word,'D8_value':list(D8_E),'cover_cycle':[[i,c] for i,c in sorted(chain.items())]})
    positions={e:k for k,e in enumerate(cover_chords)}
    actions={}
    for a in (D8_R,D8_S):
        cols=[]
        for chain in cycles:
            moved={}
            for e,c in chain.items():
                _,_,native_e,h=lifted_edges[e]
                new_e=D8.index(d8_mul(a,h))*54+native_e
                moved[new_e]=moved.get(new_e,0)+c
            col=vector(ZZ,[moved.get(e,0) for e in cover_chords])
            rebuilt={}
            for k,c in enumerate(col):
                for e,v in cycles[k].items():rebuilt[e]=rebuilt.get(e,0)+int(c)*v
            if {i:c for i,c in rebuilt.items() if c}!={i:c for i,c in moved.items() if c}:raise ArithmeticError('actual whole-chain deck reconstruction')
            cols.append(col)
        actions[a]=matrix(ZZ,cols).transpose()
    ar,ass=actions[D8_R],actions[D8_S];ident=matrix.identity(ZZ,105)
    if ar**4!=ident or ass**2!=ident or ass*ar*ass!=ar**3:raise ArithmeticError('actual D8 noncommutative deck representation')
    if ar*ass==ass*ar:raise ArithmeticError('nonabelian action was lost')
    # Source quotient disks [a0,a1] fail actual group-level extension.
    bad_word=[1,2,-1,-2]
    d8_relators=[[1]*4,[2]*2,[2,1,2,1]]
    if d8_word(bad_word)!=(2,0) or any(d8_word(x)!=D8_E for x in d8_relators):raise ArithmeticError('literal relators and failed disk')
    # The D8 presentation's simply connected finite universal cover has16 two-cycles minusone connected component: rank15.
    def lifted_relator(start,word):
        h=start;out={}
        for l in word:
            q=D8_R if abs(l)==1 else D8_S
            if l>0:e=D8.index(h)*2+(abs(l)-1);h=d8_mul(h,q);s=1
            else:h=d8_mul(h,d8_inv(q));e=D8.index(h)*2+(abs(l)-1);s=-1
            out[e]=out.get(e,0)+s
        if h!=start:raise ArithmeticError('actual relation lifts closed')
        return out
    boundary2=matrix(ZZ,16,24)
    for g,h in enumerate(D8):
        for j,word in enumerate(d8_relators):
            for e,c in lifted_relator(h,word).items():boundary2[e,g*3+j]=c
    boundary1=matrix(ZZ,8,16)
    for g,h in enumerate(D8):
        for j,q in enumerate((D8_R,D8_S)):
            boundary1[g,g*2+j]-=1;boundary1[D8.index(d8_mul(h,q)),g*2+j]+=1
    if boundary1*boundary2 or boundary1.rank()!=7 or boundary2.rank()!=9:raise ArithmeticError('actual presentation cover exact low chains')
    kernel=boundary2.right_kernel_matrix()
    if kernel.nrows()!=15 or boundary2*kernel.transpose():raise ArithmeticError('actual integral15 higher cycles')
    # ker d1 /im d2 is zero: compare the native integer lattices, neverjust rational rank.
    from sage.all import FreeModule
    km=boundary1.right_kernel_matrix();ambient=FreeModule(ZZ,16)
    if ambient.submodule(km.rows())!=ambient.submodule(boundary2.columns()):raise ArithmeticError('integral universal cover H1=0')
    return {'schema':'Theory360ActualWork2D8Cover-v1','automatic_promotions':0,
            'source_group':'actual based F14','target_group':'D8','source_tree':tree,'source_chords':chords,
            'generator_images':[list(D8_R),list(D8_S)]+[list(D8_E)]*12,
            'native_base_vertex':29,'left_deck_action':True,'cover_vertex_count':328,'cover_edge_count':432,
            'kernel_free_rank':105,'cover_spanning_tree':sorted(cover_tree),'kernel_basis':generators,
            'kernel_abelianization_integral_rank':105,'deck_action_r':[list(map(int,row)) for row in ar.rows()],
            'deck_action_s':[list(map(int,row)) for row in ass.rows()],'deck_actions_noncommute':True,
            'original_Z4_quotient_factorization':False,'failed_commutator_disk':{'word':bad_word,'D8_value':[2,0],'ordinary_abelian_chain':0,'lifted_boundary_endpoint_difference':'r^2-1'},
            'separate_D8_presentation':{'relators':d8_relators,'original_source_cell_counts':[41,54,15],
                'universal_cover_cell_counts':[8,16,24],'boundary1':[list(map(int,row)) for row in boundary1.rows()],
                'boundary2':[list(map(int,row)) for row in boundary2.rows()],'integral_H1_zero':True,
                'actual_pi2_integral_rank':15,'actual_pi2_integral_basis':[list(map(int,row)) for row in kernel.rows()],
                'proof_guard':'D8 presentation has actual relation disks; simply connected universal cover Hurewicz identifies pi2 with integralH2. Not a mapfromoldZ4 quotientX2.'},
            'original_native_C4':0,'higher_chain_zero_nullhomotopy_inference_rejected':True,
            'general_integral_Schreyer_claim':False}


def d8_filtration_packet(max_degree=8):
    return {'schema':'Theory360D8FiltrationInput-v1','automatic_promotions':0,'coefficient_ring':'Z[D8]',
            'elements':[list(x) for x in D8],'multiplication_table':[[D8.index(d8_mul(x,y)) for y in D8] for x in D8],
            'H1':list(range(8)),'H2':[0,2],'H3':[0],'max_degree':max_degree}


def receive_d8_filtration(packet):
    want=d8_filtration_packet(packet.get('max_degree') if type(packet)is dict else None)
    if type(packet)is not dict or set(packet)!=set(want):raise ValueError('literal original D8 filtration input fields')
    if type(packet['automatic_promotions'])is not int or packet['automatic_promotions']!=0:raise ValueError('automatic promotions forbidden')
    def literal_ints(x):
        if type(x)is list:return all(literal_ints(v) for v in x)
        return type(x)is int
    if not all(literal_ints(packet[key]) for key in ('elements','multiplication_table','H1','H2','H3')):raise ValueError('literal integral addressed group/series data')
    if packet!=want:raise ValueError('actual D8 multiplication or original lower central series mismatch')
    return d8_filtration(packet['max_degree'])


def d8_cover_packet():
    old=json.loads((ROOT/'campaign-code/theory359/work2/higher-comparison.json').read_text())['chosen_kernel_abelianization']
    chosen=json.loads((ROOT/'campaign-code/theory358/root/work2-poly-group-comparison.json').read_text())
    return {'schema':'Theory360Work2D8CoverInput-v1','automatic_promotions':0,'source_group':'actual based F14',
            'target_group':'D8','base_vertex':29,'source_tree':chosen['source_tree'],'source_chords':chosen['source_chords'],
            'actual_based_native_loops':old['actual_based_loops_at_vertex29'],
            'generator_images':[list(D8_R),list(D8_S)]+[list(D8_E)]*12,
            'left_deck_action':True,'original_native_C4':0}


def receive_d8_cover(packet):
    want=d8_cover_packet()
    if type(packet)is not dict or set(packet)!=set(want):raise ValueError('literal chosen based D8 cover fields')
    if type(packet['automatic_promotions'])is not int or packet['automatic_promotions']!=0:raise ValueError('automatic promotions forbidden')
    if type(packet['base_vertex'])is not int or type(packet['original_native_C4'])is not int or type(packet['left_deck_action'])is not bool:raise ValueError('literal based/deck/retained-cell choices')
    def literal_ints(x):
        if type(x)is list:return all(literal_ints(v) for v in x)
        return type(x)is int
    if not all(literal_ints(packet[key]) for key in ('source_tree','source_chords','actual_based_native_loops','generator_images')):raise ValueError('literal native words and integral group labels')
    if packet!=want:raise ValueError('changed original source group/basis or nonabelian quotient choices')
    out=d8_actual_work2_cover()
    loops=packet['actual_based_native_loops']
    def expand(word):
        result=[]
        for letter in word:
            based=loops[abs(letter)-1]
            result.extend(based if letter>0 else[-x for x in reversed(based)])
        return result
    out['separate_D8_presentation']['actual_original_native_attaching_words']=[expand(word) for word in ([[k] for k in range(3,15)]+[[1]*4,[2]*2,[2,1,2,1]])]
    out['separate_D8_presentation']['actual_attaching_words_not_inherited_cells']=True
    out['failed_commutator_disk']['actual_native_based_word']=expand([1,2,-1,-2])
    return out


def integral_exterior_segment():
    """Complete integral kernel for the genuinely nonmonic (2e0,e1) segment."""
    from sage.all import ZZ,QQ,matrix,vector,FreeModule
    basis=((),(0,),(1,),(0,1))
    def multiply(a,b):
        if set(a)&set(b):return None,0
        word=a+b;sign=(-1)**sum(x>y for i,x in enumerate(word) for y in word[i+1:])
        return tuple(sorted(word)),sign
    d=matrix(ZZ,4,8)
    for block,(word,coefficient) in enumerate((((0,),2),((1,),1))):
        for k,a in enumerate(basis):
            out,s=multiply(a,word)
            if s:d[basis.index(out),block*4+k]=coefficient*s
    columns=[]
    for index in (1,3,6,7):
        x=[0]*8;x[index]=1;columns.append(x)
    x=[0]*8;x[2]=1;x[5]=2;columns.append(x)
    syz=matrix(ZZ,columns).transpose()
    if d*syz or syz.rank()!=5:raise ArithmeticError('exact signed integral nonmonic syzygies')
    ambient=FreeModule(ZZ,8)
    if ambient.submodule(d.right_kernel_matrix().rows())!=ambient.submodule(syz.columns()):raise ArithmeticError('complete integral exterior kernel')
    hostile=vector(ZZ,[0,0,1,0,0,1,0,0])
    if d*hostile!=vector(ZZ,[0,0,0,-1]):raise ArithmeticError('coefficient-two inversion hostile')
    missing=vector(ZZ,[0,1,0,0]);image=FreeModule(ZZ,4).submodule(d.columns())
    if missing in image or 2*missing not in image:raise ArithmeticError('actual integral image torsion')
    if matrix(QQ,d).column_space().rank()!=3 or vector(QQ,missing) not in matrix(QQ,d).column_space():raise ArithmeticError('field localization distinction')
    return {'schema':'Theory360IntegralExteriorSegment-v1','automatic_promotions':0,
            'coefficient_ring':'Z','basis':[list(w) for w in basis], 'generators':[[2,[0]],[1,[1]]],
            'actual_differential':[list(map(int,row)) for row in d.rows()],
            'complete_integral_kernel_rank':5,'complete_integral_syzygy_columns':[list(map(int,row)) for row in syz.rows()],
            'nonmonic_relation':'e1*f0+2e0*f1=0 with e1e0=-e0e1',
            'coefficient_two_omission_residual':[0,0,0,-1], 'image_cokernel':'Z(unit) plus Z/2(e0)',
            'field_localization':'overQ,2 inverted,image contains e0,and cokernelZ/2 disappears',
            'actual_topological_higher_map_supplied':False,'general_integral_Schreyer_transfer':False}
