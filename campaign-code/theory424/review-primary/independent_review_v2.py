"""Independent exact CW/cup reconstruction and hostile interval/transfer probes.

Run with the repository's Sage Python through glibc-local-run and an absolute path.
Only this review directory is written. Root artifacts are inputs, not authority.
"""
from sage.all import *
import json, pathlib, hashlib, itertools, collections, time

D = pathlib.Path(__file__).resolve().parent
ROOT = D.parent / 'root'
started = time.time()
data = json.loads((ROOT/'ns-ribbon-homology-output-v2.json').read_text())
sphere = json.loads((ROOT/'ns-sphere-monodromy-output-v4.json').read_text())

def dense_sparse(rows, cols, entries):
    return matrix(ZZ, rows, cols, {(int(i),int(j)):ZZ(v) for i,j,v in entries})

edges = data['edges']; faces = data['face_words']; V = data['vertices']; E = len(edges)
d1 = matrix(ZZ, V, E)
for e, (a,b) in enumerate(edges): d1[a,e]=-1; d1[b,e]=1
d2 = matrix(ZZ, E, len(faces))
for f, word in enumerate(faces):
    for d in word: d2[d//2,f] += 1 if d%2==0 else -1
assert d1*d2 == 0
assert d1 == dense_sparse(V,E,data['d1_sparse'])
assert d2 == dense_sparse(E,len(faces),data['d2_sparse'])
H = dense_sparse(98,E,data['integral_basis_sparse'])
assert H*d1.transpose()==0
assert d1.rank()==V-1 and d2.rank()==35

# Independent integral graph kernel, rather than the root's tree cycles.
Z = d1.right_kernel().basis_matrix()
assert Z.nrows()==133
rel = matrix(ZZ, [Z.solve_left(v) for v in d2.columns()])
hs = matrix(ZZ, [Z.solve_left(v) for v in H.rows()])
assert abs(block_matrix([[hs],[rel]]).row_module().basis_matrix().det())==1
relsmith = rel.smith_form(transformation=False)
assert [abs(x) for x in relsmith.diagonal() if x] == [1]*35

# Dual cellular cocycles, then Alexander--Whitney on the face fan subdivision.
# Tree gauge gives integral cochains directly dual to the supplied homology.
non = data['non_tree_edges']; P = matrix(ZZ,data['symplectic_change'])
active = data['symplectic_active_rows']; Xsmall = P.inverse().matrix_from_columns(active)
X = matrix(ZZ,E,98)
for i,e in enumerate(non): X.set_row(e,Xsmall.row(i))
assert H*X == identity_matrix(ZZ,98)
assert d2.transpose()*X == 0
rawcup = matrix(ZZ,98)
for word in faces:
    radial = vector(ZZ,98)
    for d in word:
        e=d//2; sign=1 if d%2==0 else -1
        following=radial-sign*X.row(e)
        # Vertex ordering: base < branch < fan-center.
        branchradial=following if sign==1 else radial
        rawcup += sign*X.row(e).column()*branchradial.row()
        radial=following
    assert radial==0
# phi=rho*alpha with counterclockwise rho walks clockwise face boundaries.
# Reverse those faces to recover the complex orientation.
cup=-rawcup
J=matrix(ZZ,data['basis_intersection'])
assert cup==-cup.transpose() and cup==-J.inverse()
assert abs(cup.det())==1

# Deliberately reverse branch cycles without reversing base rotation.
def faces_from_orders(reverse_branch=False, omit_origin=False):
    records=sphere['branch_records']
    if omit_origin: records=[x for x in records if x['branch_algebraic']!='0']
    n=36;k=len(records);rot=[[2*(i*n+j) for i in range(k)] for j in range(n)]
    for i,row in enumerate(records):
        for cyc in row['cycles']:
            seq=list(reversed(cyc)) if reverse_branch else cyc
            rot.append([2*(i*n+j)+1 for j in seq])
    rho={a:c[(j+1)%len(c)] for c in rot for j,a in enumerate(c)}
    unseen=set(rho);count=0
    while unseen:
        a=min(unseen);start=a
        while a in unseen: unseen.remove(a);a=rho[a^1]
        assert a==start;count+=1
    return dict(V=len(rot),E=n*k,F=count,genus=(2-len(rot)+n*k-count)//2)
right=faces_from_orders();wrong=faces_from_orders(True);missing=faces_from_orders(False,True)
assert right==dict(V=192,E=324,F=36,genus=49)
assert missing != right
# Cycle profiles and even Euler counts can survive a wrong permutation orientation.
# The positive local coordinate z=u^3 chooses zeta3, never its inverse.
assert QQbar.zeta(3) != QQbar.zeta(3)**(-1)

# Reconstruct deck matrices directly on the independent graph kernel quotient.
labels=[tuple(x) for x in sphere['labels']]; lookup={x:i for i,x in enumerate(labels)}
actions=[]
for dg,rec in zip([(1,0,0),(0,1,0),(0,0,1)],data['deck_generators']):
    sp=[lookup[(w,(h+dg[0])%2,(s+dg[1])%3,(p+dg[2])%3)] for w,h,s,p in labels]
    edgeperm=[i*36+sp[j] for i in range(9) for j in range(36)]
    moved=matrix(ZZ,98,E)
    for e,to in enumerate(edgeperm): moved.set_column(to,H.column(e))
    M=moved*X
    assert M==matrix(ZZ,rec['matrix'])
    # A cochain detects homology only modulo the checked face relations.
    residual=matrix(ZZ,[Z.solve_left(v) for v in (moved-M*H).rows()])
    assert all(v in rel.row_module() for v in residual.rows())
    actions.append(M)
coin=block_matrix([[m-identity_matrix(ZZ,98)] for m in actions])
smith=coin.smith_form(transformation=False)
tors=[int(abs(x)) for x in smith.diagonal() if abs(x)>1]
assert coin.rank()==96 and tors==[3]*6

# Quotient genera independently reconstructed from sheet orbits and RH, then
# compared with saturated matrix invariant lattices and their restrictions.
invariant_data=json.loads((ROOT/'ns-invariant-lattices-output-v1.json').read_text())
subgroups=[[(1,0,0)],[(0,1,0)],[(0,0,1)],[(0,1,1)],[(0,1,2)],[(0,1,0),(0,0,1)],[(1,0,0),(0,1,0),(0,0,1)]]
quotients=[]
for shifts,rec in zip(subgroups,invariant_data['rows']):
    gens=[]
    for dh,ds,dp in shifts:
        gens.append([lookup[(w,(h+dh)%2,(s+ds)%3,(p+dp)%3)] for w,h,s,p in labels])
    unseen=set(range(36));orbits=[];orbitof={}
    while unseen:
        orbit={min(unseen)}
        while True:
            extended=orbit|{g[j] for j in orbit for g in gens}
            if extended==orbit:break
            orbit=extended
        for j in orbit:orbitof[j]=len(orbits)
        orbits.append(orbit);unseen-=orbit
    defect=0
    for row in sphere['branch_records']:
        p=row['permutation'];quotperm=[]
        for orbit in orbits:
            images={orbitof[p[j]] for j in orbit};assert len(images)==1
            quotperm.append(images.pop())
        unseen=set(range(len(orbits)));cycles=0
        while unseen:
            j=min(unseen)
            while j in unseen:unseen.remove(j);j=quotperm[j]
            cycles+=1
        defect+=len(orbits)-cycles
    genus=1-len(orbits)+defect//2
    assert 2*genus==rec['rank']
    L=matrix(ZZ,rec['basis'])
    assert L.row_module().saturation()==L.row_module()
    for dh,ds,dp in shifts:
        M=actions[0]**dh*actions[1]**ds*actions[2]**dp
        assert L*(M-identity_matrix(ZZ,98))==0
    pairing=L*J*L.transpose();assert pairing==matrix(ZZ,rec['pairing'])
    diag=[int(abs(x)) for x in pairing.smith_form(transformation=False).diagonal()]
    assert diag[::2]==rec['polarization_type']
    quotients.append(dict(subgroup=rec['subgroup'],degree_over_sphere=len(orbits),genus=genus,polarization_type=diag[::2]))

# E0 is the double w-cover. Its local inertia on C49 has no h-component;
# the remaining two C3 directions span the whole C3-square deck group.
inertia=[]
for row in sphere['branch_records']:
    p=row['permutation']
    for j,l in enumerate(labels):
        to=p[j]
        if labels[to][0]!=l[0]:to=p[to]
        dest=labels[to]
        assert dest[0]==l[0] and dest[1]==l[1]
        inertia.append([(dest[2]-l[2])%3,(dest[3]-l[3])%3])
assert matrix(GF(3),inertia).rank()==2

# Orthogonal hostile probes against the operative interval primitives.
src=ROOT/'ns_sphere_monodromy_v4.py'; env={'__file__':str(src)}
exec(compile(src.read_text().split('V=C(base);')[0],str(src),'exec'),env)
C=env['C'];R=env['R']
bad_intervals=[C(0)/C(0), C(R(-infinity,infinity)), C(R(infinity)), C(R(-infinity))]
for bad in bad_intervals:
    assert not env['finite'](bad) and not env['nozero'](bad)
    for slot in ['f0','farc','f1']:
        args=dict(z0=C(1),f0=C(1),farc=C(1),f1=C(1),n=2);args[slot]=bad
        try: env['rootstep'](**args)
        except (ArithmeticError,AssertionError,ValueError): pass
        else: raise AssertionError(('accepted_nonfinite',slot,str(bad)))
for f0,fa,f1 in [(1,-1,-1),(1,C(R(-1,1),R(-1,1)),1)]:
    try: env['rootstep'](C(1),C(f0),C(fa),C(f1),2)
    except ArithmeticError: pass
    else: raise AssertionError('accepted_cut_crossing_or_zero')

# Character convolution reconstructed recursively, independently of enumeration.
chars=[0]+[1]*7
def convolution(a,b): return [sum(a[i]*b[(k-i)%8] for i in range(8)) for k in range(8)]
four=convolution(convolution(chars,chars),convolution(chars,chars))
six=convolution(four,convolution(chars,chars))
assert four==[301]+[300]*7 and six[0]==14707
# A bare vector-space ST identification does not certify parameter transport.
N=matrix(QQ,[[0,1],[0,0]]); twist=matrix(QQ,[[1,0],[0,-1]])
assert twist*N != N*twist
# Even semisimple rank/eigenvalue agreement alone does not certify Hodge type.
q=matrix(QQ,[[0,1],[1,0]])
assert q*vector(QQ,[1,0]) != vector(QQ,[1,0])

pins={}
for path in sorted(ROOT.glob('ns*'))+sorted(ROOT.glob('octic*')):
    if path.is_file(): pins[str(path.relative_to(D.parents[2]))]=hashlib.sha256(path.read_bytes()).hexdigest()
for path in sorted((ROOT/'sources').glob('*')):
    if path.is_file(): pins[str(path.relative_to(D.parents[2]))]=hashlib.sha256(path.read_bytes()).hexdigest()
out=dict(schema='Theory424IndependentPrimaryReview-v2',automatic_promotions=0,
    status='PASS',authority='advisory independently reconstructed finite evidence; root adjudication required',
    cellular=dict(V=V,E=E,F=len(faces),H1_rank=98,H1_torsion=[],integral_basis_complete=True),
    independent_intersection=dict(method='Alexander--Whitney face-fan cup product',dual_cup_equals_negative_inverse_intersection=True,complex_orientation_requires_reversing_phi_faces=True),
    hostile_wrong_branch_rotation=dict(counts=wrong,counts_detect_error=wrong!=right,positive_local_coordinate_detects_error=True),hostile_missing_origin=missing,
    deck=dict(orders=[2,3,3],coinvariant_free_rank=2,coinvariant_torsion=tors),
    interval=dict(nonfinite_kinds=4,nonfinite_argument_probes=12,right_halfplane_controls=2),
    quotient_genus_and_saturated_invariant_checks=quotients,
    inertia=dict(h_unramified_over_E0=True,C3square_generated_by_inertia=True),
    octic=dict(target_character_counts=four,primitive_b4=int(six[0]),rank_if_geometric_comparisons_hold=3*four[4]),
    transfer_controls=dict(arbitrary_vector_space_identification_does_not_intertwine_transport=True,rank_or_eigenvalues_do_not_identify_Hodge_marking=True),
    source_pins=pins,wall_seconds=time.time()-started)
(D/'independent-review-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='source_pins'},indent=2))
