"""Independent30-torus chains, local intersection signs and exact lattices.

No native phase/period/integral producer imports. Sage is used only for
independent integer Smith forms and exact algebraic roots/period field.
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product, permutations
from fractions import Fraction as F
import json
from sage.all import Matrix, ZZ, QQbar, QQ, PolynomialRing, CyclotomicField

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
PIN_PATHS=['apoly/theory358_periods.py','apoly/theory348_integral.py',
    'campaign-code/theory358/periods/boundary-tori-before-constructor.json',
    'campaign-code/theory358/periods/primary-download-pins.json',
    'campaign-code/theory358/periods/1005.1733-logical.txt',
    'campaign-code/theory358/periods/1803.08068-logical.txt']
pins={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in PIN_PATHS}
G=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(G)}
AX={d:list(combinations(range(4),d)) for d in range(5)}
TRIPLES=list(combinations(range(5),3));ROOT_VERTEX=79

def address(v,axes):return len(AX[len(axes)])*VI[tuple(v)]+AX[len(axes)].index(tuple(axes))
def decode(d,a):return G[a//len(AX[d])],AX[d][a%len(AX[d])]
def boundary(d,chain):
    out={}
    for a,c in chain.items():
        v,axes=decode(d,a)
        for k,axis in enumerate(axes):
            upper=list(v);upper[axis]=(upper[axis]+1)%3
            face=tuple(i for i in axes if i!=axis)
            for origin,coefficient in [(upper,c*(-1)**k),(v,-c*(-1)**k)]:
                key=address(origin,face);out[key]=out.get(key,0)+coefficient
    return {k:v for k,v in out.items() if v}
def determinant(rows):
    out=0
    for perm in permutations(range(3)):
        inversions=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        out+=(-1)**inversions*rows[0][perm[0]]*rows[1][perm[1]]*rows[2][perm[2]]
    return out

def chain_from_dual_intersections(I,sheet):
    j,ell=[i for i in range(5) if i not in I]
    # Limiting phases theta_r=t_r-t_0 plus eta shift for ell.
    rows=[[int(r==a)-int(a==0) for a in I] for r in range(1,5)]
    minors=[determinant([row for q,row in enumerate(rows) if q!=r]) for r in range(4)]
    chain={};intersections=[]
    for missing in range(4):
        if not minors[missing]:continue
        face_axes=tuple(a for a in range(4) if a!=missing)
        for v in G:
            # A native face lies at (v_r+1/2)/3. Its other coordinates
            # at the dual-edge intersection are (v_a+1)/3.
            theta=[F(x+1,3) for x in v];theta[missing]=F(2*v[missing]+1,6)
            value=theta[ell-1] if j==0 else theta[ell-1]-theta[j-1]
            target=F(2*sheet+1,6)
            if (value-target).denominator==1:
                key=address(v,face_axes);chain[key]=minors[missing]
                intersections.append([key,minors[missing]])
    assert boundary(3,chain)=={}
    return chain,intersections

def top_coordinates(chain):
    # Independent tensor homotopy potential in the completed torus. It is
    # used only to compute coordinates, never exposed as a retained filler.
    potential=[0]*81
    for a,c in chain.items():
        v,axes=decode(3,a);missing=next(i for i in range(4) if i not in axes)
        if any(v[i]!=2 for i in range(missing)):continue
        for positions in product(range(3),repeat=missing):
            for step in range(v[missing]):
                origin=list(v);origin[:missing]=positions;origin[missing]=step
                potential[VI[tuple(origin)]]+=(-1)**missing*c
    result=[potential[i]-potential[ROOT_VERTEX] for i in range(81) if i!=ROOT_VERTEX]
    result += [sum(c for a,c in chain.items() if decode(3,a)[1]==axes and all(decode(3,a)[0][r]==2 for r in axes)) for axes in AX[3]]
    return result

basis=[boundary(4,{i:1}) for i in range(81) if i!=ROOT_VERTEX]
for axes in AX[3]:
    basis.append({address(v,axes):1 for v in G if all(v[a]==0 for a in range(4) if a not in axes)})
assert len(basis)==84
def reconstruct(coefficients):
    out={}
    for chain,c in zip(basis,coefficients):
        for a,v in chain.items():out[a]=out.get(a,0)+c*v
    return {k:v for k,v in out.items() if v}

chains=[];coordinates=[];labels=[]
point_checks=[];ring=PolynomialRing(QQbar,'h');h=ring.gen();eta=QQbar.zeta(6)
for I in TRIPLES:
    for sheet in range(3):
        chain,_=chain_from_dual_intersections(I,sheet)
        co=top_coordinates(chain);assert reconstruct(co)==chain
        chains.append(chain);coordinates.append(co);labels.append([list(I),sheet])
        # New rational phases differ from the port fixture and cover infinity.
        turns=[F(1,6),F(1,3),F(5,6)];epsilon=QQ(1)/5
        j,ell=[i for i in range(5) if i not in I]
        Z={j:QQbar(1)};zeta=QQbar.zeta(6)
        for i,t in zip(I,turns):Z[i]=epsilon*zeta**int(6*t)
        s=1+sum(Z[i]**3 for i in I)
        roots=(h**3-s).roots(multiplicities=False)
        candidates=[r for r in roots if r.real()>0 and r.real()**2>3*r.imag()**2]
        assert len(candidates)==1
        Z[ell]=eta**(1+2*sheet)*candidates[0]
        assert sum(Z[i]**3 for i in range(5))==0 and all(Z[i]!=0 for i in range(5))
        affine=[Z[i]/Z[0] for i in range(1,5)]
        assert 1+sum(z**3 for z in affine)==0
        point_checks.append({'stratum':list(I),'sheet':sheet,'infinity':0 in I,
            'turns':list(map(str,turns)),'radius':'1/5','projective_and_affine_equations_exact':True})

mat=Matrix(ZZ,84,30,lambda i,j:coordinates[j][i])
D,U,V=mat.smith_form();assert U*mat*V==D
smith=[abs(D[i,i]) for i in range(30) if D[i,i]]
assert smith==[1]*24
cell_matrix=Matrix(ZZ,324,30,lambda i,j:chains[j].get(i,0))
Dcell,Ucell,Vcell=cell_matrix.smith_form();assert Ucell*cell_matrix*Vcell==Dcell
assert [abs(Dcell[i,i]) for i in range(30) if Dcell[i,i]]==[1]*24

# Exact analytic period matrix: Laurent constants modulo cube powers.
K=CyclotomicField(6);root=K.gen();period_rows=[]
for J in TRIPLES:
    j,ell=[i for i in range(5) if i not in J]
    for power in range(3):
        row=[]
        for I,sheet in [(tuple(I),s) for I,s in labels]:
            if power==0:
                row.append(K(determinant([[int(r==a)-int(j==a) for a in I] for r in J])))
            else:
                row.append(root**(power*(1+2*sheet)) if I==J else K(0))
        period_rows.append(row)
period_matrix=Matrix(K,period_rows);assert period_matrix.rank()==24
assert period_matrix*mat.right_kernel_matrix().transpose()==0
known_coordinate_checks=[]
for i,(I,sheet) in enumerate(labels):
    if 0 not in I:
        axis=next(r for r in range(1,5) if r not in I)-1
        known_coordinate_checks.append({'stratum':I,'sheet':sheet,
            'ambient_log_periods':coordinates[i][-4:],'missing_axis':axis})
assert len(known_coordinate_checks)==12

deck_checks=0
for i,(I,sheet) in enumerate(labels):
    j,ell=[q for q in range(5) if q not in I]
    for axis in range(4):
        moved={}
        for a,c in chains[i].items():
            v,axes=decode(3,a);v=list(v);v[axis]=(v[axis]+1)%3;moved[address(v,axes)]=c
        changed=(sheet+int(axis==ell-1)-int(j!=0 and axis==j-1))%3
        target=labels.index([I,changed]);assert moved==chains[target]
        deck_checks+=1

assert all(sha256((ROOT/p).read_bytes()).hexdigest()==v for p,v in pins.items())
packet={'schema':'Theory358IndependentSNCTorusReconstruction-v1','pins':pins,
    'actual_algebraic_points_checked':point_checks,
    'actual_points':30,'infinity_points':18,'closed_native_chains':30,
    'native_chain_reconstruction_equations':30*324,'native_coordinate_matrix_shape':[84,30],
    'native_coordinate_rank':24,'native_coordinate_smith_factors':list(map(int,smith)),
    'cell_matrix_rank':24,'cell_matrix_smith_factors':[1]*24,
    'smith_transformation_identities_checked':True,
    'primitive_integral_submodule':'PASS inside literal retained Z3, since Smith factors1 in C3 and ker(d3) primitive',
    'exact_normalized_period_matrix_field':'Q(eta),eta=exp(pi*i/3)',
    'period_matrix_shape':[30,30],'period_matrix_rank':24,'period_matrix_kills_native_column_relations':True,
    'known_coordinate_tori_checked':known_coordinate_checks,'deck_generator_checks':deck_checks,
    'source_top_weight_boundary':'Geometric Leray-torus identification with the dual of rational Gr_W6 H3 uses SNC/weight-spectral-sequence premises separately. Rank24 alone is not a weight map or integral MHS split.',
    'full84_period_basis':False,'remaining_lower_weight_rank':60,'original_C4_added':0,
    'standard_Milnor_Pham_chain_cast_into_X':False,'imports_native_producers':False,
    'automatic_promotions':0,'conclusion':'PASS actual charts, intersection signs,30-cycle rank24 primitive lattice and exact period family'}
(OUT/'period-reconstruction.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
(OUT/'period-coordinate-matrix.json').write_text(json.dumps({'labels':labels,'columns':coordinates,'primitive_rank':24,'smith_factors':[1]*24},indent=2)+'\n')
print(json.dumps({'conclusion':packet['conclusion'],'rank':24,'smith':[1]*24,'deck_checks':deck_checks,'actual_points':30,'infinity_points':18},indent=2))
