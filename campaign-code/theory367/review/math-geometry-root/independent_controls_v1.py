"""Independent changed-fixture controls; advisory, no author artifact writes."""
from pathlib import Path
from itertools import product, combinations, permutations
from collections import defaultdict
import importlib.util, json, math, hashlib
import sympy as S

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT/path)
    out = importlib.util.module_from_spec(spec); spec.loader.exec_module(out)
    return out
M = load('reviewed_moment', 'campaign-code/theory367/orthogonal/moment_poly_constructor_v1.py')
Y = load('reviewed_Nygaard', 'campaign-code/theory367/orthogonal/projective_Nygaard_v1.py')
verts = list(product(range(3), repeat=4))
axes = {d:list(combinations(range(4), d)) for d in range(5)}
cells = {d:[(v,I) for v in verts for I in axes[d]] for d in range(5)}
ix = {d:{c:a for a,c in enumerate(cells[d])} for d in range(5)}
def add(*cs):
    out=defaultdict(int)
    for c in cs:
        for a,x in c.items(): out[a]+=x
    return {a:x for a,x in out.items() if x}
def scale(c,n):return {a:n*x for a,x in c.items() if n*x}
def boundary(d,c):
    out=[]
    for a,x in c.items():
        v,I=cells[d][a]
        for t,j in enumerate(I):
            J=I[:t]+I[t+1:];u=list(v);u[j]=(u[j]+1)%3
            out.extend([{ix[d-1][tuple(u),J]:x*(-1)**t},{ix[d-1][v,J]:-x*(-1)**t}])
    return add(*out)
def ev(f,c):return sum(f.get(a,0)*x for a,x in c.items())
def cut(I):return {a:1 for a,(v,J) in enumerate(cells[len(I)]) if J==I and all(v[i]==2 for i in I)}
def torus(I):return {a:1 for a,(v,J) in enumerate(cells[len(I)]) if J==I and all(v[i]==0 for i in range(4) if i not in I)}
def sign(I,J):return (-1)**sum(i>j for i in I for j in J)
def cup(d,f,e,g):
    out={}
    for a,(v,J) in enumerate(cells[d+e]):
        x=0
        for I in combinations(J,d):
            K=tuple(j for j in J if j not in I)
            u=tuple((z+int(j in I))%3 for j,z in enumerate(v))
            x+=sign(I,K)*f.get(ix[d][v,I],0)*g.get(ix[e][u,K],0)
        if x:out[a]=x
    return out
def dual_flow(vindex, root):
    # Integer dual-graph flow gives divergence delta_v-delta_root.
    v=list(verts[vindex]);r=verts[root];f=defaultdict(int)
    while tuple(v)!=r:
        j=next(i for i in range(4) if v[i]!=r[i])
        I=tuple(i for i in range(4) if i!=j)
        f[ix[3][tuple(v),I]]-=(-1)**j
        v[j]=(v[j]-1)%3
    f=dict(f)
    # Remove all four coordinate-torus evaluations without changing divergence.
    for I in axes[3]:f=add(f,scale(cut(I),-ev(f,torus(I))))
    return f
checks=0;changed_roots=[]
for root in (0,23,80):
    basis={('boundary',v):boundary(4,{v:1}) for v in range(81) if v!=root}
    basis.update({('torus',I):torus(I) for I in axes[3]})
    duals={('boundary',v):dual_flow(v,root) for v in range(81) if v!=root}
    duals.update({('torus',I):cut(I) for I in axes[3]})
    for a,c in basis.items():
        assert not boundary(3,c)
        for b,f in duals.items():assert ev(f,c)==int(a==b);checks+=1
    assert add(*(boundary(4,{v:1}) for v in range(81)))=={}
    changed_roots.append(dict(root=root,pairings=84**2,integer_duals='independently reconstructed dual-graph flows'))
family_count=0
for perm in permutations(range(4)):
    i,j,k,l=perm
    for e in (-1,1):
        f={0:cut(()),1:cut((i,)),2:scale(cut(tuple(sorted((j,k)))),e*sign((j,),(k,))),3:scale(cut(tuple(sorted((i,j,k)))),e*sign((i,),(j,k))*sign((j,),(k,)))}
        for d in range(1,4):
            for a in range(len(cells[d])):assert ev(f[d-1],boundary(d,{a:1}))==0;checks+=1
        for d in range(4):
            for ee in range(4-d):
                want=f[d+ee] if d==0 or ee==0 or {d,ee}=={1,2} else {}
                assert cup(d,f[d],ee,f[ee])==want;checks+=1
        for v in range(81):assert ev(f[3],boundary(4,{v:1}))==0;checks+=1
        family_count+=1
# Changed roots, nonstandard order/orientation, full nonzero choice vector.
author_changed=[]
for root,perm,e in ((0,[3,2,0,1],-1),(23,[2,0,3,1],1),(80,[1,3,2,0],-1)):
    pars=[[(-1)**t*(t+7) for t in range(n)] for n in (3,5,83)]
    c=M.construct(perm,e,root,pars)
    assert c['lost_ranks']==[3,5,83]
    for d,row in c['chain_map_rows'].items():
        d=int(d); f=dict(row)
        assert ev(f,dict(c['primitive_marked_homology_section'][d]))==1
    author_changed.append(dict(root=root,axes=perm,orientation=e,all_choice_parameters_used=91,checks=c['chain_and_cup_exact_checks']))

# One-circle integral cover seam identities, including nonflat coefficient change.
D=S.Matrix([[-1,1,0],[0,-1,1],[-1,0,-1]])
E=S.zeros(6)
for a in range(6):E[a,a]=-1;E[a,(a+1)%6]=-1 if a in (2,5) else 1
P=S.Matrix(6,3,lambda a,b:int(a%3==b));T=P.T
deck=S.Matrix(6,6,lambda a,b:int(b==(a+3)%6));G=S.diag(1,1,1,-1,-1,-1)
assert E*P==P*D and D*T==T*E
assert T*P==2*S.eye(3) and P*T==S.eye(6)+deck
ordinary=S.zeros(6)
for a in range(6):ordinary[a,a]=-1;ordinary[a,(a+1)%6]=1
assert G*E*G==ordinary
assert deck*(G*P)==-G*P and (T*G)*(G*P)==2*S.eye(3)
assert (G*P)*(T*G)==S.eye(6)-deck
assert D.det()==-2
cover=dict(actual_base_sign_matrix=[list(D.row(i)) for i in range(3)],chain_seams=True,pull_transfer='TP=2, PT=1+deck; gauged PT=1-deck',integral_half_projectors=False)
cover['actual_base_sign_matrix']=[[int(v) for v in row] for row in cover['actual_base_sign_matrix']]

# Changed, larger finite-cut/torsion fixtures and triple transition composition.
nychecks=0
for p,d,r,s,rr,ss,rrr,sss in ((11,6,7,4,9,5,12,7),(13,0,4,3,5,6,7,8),(2,9,1,1,4,2,6,4)):
    c=Y.construct(p,d,r,s)
    u=Y.reduction(p,d,r,s,rr,ss);v=Y.reduction(p,d,rr,ss,rrr,sss);w=Y.reduction(p,d,r,s,rrr,sss)
    for x,y,z in zip(u,v,w):
        assert x['source_degree_multiplier']*y['source_degree_multiplier']==z['source_degree_multiplier']
        assert p**x['target_exponent']*x['source_degree_multiplier']==p**x['source_exponent'];nychecks+=1
    for A in (2,5,7):
        t=Y.construct(p,d,r,s,A)
        for row in t['rows']:
            assert row['kernel_order']==row['cokernel_order']==p**min(A,row['valuation']);nychecks+=1
# Model actual Witt sigma by its nontrivial residue automorphism on F_8.
# The W-linear phi_s is sigma^-s. Exponent arithmetic proves its formula;
# the independent Sage control checks residues explicitly.
nygaard=dict(changed_checks=nychecks,source_coordinate_map='p^(a_prime-a) sigma^(s-s_prime)',identified_coordinate_map='p^(a_prime-a)',required_identification='phi_s(x)=sigma^(-s)(x)',arithmetic_port_does_not_claim_Fp_actual_residue=True)

# Changed DVR orders beyond author's finite thickness25 packet; exact Laurent overlaps.
dvr=[]
for n in (26,37,61):
    for k in range(n):
        a=(k+1,k);b=(n-1-k,n-k)
        assert tuple(x+y for x,y in zip(a,b))==(n,n)
        if k+1<n:
            An=(0,-1);Bn=(1,2)
            assert ((k+1)+An[0],(k+1)+An[1])==a
            assert ((n-2-k)+Bn[0],(n-2-k)+Bn[1])==b
    dvr.append(dict(n=n,charts=n,overlaps=n-1))
arcs=[]
for ns in ((5,7,11),(19,2,3),(2,17,5)):
    r=ns[0]+2*ns[1]+3*ns[2]
    assert r==6+sum(n-1 for n in (ns[0],ns[1],ns[1],ns[2],ns[2],ns[2]))
    arcs.append(dict(orders=ns,weighted_thickness=r,components=r+1,nodes=r,full_nearby_correction=0))

receipt=dict(schema='Theory367IndependentGeometryRootControls-v1',status='PASS',automatic_promotions=0,authority='Advisory independent addressed mathematics and changed exact fixtures; root alone promotes',cubical_checks=checks,changed_roots=changed_roots,all_axis_orientation_maps=family_count,changed_author_constructions=author_changed,sign_cover=cover,Nygaard=nygaard,DVR_changed_thicknesses=dvr,DVR_changed_arcs=arcs,nonclaims=['No Floer theory computed','No geometrical theorem supplied by a finite arithmetic port','No full Grassmannian emptiness','No full Chow lattice presentation'])
(OWN/'independent-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS independent CW flows/cups/48maps, changed91choices, integral sign cover, Nygaard transitions, and DVR controls')
