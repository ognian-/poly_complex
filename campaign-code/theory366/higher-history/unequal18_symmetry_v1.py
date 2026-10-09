"""Whole arbitrary18-amplitude three-star cone by exact cubical orbit cover.

The 15 macro vertices are necessary old inputs. Every new concentrated leaf
vertex is covered by a signed original-cubical automorphism and a new exact
primal certificate. No fourth cell is added to the original receiver.
"""
import sys,json,itertools,hashlib
from pathlib import Path
from fractions import Fraction as Q
from sage.all import matrix,vector,QQ
import numpy as np
from scipy.optimize import linprog
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory349_integral as P,theory359_work2 as W,work2_probe as Probe
STARS=[W.star(i)for i in range(3)];INTERNAL=set(a for i,j in itertools.combinations(range(3),2)for a in set(STARS[i])&set(STARS[j]));LEAVES=[sorted(set(x)-INTERNAL)for x in STARS]
SUBSETS=[S for k in range(1,4)for S in itertools.combinations(range(3),k)];CUTS=[N.add(*[(STARS[i],1)for i in S])for S in SUBSETS];WEIGHTS=[sum(map(abs,c.values()))for c in CUTS]
GROUP=[(p,s,ss,t)for p in itertools.permutations(range(3))for s in itertools.product((-1,1),repeat=3)for ss in(-1,1)for t in range(3)]
def signperm(a):return (-1)**sum(a[i]>a[j]for i in range(len(a))for j in range(i+1,len(a)))
def determinant(G):p,s,ss,t=G;return signperm(p)*s[0]*s[1]*s[2]*ss
def cell_image(degree,address,G):
    p,s,ss,t=G;perm=p+(3,);signs=s+(ss,);v,I=N.decode_cell(degree,address,N.COMPLETED if degree==4 else N.RETAINED);w=[0]*4
    for a in range(4):w[perm[a]]=(signs[a]*v[a]+(t if a==3 else int(signs[a]==-1))-int(a in I and signs[a]==-1))%3
    J=tuple(perm[a]for a in I);sgn=signperm(J)
    for a in I:sgn*=signs[a]
    return N.cell_address(tuple(w),tuple(sorted(J)),N.COMPLETED if degree==4 else N.RETAINED),sgn
def push(degree,c,G,restore=False):
    scale=determinant(G)if restore else 1;out={}
    for a,v in c.items():b,s=cell_image(degree,a,G);out[b]=out.get(b,0)+scale*s*v
    return {a:v for a,v in out.items()if v}
def root_image(root,G):return cell_image(4,root,G)[0]
def pattern_image(pat,G):
    return tuple(sorted((root_image(r,G),m,cell_image(3,a,G)[0])for r,m,a in pat))
def base(pat):return {a:STARS[r][a]*Q(m)for r,m,a in pat}
def masses(pat):return tuple(sum((Q(m)for r,m,a in pat if r==i),Q(0))for i in range(3))
def formvalues(a):return [sum((a[i]for i in S),Q(0))/w for S,w in zip(SUBSETS,WEIGHTS)]
def enc(c):return [[int(i),str(v)]for i,v in sorted(c.items())if v]
def dec(rows):return {int(i):Q(v)for i,v in rows}
def orbit_certificate(pat):
    f=base(pat);raw=Probe.solve(f,'unequal18-orbit-'+str(pat),Q(1));g=dec(raw['g']);r=max(formvalues(masses(pat)))
    assert N.inf_norm(g)==r and P.periods(g)==P.periods(f)
    h=P.arithmetic_dual_contraction(3,N.add((g,1),(f,-1)));assert P.arithmetic_delta(2,h)==N.add((g,1),(f,-1))
    return dict(pattern=[list(x)for x in pat],masses=list(map(str,masses(pat))),f=enc(f),g=enc(g),h=enc(h),radius=str(r),winning_regions=[i for i,v in enumerate(formvalues(masses(pat)))if v==r],all324_equations=True,all85_periods=True,actual_primitive=True)
def main():
    oldpath=ROOT/'campaign-code/theory365/higher-history/multistar-whole-cone-receipt-v1.json';old=json.load(open(oldpath));vertices=[tuple(map(Q,a['a']))for a in old['atoms']]
    patterns=set()
    for v in vertices:
        nonzero=[i for i in range(3)if v[i]]
        for choices in itertools.product(*(LEAVES[i]for i in nonzero)):
            patterns.add(tuple((i,str(v[i]),a)for i,a in zip(nonzero,choices)))
    # Orbit traversal uses only the exact native address maps. It does not
    #replace grouped equalities with vertex proximity or symmetry intuition.
    unseen=set(patterns);canonical=[];cover={}
    while unseen:
        rep=min(unseen);idx=len(canonical);canonical.append(rep)
        for gi,G in enumerate(GROUP):
            image=pattern_image(rep,G)
            assert image in patterns
            if image not in cover:cover[image]=(idx,gi)
            unseen.discard(image)
    assert set(cover)==patterns
    print('all patterns',len(patterns),'group',len(GROUP),'canonical orbits',len(canonical),flush=True)
    # Check generator chain identities on every original address. Coordinate
    #formula gives the all-degree proof; these exact controls pin its signs.
    identity=((0,1,2),(1,1,1),1,0)
    generators=[((1,0,2),(1,1,1),1,0),((0,2,1),(1,1,1),1,0)]+[((0,1,2),tuple(-1 if i==j else 1 for i in range(3)),1,0)for j in range(3)]+[((0,1,2),(1,1,1),1,1),((0,1,2),(1,1,1),-1,0)]
    checks=0
    for G in generators:
        for d in range(1,4):
            for a in range(N.CELL_COUNTS[d]):
                lhs=push(d-1,N.boundary(d,{a:1}),G);b,s=cell_image(d,a,G);rhs=N.boundary(d,{b:s});assert lhs==rhs;checks+=1
        for root in range(3):assert push(3,STARS[root],G,restore=True)==STARS[root_image(root,G)]
    atoms=[]
    for k,pat in enumerate(canonical):
        atoms.append(orbit_certificate(pat));print('canonical',k,'radius',atoms[-1]['radius'],flush=True)
        (OUT/'unequal18-canonical-atoms-v1.json').write_text(json.dumps(atoms,indent=2)+'\n')
    rows=[];coverchecks=0
    for pat in sorted(patterns):
        idx,gi=cover[pat];G=GROUP[gi];f=push(3,dec(atoms[idx]['f']),G,restore=True);g=push(3,dec(atoms[idx]['g']),G,restore=True)
        assert f==base(pat)and N.inf_norm(g)==max(formvalues(masses(pat)))
        # No old proof replay: these are new concentrated leaf vertices. The
        #full original period map is necessary to their claimed receiver.
        assert P.periods(g)==P.periods(f);coverchecks+=1
        rows.append(dict(pattern=[list(x)for x in pat],atom=idx,group_element=gi,radius=str(N.inf_norm(g)),winning_regions=[i for i,v in enumerate(formvalues(masses(pat)))if v==N.inf_norm(g)]))
    # Dense arbitrary18 input: independent per-star leaf distributions followed
    #by exact macro barycentric reconstruction in the winning old polytope.
    totals=(Q(3,20),Q(1,5),Q(3,20));individual=[[totals[i]*Q(k+1,21)for k in range(6)]for i in range(3)]
    win=max(range(7),key=lambda i:formvalues(totals)[i]);pool=[a for a in old['atoms']if win in a['winning_regions']]
    M=matrix(QQ,[list(map(Q,a['a']))for a in pool]).transpose();rhs=vector(QQ,totals)
    proposal=linprog(np.zeros(len(pool)),A_eq=np.array(M,dtype=float),b_eq=np.array(rhs,dtype=float),bounds=(0,None),method='highs');assert proposal.success
    support=[i for i,v in enumerate(proposal.x)if v>1e-9];coeff=M.matrix_from_columns(support).solve_right(rhs);assert all(c>=0 for c in coeff)
    gs=[];hs=[];decomposition=[]
    for si,c in zip(support,coeff):
        v=tuple(map(Q,pool[si]['a']));active=[i for i in range(3)if v[i]]
        for choice in itertools.product(*(range(6)for i in active)):
            pat=tuple((i,str(v[i]),LEAVES[i][j])for i,j in zip(active,choice));w=Q(str(c))
            for i,j in zip(active,choice):w*=individual[i][j]/totals[i]
            idx,gi=cover[pat];G=GROUP[gi];gs.append((push(3,dec(atoms[idx]['g']),G,restore=True),w));hs.append((push(2,dec(atoms[idx]['h']),G,restore=True),w));decomposition.append(dict(atom=idx,group_element=gi,weight=str(w)))
    f=N.add(*[({a:STARS[i][a]*v for a,v in zip(L,individual[i])},1)for i,L in enumerate(LEAVES)]);g=N.add(*gs);h=P.arithmetic_dual_contraction(3,N.add((g,1),(f,-1)))
    assert P.arithmetic_delta(2,h)==N.add((g,1),(f,-1));assert N.inf_norm(g)==max(formvalues(totals));assert abs(P.centered(N.evaluate(f,CUTS[win])))/WEIGHTS[win]==N.inf_norm(g)
    out=dict(schema='Theory366WholeUnequal18OriginalCone-v1',automatic_promotions=0,source_macro_vertices={'path':str(oldpath.relative_to(ROOT)),'sha256':hashlib.sha256(oldpath.read_bytes()).hexdigest(),'used_as_necessary_input':True},literal_leaves=LEAVES,full_vertex_patterns=len(patterns),finite_signed_group_size=len(GROUP),canonical_orbits=len(canonical),group_elements=[[list(p),list(s),ss,t]for p,s,ss,t in GROUP],group_generator_boundary_checks=checks,all_new_vertex_period_checks=coverchecks,canonical_atoms=atoms,complete_orbit_cover=rows,exact_family='All18 arbitrary nonnegative rational leaf amplitudes, grouped at roots0,1,2; total0<S<=1/2; full inputf=leafbase+delta h0+J0 with supplied rationalh0 and integralJ0',global_modular_radius='max(a/8,b/8,c/8,(a+b)/14,(a+c)/14,(b+c)/14,(a+b+c)/18), with a,b,c the six-leaf totals, no equal-leaf assumption',arbitrary_family_upper='Convex macro-vertex decomposition within a winning region, then independent product distributions over each active star leaf; use the complete signed orbit atoms.',dense_fixture=dict(individual=list(map(lambda row:list(map(str,row)),individual)),f=enc(f),g=enc(g),h=enc(h),radius=str(N.inf_norm(g)),winning_subset=list(SUBSETS[win]),decomposition=decomposition),scope_closed='The arbitrary18 unequal-leaf facet is answered on this centered three-star cone; full Work2 arbitrary84-phase/global/mixed-sign/multistar/higher parents remain pending.',native_original_C4_added=0)
    (OUT/'unequal18-whole-family-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('whole arbitrary18 cone',len(patterns),'patterns',len(canonical),'orbits radius',N.inf_norm(g),'PASS',flush=True)
if __name__=='__main__':main()
