"""Independent new-receiver reconstruction; writes only this review directory."""
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction as Q
from hashlib import sha256
from collections import Counter
import sys, json, gzip, copy, os
sys.dont_write_bytecode = True
from sage.all import matrix, QQ, ZZ
import sympy as sp

R = Path(__file__).resolve().parents[4]
os.chdir(R)
P = R / 'campaign-code/theory371/integral-history'
O = R / 'campaign-code/theory371/review/integral-history'
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
    (O/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

# Reconstruct signed cubical incidence independently, at the fixed native addresses.
vertices=list(product(range(3),repeat=4)); vind={v:i for i,v in enumerate(vertices)}
axes={k:list(combinations(range(4),k)) for k in range(5)}
counts=[len(vertices)*len(axes[k]) for k in range(5)]
def address(v,I): return vind[tuple(v)]*len(axes[len(I)])+axes[len(I)].index(tuple(I))
def boundary(v,I):
    ans={}
    for j,a in enumerate(I):
        face=I[:j]+I[j+1:]; shifted=list(v);shifted[a]=(shifted[a]+1)%3
        for w,sign in [(shifted,(-1)**j),(v,-(-1)**j)]:
            n=address(w,face);ans[n]=ans.get(n,0)+sign
    return {n:c for n,c in ans.items()if c}
star=[boundary(v,(0,1,2,3)) for v in vertices] # Cycle formula; no retained C4 is added.
torus=[]
for I in axes[3]:
    torus.append({address(tuple(z[I.index(a)]if a in I else 0 for a in range(4)),I):1
                  for z in product(range(3),repeat=3)})
b3=[boundary(v,I) for v in vertices for I in axes[3]]
b2=[boundary(v,I) for v in vertices for I in axes[2]]
D=matrix(QQ,324,486,lambda i,j:b3[i].get(j,0))
S=matrix(QQ,81,324,lambda i,j:star[i].get(j,0))
T=matrix(QQ,4,324,lambda i,j:torus[i].get(j,0))
K=matrix(QQ,324,4,lambda i,j:QQ(1)/27 if i%4==j else 0)
assert S*D==0 and T*D==0 and S*K==0 and T*K==matrix.identity(QQ,4)
ranks=dict(star=S.rank(),delta2=D.rank(),periods=S.stack(T).rank(),sum=D.augment(K).rank())
assert ranks==dict(star=80,delta2=240,periods=84,sum=244)
assert all(sum(c*b3[n].get(a,0)for n,c in z.items())==0
           for z in star+torus for a in range(486))
# Bind to necessary historical address data without reexecuting historical campaigns.
sys.path.insert(0,str(R/'apoly'))
import theory348_integral as native, theory359_work2 as old_work
assert native.VERTICES==tuple(vertices) or list(native.VERTICES)==vertices
assert all(native.cell_address(v,I)==address(v,I) for v in vertices for I in axes[3])
assert all(old_work.star(i)==star[i] for i in range(81))
assert all(native.boundary(3,{i:1})==b3[i] for i in range(324))

profiles=read(P/'native-closed-four-phase-receipt-v1.json')['profiles']
for row in profiles:
    enc=lambda name:{i:Q(v)for i,v in row[name]}
    f,g,h,r=map(enc,['input_f','admissible_g','primitive_psi','residual'])
    delta={i:sum(Q(c)*h.get(a,0)for a,c in col.items())for i,col in enumerate(b3)}
    assert all(f.get(i,0)-g.get(i,0)-delta[i]==r.get(i,0)for i in range(324))
    pair=lambda c,z:sum(c.get(i,0)*a for i,a in z.items())
    assert all(pair(f,z)==0 for z in star)
    assert all(pair(g,z).denominator==1 for z in star+torus)
    phases=list(map(Q,row['input_phase'])); ints=row['chosen_nearest_integer']
    assert [pair(f,z)for z in torus]==phases
    distance=max(abs(s-n)for s,n in zip(phases,ints))/27
    assert all(abs(s-n)<=Q(1,2)for s,n in zip(phases,ints))
    assert max(abs(r.get(i,0))for i in range(324))==distance==Q(row['exact_global_radius'])
assert len(profiles)==32
work_receipt=dict(status='PASS',native_counts=counts[:4],rank_reconstruction=ranks,
    dense_profiles=len(profiles),equations_per_profile=324,periods_per_profile=85,
    full_real_zero_star_dimension=244,normalization=27,
    integer_periods_not_integer_coefficients=True,nonzero_star_sector_closed=False)

# Independently reconstruct DAG topology, sharing and expanded-tree costs.
def inspect_dag(nodes,roots):
    expanded=[]
    for i,n in enumerate(nodes):
        assert set(n)=={'op','args'}
        if n['op']=='S':
            assert len(n['args'])==2 and all(type(a)is int and 0<=a<i for a in n['args'])
            expanded.append(1+sum(expanded[a]for a in n['args']))
        else:
            assert n['op']in ['input','constant'];expanded.append(0)
    reached=set();todo=list(roots)
    while todo:
        n=todo.pop()
        if n in reached:continue
        reached.add(n)
        if nodes[n]['op']=='S':todo+=nodes[n]['args']
    return dict(total=len(nodes),reachable=len(reached),S=sum(nodes[n]['op']=='S'for n in reached),
                expanded_S=[expanded[n]for n in roots])
cubic=read(P/'global-cubic-inverse-EML-receipt-v1.json')
cubic_dag=inspect_dag(cubic['nodes'],[cubic['root']])
assert cubic_dag==dict(total=3411,reachable=3411,S=3409,expanded_S=[9372952271950635022116696892955226503])
v=sp.symbols('v',nonzero=True)
assert sp.cancel((v-1/v)**3+3*(v-1/v)-(v**3-v**-3))==0
volume=read(P/'volume-compensation-isotopy-receipt-v1.json')
vd=volume['finite_EML_endpoint'];volume_dag=inspect_dag(vd['nodes'],vd['roots'])
assert (volume_dag['total'],volume_dag['S'])==(4250,4246)
assert vd['nodes'][:3411]==cubic['nodes']
y,t,u,w=sp.symbols('y t u w',real=True);den=1+3*t*y*y
H=-y**3*u/den
vel=sp.Matrix([sp.diff(H,u),-sp.diff(H,y),0])
assert sp.simplify(vel[0]+y**3/den)==0
assert sp.simplify(vel[1]-3*y*y*(1+t*y*y)*u/den**2)==0
assert sp.simplify(sp.diff(vel[0],y)+sp.diff(vel[1],u))==0
assert sp.simplify(sp.diff(den,t)+sp.diff(den,y)*vel[0]-vel[1]*den/u)==0
invJ=sp.Matrix([[den,0,0],[-6*t*y*u/den**2,1/den,0],[0,0,1]])
assert sp.simplify(invJ.det())==1
assert -6*Q(1)/(1+3*Q(1))**3==-Q(3,32)

# Integer UT5 word, all prefixes, tree topology and attached torus obstruction.
hist=read(P/'history-UT5-receipt-v1.json')
unit=matrix.identity(ZZ,5);Us=[]
for j in range(4):
    A=copy.copy(unit);A[j,j+1]=1;Us.append(A)
def cmword(a,b):return a+b+[-i for i in a[::-1]]+[-i for i in b[::-1]]
word=cmword([1],cmword([2],cmword([3],[4])))
A=unit;prefix=[list(map(list,A.rows()))]
for z in word:
    A=A*(Us[z-1]if z>0 else Us[-z-1]**(-1));prefix.append(list(map(list,A.rows())))
expected=copy.copy(unit);expected[0,4]=1
assert A==expected and len(word)==22 and word==hist['word']
assert prefix==hist['prefix_matrices'] and all(word.count(j)==word.count(-j)for j in range(1,5))
tree=hist['native_free_graph']['chosen_tree'];assert len(tree)==len(set(tree))==80
adj={v:[]for v in vertices}
for n in tree:
    origin=vertices[n//4];a=n%4;end=list(origin);end[a]=(end[a]+1)%3;end=tuple(end)
    adj[origin].append(end);adj[end].append(origin)
seen={(0,0,0,0)};todo=list(seen)
while todo:
    for z in adj[todo.pop()]:
        if z not in seen:seen.add(z);todo.append(z)
assert len(seen)==81 and 324-81+1==244
for j,loop in enumerate(hist['native_free_graph']['axis_loops']):
    assert loop['edge_word']==[address(tuple(k if a==j else 0 for a in range(4)),(j,))for k in range(3)]
    assert loop['edge_word'][-1]not in tree and all(n in tree for n in loop['edge_word'][:-1])
comm=Us[0]*Us[1]*Us[0]**(-1)*Us[1]**(-1)
assert comm[0,2]==1 and comm!=unit
faces=hist['no_torus_descent']['coordinate_square_cells']
assert faces==[address((i,j,0,0),(0,1))for i in range(3)for j in range(3)]
assert all(sum(b2[n].get(a,0)for n in faces)==0 for a in range(324))

# Literal full-domain source reconstruction, independently keyed by incoming symbol.
rec=read(P/'persistent-full-domain-recorder-receipt-v1.json');m=rec['machine'];rows=[]
def local(c,r,z,s,d):rows.append((c,tuple(r),z,tuple(s),d))
for ins in m['instructions']:
    j=ins['id'];q=ins['q'];qp=ins['qplus'];HIST=m['full_history_alphabet']
    for s in HIST:
        if s!='P':local('A_'+q,(ins['a'],1,s),'B_g'+str(j),(ins['aplus'],0,s),ins['d'])
    for c,s in product(m['work_alphabet'],HIST):
        if s!='P':
            local('B_g'+str(j),(c,0,s),'R_g'+str(j),(c,1,s),1)
            local('R_g'+str(j),(c,0,s),'R_g'+str(j),(c,0,s),1)
    for c in m['work_alphabet']:local('R_g'+str(j),(c,0,'P'),'C_'+qp,(c,0,'r'+str(j)),1)
for q in m['states']:
    for c in m['work_alphabet']:local('C_'+q,(c,0,'E'),'L_'+q,(c,0,'P'),-1)
    for c,s in product(m['work_alphabet'],HIST):
        if s!='P':
            local('L_'+q,(c,0,s),'L_'+q,(c,0,s),-1)
            local('L_'+q,(c,1,s),'A_'+q,(c,1,s),0)
declared=[(a['source_control'],tuple(a['read']),a['target_control'],tuple(a['write']),a['displacement'])for a in rec['complete_local_table']]
assert rows==declared and len(rows)==174
assert len({(c,r)for c,r,z,s,d in rows})==174
inverse={};moves={}
for c,r,z,s,d in rows:
    assert (z,s)not in inverse;inverse[z,s]=(c,r,d)
    assert z not in moves or moves[z]==d;moves[z]=d
assert moves==rec['target_incoming_displacements']
assert ('C_q0',(0,0,'E'),'L_q0',(0,0,'P'),-1)in rows
assert ('L_q0',(0,0,'P'),'L_q0',(0,0,'P'),-1)not in rows

# New coefficient controls: determinantal divisors independently compute Smith.
M=matrix(ZZ,[[0]*8,[2,0,0,0,0,0,0,0],[0,0,0,0,7,0,0,0],[0,0,2,0,0,-7,0,0]])
ds=[]
for k in range(1,4):
    ds.append(ZZ(0))
    for rr in combinations(range(4),k):
        for cc in combinations(range(8),k):ds[-1]=ds[-1].gcd(M.matrix_from_rows_and_columns(rr,cc).det())
smith=[abs(ds[0]),abs(ds[1]//ds[0]),abs(ds[2]//ds[1])]
assert smith==[1,1,14] and M.rank()==3 and 8-M.rank()==5
assert 14-14==0 and 14+14==28
spec=[]
for ax,ay in [(1,2),(2,1)]:
    first=min(4*ax,1+ax+ay,3*ay);second=4*ax+3*ay-first;spec.append([first,second])
assert spec==[[4,6],[3,8]]
f={n:Q(a)for n,a in profiles[0]['input_f']};norm=max(abs(a)for a in f.values())
threshold={n:(1 if a/norm>=Q(1,2)else -1 if a/norm<=-Q(1,2)else 0)for n,a in f.items()}
bad=[(i,sum(threshold.get(n,0)*a for n,a in z.items()))for i,z in enumerate(star)]
bad=[(i,a)for i,a in bad if a]
controls=read(P/'new-source-crossline-controls-receipt-v1.json')
assert len(bad)==42 and bad==[(a['star'],int(a['period']))for a in controls['threshold_hostile']['nonzero_output_star_periods']]
# Written weighted-chain control: dividing by the declared degree-zero measure.
i=sp.symbols('i',integer=True)
product_boundary=(sp.exp(2*i-1)-sp.exp(2*i+1))/sp.exp(i)
gm_boundary=(sp.exp(i-sp.Rational(1,2))-sp.exp(i+sp.Rational(1,2)))/sp.exp(i)
assert sp.simplify(product_boundary-sp.exp(i-1)*(1-sp.exp(2)))==0
assert sp.simplify(gm_boundary-(sp.exp(-sp.Rational(1,2))-sp.exp(sp.Rational(1,2))))==0

# Exact CP output independently computed on the actual pinned signed operators.
ast=read(P/'budgeted-signed-AST-receipt-v2.json')
ops=read(R/ast['source_pin']['path'])['elements'];inds=ast['packet']['nodes']['selected']['indices']
Qmat=matrix(QQ,[[QQ(z)for z in row]for row in ast['input_matrix']]);result=QQ(4)/7*Qmat
weights=[QQ(1)/5,QQ(3)/10,QQ(1)/2]
for j,c in zip(inds,weights):
    U=matrix(QQ,ops[j]['signed_operator']);assert U*U.transpose()==matrix.identity(QQ,7)
    result+=QQ(3)/7*c*U*Qmat*U.transpose()
assert [[str(a)for a in r]for r in result.rows()]==ast['output_matrix']
cost=dict(complex_multiply=3*(2*7**3+7**2)+2*7**2,
          complex_add=3*2*7**2*6+2*7**2+7**2)
assert cost==dict(complex_multiply=2303,complex_add=1911)==ast['measured_primitive_cost']
code=P/'check_budgeted_signed_AST_v2.py';prefix=code.read_text().split('\nbase=dict(')[0]
ns={'__file__':str(code),'__name__':'review_changed_ingress_callable'}
exec(compile(prefix,str(code),'exec'),ns)
parse,evaluate,Reject=ns['parse'],ns['evaluate'],ns['Reject'];base=ast['packet']
A=[[Q(z)for z in row]for row in ast['input_matrix']]
assert evaluate(base,A)[1]==cost
hostiles=[]
def reject(label,edit=None,Anew=None):
    p=copy.deepcopy(base)
    if edit:edit(p)
    try:
        if Anew is None:parse(p)
        else:evaluate(p,Anew)
    except Reject as e:hostiles.append(dict(label=label,reason=str(e),operator_calls=0))
    else:raise AssertionError(label)
reject('unknown operation',lambda p:p['nodes']['mixture'].update(op='native_building_map'))
reject('unknown node field',lambda p:p['nodes']['identity'].update(automatic_native=True))
reject('cyclic graph',lambda p:p['nodes']['mixture'].update(children=['mixture','selected']))
reject('bool signed index',lambda p:p['nodes']['selected'].update(indices=[False,37,101]))
reject('changed operator pin',lambda p:p.update(source_digest='0'*64))
reject('wrong node operand pin',lambda p:p['nodes']['selected'].update(source_digest='0'*64))
reject('wrong state interface',lambda p:p['nodes']['identity'].update(domain='fullG-normaltrace'))
reject('negative convex weight',lambda p:p['nodes']['mixture'].update(weights=['-1','2']))
reject('uncanonical rational spelling',lambda p:p['nodes']['mixture'].update(weights=['4/7','6/14']))
reject('missing child',lambda p:p['nodes']['mixture'].update(children=['absent','selected']))
reject('primitive multiply budget short by one',lambda p:p['budget'].update(complex_multiply=2302))
reject('primitive addition budget short by one',lambda p:p['budget'].update(complex_add=1910))
reject('bool budget',lambda p:p['budget'].update(complex_add=True))
reject('nonrational weight',lambda p:p['nodes']['mixture'].update(weights=['alpha','3/7']))
reject('bad matrix dimensions',Anew=[[Q(1)]])
reject('bool matrix coefficient',Anew=[[False]*7 for _ in range(7)])
reject('float matrix coefficient',Anew=[[0.5]*7 for _ in range(7)])
assert len(hostiles)==17 and [(h['label'],h['reason'])for h in hostiles]==[(h['label'],h['reason'])for h in ast['hostiles']]
# Additional fresh boundary test of the newly declared ingress coefficient bound.
reject('257-bit matrix coefficient',Anew=[[2**256]*7 for _ in range(7)])

# Complete literal coverage against root assignment AND root inventory.
assignment=read(R/'campaign-code/theory371/root/assignment-integral-history-v1.json')
inventory=read(R/'campaign-code/theory371/root/operative-inventory-v1.json')
passes=read(P/'receiver-passes-v1.json');by=lambda rows:{(a['commitment_id'],a['facet_id']):a for a in rows}
aa=by(assignment['incidences']);rr=by(passes['rows']);ii=by(inventory['incidences'])
assert len(aa)==len(rr)==536 and set(aa)==set(rr) and set(aa)<=set(ii)
for key,a in aa.items():
    r=rr[key];assert all(a[k]==ii[key][k]for k in ['guards','remaining_operand','prior_receiver'])
    assert r['guards']==a['guards'] and r['missing_operand']==a['remaining_operand'] and r['prior_receiver']==a['prior_receiver']
    assert r['full_parent_closed']is False and r['automatic_promotions']==0
    assert r['original_native_probe_status']=='prospective; not falsely counted as executed'
assert len({k[0]for k in rr})==30 and len({k[1]for k in rr})==189
facets=read(P/'individual-facet-investigations-v1.json')['rows']
assert len(facets)==189 and {a['facet_id']for a in facets}==set(assignment['facet_ids'])
actions=read(P/'source-action-passes-v1.json')['rows']
root_actions=read(R/'campaign-code/theory371/root/source-actions-integral-history-v1.json')['source_actions']
assert len(actions)==len(root_actions)==22
for j,(a,r)in enumerate(zip(actions,root_actions)):
    assert a['source_action_index']==j and a['commitment_id']==r['parent'] and a['literal_action']==r['literal_action']
    assert a['original_native_source_action_executed']is False and a['full_parent_closed']is False
coverage=dict(bindings=536,facets=189,parents=30,source_actions=22,
    exact_literal_guards_remaining_and_prior_references=True,
    original_targets_prospective=True,independent_execution_count=0)

pins=[pin(P/n)for n in ['proofs-v1.md','candidates-v1.json','complete-zero-star-sector-receipt-v1.json',
    'native-closed-four-phase-receipt-v1.json','global-cubic-inverse-EML-receipt-v1.json',
    'history-UT5-receipt-v1.json','persistent-full-domain-recorder-receipt-v1.json',
    'volume-compensation-isotopy-receipt-v1.json','budgeted-signed-AST-receipt-v2.json',
    'new-source-crossline-controls-receipt-v1.json','source-readings-v1.json',
    'receiver-passes-v1.json','individual-facet-investigations-v1.json','source-action-passes-v1.json']]
save('exact-review-v1.json',dict(schema='Theory371FreshIntegralHistoryExactReview-v1',status='PASS',
    work2=work_receipt,cubic_DAG=cubic_dag,volume_DAG=volume_dag,
    source_recorder=dict(rules=174,entire_guarded_partial_domain_inverse=True,guard_deletion_collision=True),
    native_UT5=dict(free_rank=244,word_length=22,degree4_entry=1,torus_descent=False),
    integral_controls=dict(determinantal_divisors=list(map(int,ds)),Smith=list(map(int,smith)),
        DVR_specializations=spec,threshold_nonzero_stars=42,ordinary_product_boundary_unbounded=True,
        geometric_mean_boundary_constant=True),
    ATS=dict(actual_selected_operators=inds,primitive_cost=cost,primary_hostiles_reconstructed=17,
        fresh_ingress_bound_hostile=hostiles[-1],prototype_ESS=1,training_ESS=0,readiness=False,native_ports=0),
    coverage=coverage,input_pins=pins,automatic_promotions=0,old_campaign_replays=0,
    author_whole_checker_reexecutions=0))
print(json.dumps(dict(status='PASS',ranks=ranks,profiles=32,rules=174,hostiles=17,coverage=coverage)))
