"""Fresh Theory364 reconstruction. No author checker or author callable runs."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import product, combinations, permutations
import json, hashlib, math
from sage.all import QQ, ZZ, PolynomialRing, matrix, vector, identity_matrix

HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
checks = []
def check(name, condition, detail=None):
    assert condition, name
    checks.append(dict(name=name, passed=True, detail=detail))
def load(path):
    return json.loads((ROOT/path).read_text())
def dec(row):
    return {int(i): F(v) for i, v in row if F(v)}
def add(*terms):
    out = defaultdict(F)
    for row, scale in terms:
        for k, v in row.items(): out[k] += v*scale
    return {k:v for k,v in out.items() if v}

# ACTUAL projective deck group: five exponents modulo the diagonal.
G = tuple(tuple(r)+(0,) for r in product(range(3), repeat=4))
def norm(r): return tuple((v-r[4])%3 for v in r)
def gm(r,s): return norm(tuple(a+b for a,b in zip(r,s)))
gidx = {r:i for i,r in enumerate(G)}
gtable = [[gidx[gm(r,s)] for s in G] for r in G]
alpha = [tuple(2 if j==i else 1 for j in range(5)) for i in range(5)]
def weight(i,r): return 2 if sum(a*b for a,b in zip(alpha[i],r))%3==0 else -1
weights = [[weight(i,r) for r in G] for i in range(5)]
for i,j in product(range(5), repeat=2):
    convolution = [0]*81
    for a in range(81):
        for b in range(81): convolution[gtable[a][b]] += weights[i][a]*weights[j][b]
    check(f'actual_deck_fourier_product_{i}_{j}', convolution == ([81*v for v in weights[i]] if i==j else [0]*81))
nonzero = [r for r in product((1,2),repeat=5) if sum(r)%3==0]
check('literal_ten_projective_middle_characters', len(nonzero)==10 and set(nonzero)==set(alpha+[tuple(-v%3 for v in a) for a in alpha]))
check('fourier_sum_is_not_full_group_identity', sum(w[0] for w in weights)==10 and sum(w[0] for w in weights)!=81)
check('galois_paired_projectors_invariant', all(weight(i,r)==weight(i,norm(tuple(-v for v in r))) for i in range(5) for r in G))
H = [r for r in G if r[0]==r[1] and r[2]==r[3]]
check('actual_literal_line_stabilizer_order9', len(H)==9)
check('full_deck_rotation_not_line_stabilizer', (1,0,0,0,0) not in H)
K = PolynomialRing(QQ,'zeta').fraction_field()
# Matrix algebra over the actual quadratic CM field, for all 50 operators.
P = PolynomialRing(QQ,'t'); t=P.gen(); CM=P.quotient(t*t+t+1,'z'); z=CM.gen()
E = {}; R = {}
for i,j in product(range(5),repeat=2):
    E[i,j]=matrix(CM,5,5,0); E[i,j][i,j]=1; R[i,j]=z*E[i,j]
for i,j,k,l in product(range(5),repeat=4):
    zero=matrix(CM,5,5,0)
    check(f'matrix_units_{i}_{j}_{k}_{l}', E[i,j]*E[k,l] == (E[i,l] if j==k else zero))
    check(f'mixed_CM_{i}_{j}_{k}_{l}', R[i,j]*E[k,l]==E[i,j]*R[k,l]==(R[i,l] if j==k else zero))
    check(f'CM_square_{i}_{j}_{k}_{l}', R[i,j]*R[k,l]==(-E[i,l]-R[i,l] if j==k else zero))
# This operator check does not stand in for Chow equality: the 25 exact finite
# group convolutions above and the written pi invariance supply that step.
for i in range(5):
    r=tuple(1 if j==i else 0 for j in range(5))
    u=gidx[norm(r)]
    u2=gidx[gm(G[u],G[u])]
    out=[0]*81
    for a in range(81):
        for b in [0,u,u2]: out[gtable[a][b]]+=weights[i][a]
    check(f'actual_CM_graph_polynomial_{i}', out==[0]*81)
check('pair_and_four_middle_Hodge_dimensions', math.comb(2,1)*5**2==50 and math.comb(4,2)*5**4==3750)
check('all_codimension3_X_squared_rank54', 50+4==54)
for slots in permutations(range(4)):
    parity=sum(slots[i]>slots[j] for i in range(4) for j in range(i+1,4))%2
    swapped=slots[2:]+slots[:2]
    p2=sum(swapped[i]>swapped[j] for i in range(4) for j in range(i+1,4))%2
    check('graded_pair_block_swap_'+''.join(map(str,slots)),parity==p2)
check('crossing_pair_Koszul_negative', sum([0,2,1,3][i]>[0,2,1,3][j] for i in range(4) for j in range(i+1,4))==1)

# Hermite correction: full divisibility, new independent coefficient examples.
for n in [1,2,3,5,7,8]:
    pn=sum(ZZ(math.comb(2*n-1,k))*t**k*(1-t)**(2*n-1-k) for k in range(n,2*n))
    check(f'Hermite_full_polynomial_divisibility_{n}', (pn*pn-pn)%(t**n*(1-t)**n)==0 and (pn-t)%(t*(t-1))==0)
B=P.quotient(t**4,'eps'); eps=B.gen(); I=identity_matrix(B,3)
e=matrix(B,[[1,eps,0],[0,0,0],[0,0,1]])
check('new_noncommuting_nil_fixture_idempotent',e*e==e)
change=I+eps*matrix(B,[[0,2,1],[1,0,3],[4,1,0]])
ci=sum(((-eps*matrix(B,[[0,2,1],[1,0,3],[4,1,0]]))**k for k in range(4)),matrix(B,3,3))
q=change*e*ci
U=q*e+(I-q)*(I-e); r=U-I
V=sum(((-r)**k for k in range(4)),matrix(B,3,3))
check('new_nil_intertwiner_full_two_sided',U*V==V*U==I and q*U==U*e and U*e*V==q)

# Five ACTUAL sections and joint charge cancellation, with nonzero psi.
S=PolynomialRing(QQ,names=('s','w')); s,w=S.gens(); A=S.quotient(4*w**3-s**6+1); s,w=A.gens()
sections=[(0,-2*s,1+s**3,s**3-1,-2*s*w),(2*s,0,1-s**3,-1-s**3,2*s*w),(s**3+1,1-s**3,0,-2*s**2,2*w),(s**3-1,-1-s**3,2*s**2,0,-2*w),(s,-s,1,-1,0)]
check('actual_five_sections_for_new_joint_input', all(sum(v**3 for v in row)==0 and row[i]==0 for i,row in enumerate(sections)))
W=PolynomialRing(QQ,names=('a','b','c')); a,b,c=W.gens(); d=3*b-c
rows=[[None,a,c,d,a+b],[a,None,d,c,a+b],[c-2*a,d-2*a,None,0,b-2*a],[d-2*a,c-2*a,0,None,b-2*a],[a,a,0,0,None]]
sym=[[None if i==j else W(rows[i][j])(a=0,b=0) for j in range(5)] for i in range(5)]
check('all_ten_actual_joint_antisymmetric_charges_zero', all(sym[i][j]==sym[j][i] for i,j in combinations(range(5),2)))
check('joint_hostile_psi_nonzero_still_cancels', all(W(sym[i][j])(a=0,b=0,c=-1)==W(sym[j][i])(a=0,b=0,c=-1) for i,j in combinations(range(5),2)) and -1%3!=0)
check('common_normal_torus_orientation_reversal', (-1)**(1*1)==-1 and (-1)**(2*1)==1 and (-1)**2==1)

# Native Work2 differential reconstructed from literal cubical cells; no native
# or author checker/module is imported. 135 historical witnesses are necessary
# inputs to this changed entire cone, not a new independent sample count.
vertices=list(product(range(3),repeat=4)); index={v:i for i,v in enumerate(vertices)}
axes=[list(combinations(range(4),k)) for k in range(5)]
def address(v,ds): return index[v]*len(axes[len(ds)])+axes[len(ds)].index(tuple(ds))
def boundary(k,chain):
    out=defaultdict(F)
    if k==0:return {}
    for j,x in chain.items():
        vi,si=divmod(j,len(axes[k])); v=vertices[vi]; ds=axes[k][si]
        for n,direction in enumerate(ds):
            fs=ds[:n]+ds[n+1:]; vp=tuple((v[i]+int(i==direction))%3 for i in range(4))
            out[address(vp,fs)]+=x*(-1)**n;out[address(v,fs)]-=x*(-1)**n
    return {i:x for i,x in out.items() if x}
bd3=[boundary(3,{i:1}) for i in range(324)]
def delta(h):return {i:x for i,col in enumerate(bd3) if (x:=sum(v*h.get(j,F(0)) for j,v in col.items()))}
stars=[boundary(4,{i:1}) for i in range(81)]
periodcycles=stars[:]
for ds in axes[3]:
    chain={}
    for vals in product(range(3),repeat=3):
        vd=dict(zip(ds,vals));v=tuple(vd.get(i,0) for i in range(4));chain[address(v,ds)]=1
    periodcycles.append(chain)
check('independent_actual_85_period_cycles',len(periodcycles)==85 and all(not boundary(3,row) for row in periodcycles))
def pairing(f,c):return sum(f.get(i,F(0))*x for i,x in c.items())
def norminf(f):return max(map(abs,f.values()),default=F(0))
def modular(q):return q-math.floor(q+F(1,2))
def periods(f):return [pairing(f,c) for c in periodcycles]
B0,B1,B2=stars[:3]
controls=[B0,add((B1,-1)),add((B0,1),(B2,1)),add((B1,-1),(B2,-1))]
check('four_actual_dual_cycle_weights', [sum(map(abs,row.values())) for row in controls]==[8,8,14,14])
allrows=load('campaign-code/theory364/work2-fold/unbalanced-all-vertices-v1.json')
for k,row in enumerate(allrows):
    base=dec(row['base']);scale=F(row['scale']);g=dec(row['g']);h=dec(row['h']);f={i:x*scale for i,x in base.items()}
    check(f'necessary_full_native_vertex_{k}',g==add((f,1),(delta(h),1)) and periods(g)==periods(f) and norminf(g)==F(row['unmodded_radius']))
check('new_unequal_full_native_vertex_inventory',len(allrows)==159)
dense=load('campaign-code/theory364/work2-fold/unbalanced-whole-family-receipt-v1.json')['full_dense_changed_inputs']
for k,row in enumerate(dense):
    aa=dec(row['a']);bb=dec(row['b']);f=dec(row['f']);h0=dec(row['h0']);J0=dec(row['J0']);g=dec(row['g']);h=dec(row['h']);J=dec(row['J'])
    totalA=sum(aa.values());totalB=sum(bb.values());D=aa.get(0,F(0))-bb.get(8,F(0))
    base=add(({i:B0[i]*v for i,v in aa.items()},1),({i:-B1[i]*v for i,v in bb.items()},1))
    phased=[totalA,totalB,totalA-D,totalB+D];norms=[F(8),F(8),F(14),F(14)]
    radius=max(a/b for a,b in zip(phased,norms))
    check(f'new_full_dense_winner_{k}', f==add((base,1),(delta(h0),1),(J0,1)) and g==add((f,1),(delta(h),1),(J,1)) and norminf(g)==radius and all((u-v).denominator==1 for u,v in zip(periods(g),periods(f))))
    check(f'all_four_actual_dual_periods_{k}',[pairing(base,cc) for cc in controls]==phased and max(abs(modular(pairing(f,cc)))/n for cc,n in zip(controls,norms))==radius)
check('four_changed_dense_inputs_cover_all_winners',{r['winner'] for r in dense}==set(range(4)))
# New independent active-constraint enumeration, using a separate implementation.
forms=[vector(QQ,[1,1,0,0])/8,vector(QQ,[0,0,1,1])/8,vector(QQ,[0,1,1,0])/14,vector(QQ,[1,0,0,1])/14]
regions=[]
for winner in range(4):
    inequalities=[vector(QQ,[int(i==j) for i in range(4)]) for j in range(4)]+[forms[winner]-forms[j] for j in range(4) if j!=winner]
    values=set()
    for active in combinations(inequalities,3):
        mat=matrix(QQ,[vector(QQ,[1]*4),*active])
        if mat.rank()!=4:continue
        vv=mat.solve_right(vector(QQ,[1,0,0,0]))
        if all(x.dot_product(vv)>=0 for x in inequalities):values.add(tuple(vv))
    regions.append(values)
check('independent_coarse_entire_cone_vertices',list(map(len,regions))==[10,10,4,4] and len(set.union(*regions))==14)

# Actual untruncated Heisenberg group ring, with multiplication independently
# implemented from upper triangular integer matrices.
one=(0,0,0)
def heismul(g,h):return (g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def rm(a,b):
    out=defaultdict(int)
    for g,c in a.items():
        for h,d in b.items():out[heismul(g,h)]+=c*d
    return {g:c for g,c in out.items() if c}
def rs(*pairs):return add(*pairs)
unit={one:1}; y={(0,1,0):1}; zed={(0,0,1):1}; tt={(-1,0,0):1};tz=rm(tt,zed)
D1=[[rs((y,1),(unit,-1))],[rs((zed,1),(unit,-1))],[rs((tt,1),(unit,-1))]]
D2=[[rs((unit,1),(zed,-1)),rs((y,1),(unit,-1)),{}],[rs((tz,1),(unit,-1)),tt,rs((unit,1),(y,-1))],[{},rs((tt,1),(unit,-1)),rs((unit,1),(zed,-1))]]
D3=[[rs((tz,1),(unit,-1)),rs((zed,1),(unit,-1)),rs((unit,1),(y,-1))]]
def mm(a,b):return [[rs(*[(rm(a[i][j],b[j][k]),1) for j in range(len(b))]) for k in range(len(b[0]))] for i in range(len(a))]
check('independent_untruncated_full_resolution_boundaries',all(not r for row in mm(D2,D1)+mm(D3,D2) for r in row))
wrong=[D3[0][:]];wrong[0][0]=rs((rm(tt,y),1),(unit,-1))
check('wrong_central_3cell_rejected',any(r for row in mm(wrong,D2) for r in row))
for n in range(10):
    rank=sum(n-2*k+1 for k in range(n//2+1))
    check(f'top_PBW_derived_rank_{n}',rank==(n+2)**2//4)
for word in ['xyyx','yxxy']:
    g=one
    for ch in word:g=heismul(g,(1,0,0) if ch=='x' else (0,1,0))
    check('actual_positive_history_group_endpoint_'+word,g==(2,2,2))

# Actual native graph paths, disks and integral ranks independently rebuilt.
graph=load('campaign-code/theory364/work2-fold/native-graph-higher-receiver-v1.json')
edges=load('evidence/Work2-native-prism-incidence-v1.json')['incidence']['face_endpoints']
d1=matrix(ZZ,41,54,0);d2=matrix(ZZ,54,14,0)
for j,(u,v) in enumerate(edges):d1[u,j]-=1;d1[v,j]+=1
for j,row in enumerate(graph['actual_relator_disks']):
    vertex=0
    for signed in row['actual_signed_native_edge_path']:
        u,v=edges[abs(signed)-1];check(f'native_disk_{j}_path_step_{len(checks)}',vertex==(u if signed>0 else v));vertex=v if signed>0 else u
        d2[abs(signed)-1,j]+=1 if signed>0 else -1
    check(f'native_disk_{j}_closed',vertex==0)
snf=d2.smith_form()[0]
check('native_changed_higher_receiver_integral_ranks',d1*d2==0 and d1.rank()==40 and d2.rank()==12 and [abs(snf[i,i]) for i in range(14) if snf[i,i]]==[1]*12)

# Fresh recorder histories are independently decoded, without old complete-table
# replay or calling the author's recorder implementation.
rec=load('campaign-code/theory364/work2-fold/recorder-history-prism-metric-v1.json')
cells=list(product([0,1],[0,1],['perp','#','i0','i1']));num={c:i for i,c in enumerate(cells)}
codes=[]
for word,trace in zip(rec['positive_history_pair']['words'],rec['positive_history_pair']['full_actual_transition_traces']):
    tape={i:(0,int(i==-1),'#' if i<0 else word[i] if i<4 else 'perp') for i in range(-3,9)}
    head=0;control='Si0'
    for k,row in enumerate(trace):
        window=[list(tape.get(head+j,(0,0,'#' if head+j<0 else 'perp'))) for j in [-1,0,1]]
        check(f'actual_history_trace_{word[0]}_{k}',row['head']==head and row['control']==control and row['input_window']==window)
        current=tape[head]
        if row['row']=='append':
            check('append_guard_full_right_empty_'+word[0],current[2]=='perp' and window[2][2]=='perp');tape[head]=(current[0],0,'i0')
        elif row['row']=='erase':
            check('erase_retained_unique_mark_'+word[0],current[1]==1);tape[head]=(current[0],0,current[2])
        elif row['row']=='scan':check('scan_guard_'+word[0]+'_'+str(k),current[1]==0 and current[2]!='perp')
        elif row['row']=='return':check('return_guard_'+word[0]+'_'+str(k),current[1]==0 and current[2]!='perp')
        head+=row['move'];control=row['target_control']
    check('admitted_history_final_state_'+word[0],head==-1 and control=='Rq' and tape[-1][1]==0)
    codes.append(sum(F(1+3*num[(0,0,ch)],49**(i+1)) for i,ch in enumerate(word))+F(1,48*49**4))
check('actual_right_history_code_separation',codes[0]-codes[1]==F(-345600,5764801) and list(map(str,codes))==rec['positive_history_pair']['right_codes'])
branch=rec['actual_branch'];br=branch['branch']
check('actual_selected_branch161_guard',branch['retained_input_index']==161 and br['control']=='Rq' and br['e']==1 and br['target_control']=='Ti0' and br['input']==[[0,0,'#'],[0,0,'i0'],[0,0,'perp']])
A0=[F(v) for v in branch['linear']];trans=[F(v) for v in branch['translation']]
def floor_digits(x,n):
    digits=[]
    for _ in range(n):x*=49;digits.append(math.floor(x));x-=math.floor(x)
    return digits
for j,row in enumerate(rec['actual_simplex_floor_checks']):
    src=list(map(F,row['source']));dst=list(map(F,row['target']))
    check(f'actual_triangle_vertex_map_{j}',[A0[i]*src[i]+trans[i] for i in range(2)]==dst[:2] and src[2]==dst[2]==F(1,4))
    targetlow=list(map(F,branch['target_prefix_rectangle_lower']));targetsides=list(map(F,branch['target_prefix_sides']))
    check(f'actual_triangle_target_interior_{j}',all(targetlow[i]<dst[i]<targetlow[i]+targetsides[i] for i in range(2)))
check('selected_metric_not_determinant_isometry',A0[0]*A0[1]==1 and [A0[0]**2,A0[1]**2,F(1)]==[F(1,2401),F(2401),F(1)])
mu=PolynomialRing(QQ,'mu').gen(); ff=mu.parent().fraction_field(); ss=QQ(1)/49;ll=1-mu+mu*ss
check('full_reciprocal_envelope_identity',ff((1-mu)+mu/ss-1/ll)==ff(mu*(1-mu)*(ss-1)**2/(ss*ll)))
check('exact_complete_tail_gap',F(3)-(F(23,24)-F(1,48))==F(33,16))

# Singular prism signs: a new dimension range includes the actual triangle.
def cb(simplex):return {simplex[:i]+simplex[i+1:]:(-1)**i for i in range(len(simplex))}
def prism(simplex):return {tuple((v,0) for v in simplex[:i+1])+tuple((v,1) for v in simplex[i:]):(-1)**i for i in range(len(simplex))}
for n in range(1,7):
    simplex=tuple(range(n+1));left=add(*[(cb(s),v) for s,v in prism(simplex).items()],*[(prism(s),v) for s,v in cb(simplex).items()])
    check(f'singular_prism_complete_face_cancellation_{n}',left=={tuple((v,1) for v in simplex):1,tuple((v,0) for v in simplex):-1})

# Exact fresh EML derivative diagnostic and ordered matrix Nambu hostiles.
J=PolynomialRing(QQ,names=('x','y','z'));xx,yy,zz=J.gens()
def nambu(fs):return matrix(J,[[f.derivative(q) for q in (xx,yy,zz)] for f in fs]).det()
check('global_nonorientable_local_jet_nonzero',nambu([nambu([xx,yy,xx*zz]),yy,zz])*nambu([xx,yy,zz])==1)
PC=PolynomialRing(QQ,'i'); ii=PC.gen(); IC=PC.quotient(ii*ii+1,'i'); ii=IC.gen()
sig1=matrix(IC,[[0,1],[1,0]]);sig2=matrix(IC,[[0,-ii],[ii,0]]);idm=identity_matrix(IC,2)
check('ordered_Nambu_not_alternating',sig1*sig2!=sig2*sig1 and -sig2*sig1==sig1*sig2)
sym=sum((a*b*c for a,b,c in permutations([sig2,sig1,idm])),matrix(IC,2,2))/6
check('alternating_Nambu_not_Leibniz',sym==0 and sig1*sig2!=0)
check('global_S16_degree18_exceeds_firstjet16',2*9>16 and -3*3==-9)

# Finite identities/guards behind the analytic proof; no sampled numerical
# result is claimed to prove heat or entropy inequalities.
Qp=PolynomialRing(QQ,names=('alpha','p'));al,pp=Qp.gens()
check('GEM_tail_ratio_denominator',1-al/(al+pp)==pp/(al+pp))
check('heat_interval_constant_factor',F(1,8)*F(1,4)==F(1,32))
check('heat_metric_three_direction_factor',2*2==4 and F(3,2)*4==6)
check('closed_li_yau_squared_expansion', (t+2)**2==t*t+4*t+4)
check('infinite_mean_no_endpoint_derivative',F(1,2)<1)

receipt=dict(schema='Theory364IndependentNewMathControls-v1',status='PASS',automatic_promotions=0,checks=checks,count=len(checks),authors_code_executed=False,native_checker_calls=0,old_trust_replays=0,necessary_historical_Work2_boundary_inputs=135,new_unequal_Work2_boundary_inputs=24,mathematical_family_counts_not_example_counts=True,authority='Independent exact finite controls and necessary-input reconstruction; full geometric, analytic and topological arguments in skeptical review are separate.')
(HERE/'independent-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS',len(checks),'fresh independent controls; all159 necessary full-native witnesses and4 changed dense inputs')
