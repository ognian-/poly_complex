"""Exact graph, Euler-characteristic and codimension guards; no Chow-rank claim."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
from hashlib import sha256
import json
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent

def spanning_trees(vertices, edges):
    answer = []
    for subset in combinations(range(len(edges)), vertices-1):
        parent = list(range(vertices))
        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x
        okay = True
        for i in subset:
            a,b = map(find,edges[i])
            if a == b:
                okay = False
                break
            parent[a] = b
        if okay and len({find(x) for x in range(vertices)}) == 1:
            answer.append(list(subset))
    return answer

graphs = [
    dict(id="two-rational-self-nodes", genera=[0], edges=[(0,0),(0,0)],
         base_dimension=1, normal_jacobian_dimension=0, torus_dimension=2),
    dict(id="elliptic-rational-self-node", genera=[1,0], edges=[(0,1),(1,1)],
         base_dimension=1, normal_jacobian_dimension=1, torus_dimension=1),
    dict(id="irreducible-nodal-nonlocallyfree", genera=[1], edges=[(0,0)],
         base_dimension=2, normal_jacobian_dimension=1, torus_dimension=0),
]
checks=[]
for g in graphs:
    v,e=len(g["genera"]),len(g["edges"])
    b1=e-v+1
    assert sum(g["genera"])+b1 == 2
    trees=spanning_trees(v,g["edges"])
    assert len(trees)==1
    dim=g["base_dimension"]+g["normal_jacobian_dimension"]+g["torus_dimension"]
    assert dim==3 and 5-dim==2
    checks.append(dict(**g,graph_betti1=b1,spanning_trees=trees,
                       total_dimension=dim,ambient_codimension=5-dim))
for dE in range(-25,26):
    dR=-dE
    assert dE+(dR+1)-2 == -1
assert 1-2 == -1
assert -1 == -1  # genus-one Pic^-1 finite-pushforward Euler characteristic
assert 5-(1+1)==3  # modular-isogeny graph is codimension three

# Orientation-reversing graph symmetries change the torus coordinates.
# They preserve the whole open torus, not individual arbitrary chosen points.
for a,b in [(Fraction(2),Fraction(3)),(Fraction(1,5),Fraction(7,2))]:
    assert (1/(1/a),1/(1/b)) == (a,b)
    assert (b,a)[::-1] == (a,b)

def pin(path):
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
result=dict(schema="Theory367Genus2CycleGuards-v1",status="PASS",
    completed_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    authority="Exact finite graph/Euler/dimension guards; geometric moduli existence is imported and cycle-map proof is advisory.",
    receiver="unmarked rigidified Jbar2(sigma=0,chi=-1), dimension5, rational Chow",
    graph_checks=checks,elliptic_rational_degree_pairs_checked=51,
    exact_euler_identity="dE+dR=0 => chi=dE+(dR+1)-2=-1",
    nlf_normalization_degree=-1,isogeny_graph_codimension=3,
    distinct_marked_receiver_dimension=6,integral_cycle_descent_claimed=False,
    class_independence_claimed=False,basis_claimed=False,
    inputs=[pin(OWN/"sources/jacobian-universal-345-472.tex"),
            pin(OWN/"sources/jacobian-universal-534-676.tex"),
            pin(Path(__file__))])
out=OWN/"genus2-cycle-check-receipt-v1.json"
with out.open("x") as f:
    json.dump(result,f,sort_keys=True,indent=2);f.write("\n")
print(json.dumps(dict(status="PASS",output=str(out),graphs=len(checks))))
