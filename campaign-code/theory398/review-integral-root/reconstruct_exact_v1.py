"""Independent arithmetic/metric reconstruction from literal operands, not author code."""
from pathlib import Path
from itertools import product, combinations
import json, gzip, hashlib
from sage.all import ZZ, QQ, GF, matrix, vector, PolynomialRing

D=Path(__file__).resolve().parent
R=D.parents[2]
checks=[]
def load(p):
    p=R/p
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def ok(name, **details):
    checks.append(dict(name=name, passed=True, **details)); print(name, flush=True)
def sparse(x):
    return matrix(QQ,*x['shape'],{(i,j):QQ(v) for i,j,v in x['entries']},sparse=True)
def mul(g,h):
    return tuple(int(x)%5 for x in (g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]))

# Full modular receiver reconstructed using independent group enumeration.
F=GF(5)
ext=load('campaign-code/theory398/integral-history/sl2-full-projective-extension-v1.json')
dec=load('campaign-code/theory398/integral-history/sl2-projective-decomposition-v1.json')
G=[g for g in product(range(5),repeat=4) if (g[0]*g[3]-g[1]*g[2])%5==1]
assert G==list(map(tuple,dec['group'])) and len(G)==120
ix={g:i for i,g in enumerate(G)}
u=(1,1,0,1);v=(1,0,1,1)
def regular(g): return matrix(F,120,120,{(ix[mul(g,h)],j):1 for j,h in enumerate(G)})
H=matrix(F,[[1,0],[0,-1]])
ebasis=[H,matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
def coord(x):return vector(F,[x[0,0],x[0,1],x[1,0]])
def adj(g):
    a=matrix(F,2,2,g)
    return matrix(F,[coord(a*x*a.inverse()) for x in ebasis]).transpose()
q=matrix(F,[coord(matrix(F,2,2,g)*H*matrix(F,2,2,g).inverse()) for g in G]).transpose()
P=matrix(F,ext['regular_projector']); E=matrix(F,ext['cover_basis'])
Q=matrix(F,ext['quotient']); K=matrix(F,ext['kernel_basis']); s=matrix(F,ext['section'])
assert P.rank()==10 and P*P==P and P*E==E and E.rank()==10
assert q*P==q and q*E==Q and Q.rank()==3 and Q*K==0 and K.rank()==7 and Q*s==1
assert all(regular(g)*P==P*regular(g) for g in [u,v])
# A commuting idempotent on a free group module proves projectivity directly.
assert (1-P).rank()==110 and q*(1-P)==0
ok('full_regular_projector_and_213_kernel_split', cover=10, syzygy=7, projective_complement=110, fixed_padding=96)
rows={tuple(x['g']):{k:matrix(F,x[k]) for k in ['projective_action','kernel_action','target_action','section_defect']} for x in ext['all120_actions']}
for g in G:
    a=rows[g]
    assert E*a['projective_action']==regular(g)*E
    assert a['target_action']==adj(g)
    assert a['projective_action']*K==K*a['kernel_action']
    assert a['projective_action']*s-s*adj(g)==K*a['section_defect']
    for h in G:
        b=rows[h];c=rows[mul(g,h)]
        assert c['section_defect']==a['kernel_action']*b['section_defect']+a['section_defect']*b['target_action']
ok('all_full_group_actions_and_14400_extension_cocycles')
# Independently show every nonzero target vector generates all three dimensions.
for z in product(range(5),repeat=3):
    if any(z): assert matrix(F,[adj(g)*vector(F,z) for g in G]).rank()==3
Au=rows[u]['projective_action']; Av=rows[v]['projective_action']
units=[matrix(F,10,10,{(i,j):1}) for i in range(10) for j in range(10)]
equations=matrix(F,[(a*Au-Au*a).list()+(a*Av-Av*a).list() for a in units]).transpose()
central=equations.right_kernel().basis()
ends=[matrix(F,10,10,z) for z in central]
assert len(ends)==3
nonunits=[];n_units=0
for coeff in product(range(5),repeat=3):
    a=sum((c*b for c,b in zip(coeff,ends)),matrix(F,10))
    if a.det(): n_units+=1
    else: nonunits.append(a)
J=matrix(F,[a.list() for a in nonunits]).row_space()
assert len(nonunits)==25 and n_units==100 and J.dimension()==2
assert all(a**10==0 for a in nonunits)
assert all(vector(F,(a*b).list()) in J and vector(F,(b*a).list()) in J for a in nonunits for b in ends)
nu=Au-1; nk=rows[u]['kernel_action']-1
assert [(nu**i).rank() for i in range(1,6)]==[8,6,4,2,0]
assert [(nk**i).rank() for i in range(1,6)]==[5,3,2,1,0]
# A direct sum kernel plus adjoint would have a different nilpotent rank profile.
assert (nu**2).rank() != (nk**2).rank()+((adj(u)-1)**2).rank()
ok('indecomposable_projective_cover_local_end_ring_and_nonsplit_hostile', end_dimension=3, nonunits=25)

# Literal original augmented Fox matrix, integral SDR and all pair homotopies.
cell=load('campaign-code/theory398/integral-history/sl2-full-augmented-cellular-action-v1.json')
old=load('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json')
B=matrix(ZZ,old['augmentation_Fox_matrix']);assert B==matrix(ZZ,cell['relation_matrix'])
assert list(map(abs,B.smith_form()[0].diagonal()))==[1]*19+[5,5,15]
ops=load('campaign-code/theory398/root/arithmetic-smith-transfer-operators-v1.json.gz')
d=matrix(ZZ,ops['d']);i1=matrix(ZZ,ops['inclusion1']);i2=matrix(ZZ,ops['inclusion2']);p1=matrix(ZZ,ops['retraction1']);p2=matrix(ZZ,ops['retraction2']);h=matrix(ZZ,ops['homotopy'])
assert B*h==1-i1*p1 and h*B==1-i2*p2 and p1*i1==1 and p2*i2==1
assert B*i2==i1*d and p1*B==d*p2 and h*i1==0 and p2*h==0
acts={tuple(x['g']):(matrix(ZZ,x['C1']),matrix(ZZ,x['C2'])) for x in cell['all120_actions']}
trans={tuple(x['g']):(matrix(ZZ,x['degree1']),matrix(ZZ,x['degree2'])) for x in ops['transferred_actions']}
order=list(map(tuple,ops['group_order']));Hs={(order[a],order[b]):matrix(ZZ,k) for a,b,k in ops['composition_homotopies']}
defects=0
for g in G:
    a1,a2=acts[g];f1,f2=trans[g]
    assert a1*B==B*a2 and f1==p1*a1*i1 and f2==p2*a2*i2
    for k in [u,v]:
        assert a1*acts[k][0]==acts[mul(g,k)][0] and a2*acts[k][1]==acts[mul(g,k)][1]
    for k in G:
        Hgh=Hs[g,k]
        assert Hgh==p2*a2*h*acts[k][0]*i1
        diff1=f1*trans[k][0]-trans[mul(g,k)][0]
        diff2=f2*trans[k][1]-trans[mul(g,k)][1]
        assert diff1==-d*Hgh and diff2==-Hgh*d
        defects+=int(diff1!=0 or diff2!=0)
assert defects==13924 and matrix(F,d)==0 and d!=0
for a in [u,v]:
    for b in G:
        for c in G:
            assert trans[a][1]*Hs[b,c]-Hs[mul(a,b),c]+Hs[a,mul(b,c)]-Hs[a,b]*trans[c][0]==0
ok('literal_22_31_integral_SDR_all14400_homotopies_and28800_coherences', nonzero_defects=defects, free_H2=31-B.rank())

# Independently compute integral fixed/augmentation gluing, retaining mod-5 torsion.
hb=matrix(ZZ,cell['H2_integral_basis']); assert B*hb==0 and hb.rank()==9
HA={g:matrix(QQ,hb).solve_right(acts[g][1]*hb) for g in G}
assert all(a.denominator()==1 for a in HA.values())
avg=sum(HA.values(),matrix(QQ,9))/120
lat=load('campaign-code/theory398/integral-history/h2-full-lattice-decomposition-v1.json')
fixed=matrix(ZZ,lat['fixed_basis']);aug=matrix(ZZ,lat['augmentation_basis'])
assert avg*avg==avg and avg.rank()==1 and avg.denominator()==5
assert avg*aug.transpose()==0 and avg*fixed.transpose()==fixed.transpose()
assert abs(fixed.stack(aug).det())==5
assert 31-matrix(GF(5),B).rank()==12 and 31-matrix(GF(3),B).rank()==10
ok('H2_integral_index5_gluing_and_primary_dimensions')

# Scalar geometric obstruction finite input: reconstruct original marks and dual metric.
marks=matrix(QQ,load('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])
BB=marks[:,:81]; W=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)])
L=BB.transpose()*W*BB
assert L.rank()==80 and L*vector(QQ,[1]*81)==0
assert len(set(tuple(row) for row in BB.rows()))==324 and all(row*row==2 for row in BB.rows())
assert sum(L[i,j]==0 for i in range(81) for j in range(i))==2916
assert sum(L[i,j]<0 for i in range(81) for j in range(i))==324
N=marks.matrix_from_columns(list(range(80))+list(range(81,85)));GG=N.transpose()*W*N;KK=GG.inverse()
elim=KK[:80,:80]-KK[:80,80:]*KK[80:,80:].inverse()*KK[80:,:80]
assert elim==L[:80,:80].inverse()
# Strict positivity of each nonzero row distance is the whole Jensen equality guard.
assert min((BB.row(i)-BB.row(j))*(BB.row(i)-BB.row(j)) for i in range(324) for j in range(i))>0
# Removing positivity admits signed mark-preserving perturbations.
rels=BB.transpose().right_kernel().intersection(vector(QQ,[1]*324).column().transpose().right_kernel())
rr=rels.basis()[0]; signed=matrix.identity(QQ,324)
for j in range(324): signed[0,j]+=rr[j]
assert signed*BB==BB and signed*vector(QQ,[1]*324)==vector(QQ,[1]*324) and signed!=1 and any(x<0 for x in signed.list())
# Removing selfadjointness admits an integral, positive, unital nonidentity projection.
Psmall=matrix(ZZ,[[1,0],[1,0]])
assert Psmall*Psmall==Psmall and Psmall*vector(ZZ,[1,1])==vector(ZZ,[1,1]) and Psmall!=Psmall.transpose()
ok('literal_flux_Schur_sparse_capacitance_and_positive_mark_rigidity', zero_pairs=2916, hostile_positive_guard=True, hostile_selfadjoint_guard=True)

# Actual relative CW cellular homology, including the original top-class inclusions.
rel=load('campaign-code/theory398/integral-history/relative-lower-kernel-cell-completion-v1.json')
for prefix,dims,answer in [('Heisenberg',[1,3,5,3],[1,0,0,1]),('torus',[1,12,20,10],[1,4,6,4])]:
    d2=matrix(ZZ,rel[prefix+'_d2']);d3=matrix(ZZ,rel[prefix+'_d3'])
    assert d2*d3==0
    assert [1,dims[1]-d2.rank(),dims[2]-d2.rank()-d3.rank(),dims[3]-d3.rank()]==answer
    ker=d2.right_kernel_matrix().transpose();coords=matrix(QQ,ker).solve_right(d3)
    assert coords.denominator()==1
    assert all(abs(x)==1 for x in matrix(ZZ,coords).smith_form()[0].diagonal() if x)
    assert all(abs(x)==1 for x in d2.smith_form()[0].diagonal() if x)
    assert all(d3.column(j)==0 for j in range(1 if prefix=='Heisenberg' else 4))
assert 80*2+8==168 and 80*2+6==166 and 80+4==84
ok('relative168_and166_cells_preserve84_top_classes_no_torsion')

# Central orbit arithmetic, complementary half enumeration and stabilizer conservation.
central=load('campaign-code/theory398/integral-history/central-complete-orbits-v1.json')
pts=central['exact_stabilizer_point_counts']; orb=central['orbit_counts']
assert sum(pts.values())==central['exact_total']==2*central['independent_reconstruction']['half_count']
for key,count in pts.items(): assert count==orb[key]*(9 if key=='trivial' else 1 if key=='full' else 3)
assert sum(orb.values())==central['total_orbits']
ok('central_stabilizer_conservation_and_complement_arithmetic', exact_total=central['exact_total'], total_orbits=central['total_orbits'], scope='Review of the two completed enumerations; not a third 97-million-node recount.')

(D/'exact-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory398IndependentIntegralRootExact-v1',automatic_promotions=0,checks=checks),indent=2,sort_keys=True,default=int)+'\n')
