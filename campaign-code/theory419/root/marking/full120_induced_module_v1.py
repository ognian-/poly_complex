"""Exact full120 induced donor; it is not an extension on the same rank8 lattice."""
from sage.all import ZZ, matrix, identity_matrix, block_diagonal_matrix
from pathlib import Path
from hashlib import sha256
import json,gzip
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file());OUT=Path(__file__).parent
qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz'
mp='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'
q=json.loads(gzip.decompress((ROOT/qp).read_bytes()));m=json.loads((ROOT/mp).read_text())
T=q['quotient_multiplication'];e=m['original_identity_label'];sub=sorted(map(int,m['right_representation']))
rho={a:matrix(ZZ,m['right_representation'][str(a)]).inverse().transpose() for a in sub}
assert len(T)==120 and all(T[e][g]==g==T[g][e] for g in range(120))
assert all(rho[a]*rho[b]==rho[T[a][b]] for a in sub for b in sub)
todo=set(range(120));reps=[];labels={}
# Identity coset first, retaining the original Q8 summand literally.
while todo:
    r=e if not reps else min(todo);cos={T[r][h] for h in sub};assert cos<=todo
    j=len(reps);reps.append(r)
    for h in sub:labels[T[r][h]]=(j,h)
    todo-=cos
assert len(reps)==15
actions={g:[labels[T[g][r]] for r in reps] for g in range(120)}
for g in range(120):
    assert sorted(j for j,h in actions[g])==list(range(15))
    for h in range(120):
        for j in range(15):
            k,a=actions[h][j];ell,b=actions[g][k]
            assert actions[T[g][h]][j]==(ell,T[b][a])
for h in sub:assert actions[h][0]==(0,h)
def order(g):
    p=e
    for n in range(1,121):
        p=T[p][g]
        if p==e:return n
five=next(g for g in range(120) if order(g)==5)
chosen=[m['original_i_label'],m['original_j_label'],five]
def generated(gs):
    out={e};stack=[e]
    while stack:
        g=stack.pop()
        for h in gs:
            z=T[g][h]
            if z not in out:out.add(z);stack.append(z)
    return out
while len(generated(chosen))<120:chosen.append(next(g for g in range(120) if g not in generated(chosen)))
gm=json.loads((ROOT/'campaign-code/theory415/root/marking/ns-gluing-probe-v1.json').read_text())
G=matrix(ZZ,gm['orthogonal_complement_Gram']);Big=block_diagonal_matrix([G]*15)
matrices={}
for g in chosen:
    A=matrix(ZZ,120,120)
    for j,(k,h) in enumerate(actions[g]):A.set_block(8*k,8*j,rho[h])
    assert A.transpose()*Big*A==Big
    matrices[str(g)]=[[int(x) for x in r] for r in A.rows()]
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory419Full120InducedModule-v1',status='PASS-CHANGED-COEFFICIENT-DONOR',automatic_promotions=0,
         inputs=[pin(p) for p in [qp,mp,__file__]],rank=120,index=15,coset_representatives=reps,
         actions={str(g):[[int(j),int(h)] for j,h in a] for g,a in actions.items()},
         all_product_coset_checks=120*120*15,original_Q8_summand_restricted_exact=True,
         chosen_generator_labels=chosen,generator_matrices=matrices,order5_label=five,
         central_minus1_label=m['original_central_minus1_label'],
         pairing='orthogonal direct sum of15 copies of the retained E8(-2) Gram',
         cohomological_consequence='For the actual full arithmetic preimage G and its index15 Q8 preimage H, Ind_H^G M is the inflated displayed quotient induction. Finite-index induction equals coinduction, so Shapiro gives H2(G,Ind M)=H2(H,M)=(Z/2)^4 under the inherited418 theorem.',
         geometric_obstruction='An injective full120 action extending this faithful Q8 action cannot lie inside the actual order144 NS monodromy group: it would include an order5 element, but5 does not divide144. This does not obstruct an abstract E8-lattice extension outside that monodromy group.',
         residuals=['Same-rank8 extension to full120 remains uncomputed; induction deliberately changes the coefficient object.',
                    'Coefficient-one nonsplitting detector, higher geometric cellular/bar cup comparison and original134 deRham/marking remain.',
                    'No rank120 geometric H1 or actual Hodge realization is supplied.'])
(OUT/'full120-induced-module-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],rank=120,checks=out['all_product_coset_checks'],generators=chosen,order5=five)))
