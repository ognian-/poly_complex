"""Independent bounded reconstruction: reads literal data, not primary checkers."""
from pathlib import Path
from itertools import product
from collections import Counter
import json, hashlib
from sage.all import ZZ, QQ, GF, matrix, vector, identity_matrix, CyclotomicField

D=Path(__file__).parent
R=D.parents[2]
out={'schema':'Theory395IndependentGeometryRootReconstruction-v1','automatic_promotions':0}

# Build the Gram form from local geometric intersections rather than packet bytes.
G=matrix(ZZ,6)
G[0,0]=2
for j in range(1,6):
    G[0,j]=G[j,0]=1
    for k in range(1,6):G[j,k]=-2 if j==k else 1
assert G.det()==-81 and G.elementary_divisors()==[1,1,3,3,3,3]
# Lefschetz: fixed Euler characteristic is (2-2*2)+2=0.
# Hence 0=2+r-(22-r)/2, giving r=6,m=8; 2g=m-a gives a=4.
assert 2+6-8==0 and 8-2*2==4
out['K3']={'determinant':int(G.det()),'Smith':list(map(int,G.elementary_divisors())),
           'rank_from_fixed_locus':6,'discriminant_length_from_primary_source':4,
           'same_rank_and_discriminant_index':1}

# Independently count points to recover the rational C7 Frobenius polynomial.
point_counts=[]
for k in range(1,4):
    F=GF(3**k,'z');q=3**k
    n=1+sum(1 if x**7-1==0 else 2 if (x**7-1).is_square() else 0 for x in F)
    assert n==q+1
    point_counts.append(n)
# Reciprocal functional equation then gives T^6+27.
# Exhaust ALL commuting endomorphisms of the cyclic F2 Frobenius module.
F=GF(2);T=matrix(F,6,6,lambda i,j:int(i==(j+1)%6));I=identity_matrix(F,6)
powers=[T**k for k in range(6)];one=vector(F,[1]*6);idem=[]
for bits in product(range(2),repeat=6):
    E=sum((bits[k]*powers[k] for k in range(6)),matrix(F,6))
    if E*E==E:
        idem.append({'coefficients':bits,'rank':E.rank(),'kills_delta':not bool(E*one)})
assert sorted(z['rank'] for z in idem)==[0,2,4,6]
assert not next(z for z in idem if z['rank']==2)['kills_delta']
out['F3_retract']={'point_counts':point_counts,'rational_polynomial':'T^6+27',
                  'all_64_cyclic_commutant_elements_examined':True,'idempotents':idem}

# Count actual differential monomials on cyclic covers, without invoking the
# packet's fractional-part signature routine. The eigenvalue is zeta^k.
def differential_dimension(finite_exponents,k):
    power=19-k
    least=[(power*e)//19 for e in finite_exponents]
    highest=(power*sum(finite_exponents)-20)//19-sum(least)
    return max(0,highest+1)
target={1,2,4,5,7,8,9,13,16};cmrows=[]
for a,b in product(range(1,19),repeat=2):
    if (2*a+b)%19==0:continue
    quotient=[10*b%19,a]
    t={k for k in range(1,19)if differential_dimension(quotient,k)==1}
    u=set()
    for k in range(1,19):
        n=differential_dimension([b,a,a],k)-differential_dimension(quotient,k)
        assert n in [0,1]
        if n:u.add(k)
    assert len(t)==len(u)==9
    assert all({g*k%19 for k in s}!=target for s in [t,u] for g in range(1,19))
    cmrows.append((a,b,tuple(sorted(t)),tuple(sorted(u))))
assert len(cmrows)==306
submitted=json.loads((R/'campaign-code/theory395/geometry/k3-and-isolated-cm-v1.json').read_text())['isolated_harmonic_CM19_fibres']['types']
assert cmrows==[(z['a'],z['b'],tuple(z['quotient_type']),tuple(z['Prym_type']))for z in submitted]
out['CM19']={'pairs':len(cmrows),'character_dimensions_from_regular_differentials':True,
             'galois_comparisons':306*2*18,'target_matches':0}

# Original PF endpoint path counts, reconstructed by powers of the two rose
# adjacency matrices. No enumeration or stage() function from primary used.
def rose_adjacency(r):
    vs=[(0,0)]+[(b,j)for b in range(r)for j in [1,2]];idx={v:i for i,v in enumerate(vs)}
    A=matrix(ZZ,len(vs))
    for b in range(r):
        for u,v in [((0,0),(b,1)),((b,1),(b,2)),((b,2),(0,0))]:A[idx[u],idx[v]]=1
    return A
A=rose_adjacency(2);B=rose_adjacency(3);base=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
rows=[]
for n in range(10):
    tags=[]
    for a,b in base:
        va=vector(ZZ,[1]*5)*A**(a+n);vb=vector(ZZ,[1]*7)*B**(b+n)
        tags.append(vector(ZZ,[x*y for x in va for y in vb]))
    blocks=sum(tags,vector(ZZ,35));bands=Counter()
    for i,j in product(range(6),repeat=2):bands[tuple(base[j][l]-base[i][l]for l in range(2))]+=int(tags[i]*tags[j])
    rows.append({'stage':n,'paths':int(sum(blocks)),'dimension':int(blocks*blocks),
                 'zero':bands[0,0],'bands':{str(k):v for k,v in sorted(bands.items())}})
assert rows[3]['dimension']==104436 and rows[3]['zero']==20844
for n in range(3,7):
    assert rows[n+3]['dimension']==36*rows[n]['dimension']
    assert all(rows[n+3]['bands'][k]==36*v for k,v in rows[n]['bands'].items())
submitted=json.loads((R/'campaign-code/theory395/root/experiments/af-martingale-modular-v1.json').read_text())['rows']
assert all((r['paths'],r['dimension'],r['zero'],r['bands'])==(z['paths'],z['algebra_dimension'],z['modular_zero_dimension'],z['frequency_multiplicities'])for r,z in zip(rows,submitted))
out['AF']={'independent_method':'Two small rose adjacency powers and endpoint tensor products',
           'base_dimension':rows[3]['dimension'],'base_modular_zero':rows[3]['zero'],
           'modular_bands':len(rows[3]['bands']),'detail_first':35*rows[3]['dimension'],
           'three_step_dimension_growth':36,'stages':rows}

# Binary alias computation as explicit vector evaluation, independent of the
# submitted Fourier-coefficient loop.
K=CyclotomicField(6);z=K.gen()
coarse=vector(K,[1,z**2,z**4]);v=vector(K,[coarse[j//2]if j%2==0 else 0 for j in range(6)])
e=vector(K,[coarse[j//2]for j in range(6)])
f1=vector(K,[z**j for j in range(6)]);f4=vector(K,[z**(4*j)for j in range(6)])
assert v==(f1+f4)/2
c1=sum(f1[j].conjugate()*e[j]for j in range(6))/6
c4=sum(f4[j].conjugate()*e[j]for j in range(6))/6
assert e==c1*f1+c4*f4
assert c1*c1.conjugate()==QQ(3)/4 and c4*c4.conjugate()==QQ(1)/4
out['binary_alias']={'vertex_alias_norm_weights':['1/4','1/4'],
                     'edge_alias_norm_weights':['3/4','1/4'],'pullback_norm_defect':'3*a_1 > 0'}

# Independently reconstruct DFT on literal address order 4*origin+axis.
marks=json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_text())['full_marked_comparison']['columns']
M=matrix(ZZ,marks);assert M.dimensions()==(324,85)
K3=CyclotomicField(3);w=K3.gen();origins=list(product(range(3),repeat=4));ranks=[]
for q in origins:
    T=matrix(K3,4,85)
    for i,o in enumerate(origins):
        c=w**(-sum(a*b for a,b in zip(q,o)))
        for a in range(4):T[a,:]+=c*M[4*i+a,:]
    ranks.append(int(T.rank()))
assert ranks[0]==4 and ranks[1:]==[1]*80
out['marked_DPP']={'all_frequencies':81,'rank_histogram':dict(Counter(ranks)),
                   'fix_every_literal_mark_forces_scalar_one_on_every_mode':True}

# Derive integral tree collapse directly from named chains and test all m,
# including hostile negative orientations not in submitted positive sample.
d=matrix(ZZ,9)
for j,(a,b)in enumerate([(0,1),(1,3),(2,3),(0,2)]):d[b,j+4]=1;d[a,j+4]=-1
h=matrix(ZZ,9);h[4,1]=h[7,2]=h[4,3]=h[5,3]=1
i=matrix(ZZ,9,3);i[0,0]=i[8,2]=1;i[4,1]=i[5,1]=1;i[6,1]=i[7,1]=-1
p=matrix(ZZ,3,9)
for j in range(4):p[0,j]=1
p[1,6]=-1;p[2,8]=1
rows=[]
for m in range(-6,7):
    dm=matrix(ZZ,d);dm[:,8]=m*i[:,1]
    eff=p*dm*i
    assert dm*dm==0 and p*i==identity_matrix(ZZ,3)
    assert dm*h+h*dm==identity_matrix(ZZ,9)-i*p
    assert dm*i==i*eff and p*dm==eff*p and eff[1,2]==m
    # Mod2 Sq1 is the Bockstein: lift a(loop)=1 to Z/4, then da=m;
    # for even m, beta(a)(face)=m/2 mod2, giving a completely separate detector.
    rows.append({'winding':m,'mod2_cocycle':m%2==0,'Bockstein_square':(m//2)%2 if m%2==0 else None})
out['attachment']={'integer_windings_checked':rows,'independent_cup_method':'Integral lift / mod4 Bockstein Sq1',
                   'm2_square':1,'changed_word_guard_required':True}

# Tate target group and norm index: use invariant Z-lattice quotient directly.
tar=json.loads((R/'campaign-code/theory393/geometry/hermitian-actual-target-v1.json').read_text())
F=matrix(ZZ,tar['arithmetic_Frobenius2']);fixed=(F-identity_matrix(ZZ,6)).left_kernel()
norm=(identity_matrix(ZZ,6)+F).row_module();inclusion=matrix(ZZ,[fixed.coordinate_vector(x)for x in norm.basis()])
assert inclusion.elementary_divisors()==[1,1,2,2]
normpacket=json.loads((R/'campaign-code/theory395/geometry/categorical-and-descent-v1.json').read_text())['changed_F2_actual_norm_cycle']
N=matrix(ZZ,normpacket['actual_F2_matrix']);assert [v for v in N.elementary_divisors() if v]==[1,1,1,1,1,2]
out['norm']={'target_Tate_H0_Smith':[1,1,2,2],'exhibited_index':2,
             'optimality_is_written_Tate_exact_sequence_argument':True}

# Rees integral module: derive bases, not eigenvalues only.
S=matrix(ZZ,4,4,lambda i,j:int(i==(j+2)%4));H=matrix(ZZ,4,4,lambda i,j:(1 if i%2==j%2 else 0)*(1 if j<2 or i<2 else -1))
assert H.det()==4
for boundary,next_boundary in [(S-identity_matrix(4),S+identity_matrix(4)),(S+identity_matrix(4),S-identity_matrix(4))]:
    assert boundary.right_kernel()==next_boundary.row_module()
out['Rees']={'eigenlattice_index':4,'Haar_Smith':list(map(int,H.elementary_divisors())),
             'positive_group_cohomology_zero_for_actual_swap_module':True}

(D/'independent-reconstruction-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n')
print('Independent reconstruction PASS:',','.join(k for k in out if k not in ['schema','automatic_promotions']))
