from pathlib import Path
import networkx as nx,json,hashlib
D=Path(__file__).parent;r=json.load(open('campaign-code/theory396/integral-history/central-count-blocks-v1.json'))['rows'][1];G=nx.Graph();G.add_nodes_from(range(61));constraints=[]
for p,n,l,h in r['constraints']:
 a=[i for i in range(61)if(p|n)>>i&1]
 if l<=-n.bit_count()and h>=p.bit_count():continue
 constraints.append((p,n,l,h));G.add_edges_from((i,j)for i in a for j in a if i<j)
w,T=nx.approximation.treewidth_min_fill_in(G);best=None
for a in G:
 for b in G:
  if a<b and not G.has_edge(a,b):
   cut=nx.minimum_node_cut(G,a,b);cc=sorted([sorted(c)for c in nx.connected_components(nx.subgraph(G,set(G)-cut))],key=len,reverse=True);key=(len(cut)+len(cc[0]),len(cut))
   if best is None or key<best[0]:best=(key,sorted(cut),cc)
key,S,blocks=best;assert all(sum(bool(set(i for i in range(61)if(p|n)>>i&1)&set(b))for b in blocks)<=1 for p,n,l,h in constraints)
# Exact separator generating functions recorded as sparse constraint-defined polynomials.
polys=[]
for block in blocks:
 mask=sum(1<<i for i in block);cs=[c for c in constraints if(c[0]|c[1])&mask];polys.append(dict(variables=block,constraints=cs,definition='F_b(s)=sum_(x in {0,1}^block) product_constraint 1{lo<=sum_p x-sum_n x<=hi}, with fixed separator s'))
out=dict(schema='Theory397CentralCountExactSeparator-v1',variables=61,active_constraints=len(constraints),separator=S,separator_original_addresses=[r['free_addresses'][i]for i in S],blocks=blocks,polynomials=polys,treewidth_upper_bound=w,identity='Total=sum_(s in {0,1}^separator) product_b F_b(s); constraints wholly on separator must be checked once as an extra indicator.',separator_only_constraints=[c for c in constraints if all(i in S for i in range(61)if(c[0]|c[1])>>i&1)],no_cross_block_constraints=True,remaining='Evaluate the actual separator conditional counts; this is a new exact factorization and explicit smaller producer, not a completed total.',automatic_promotions=0)
(D/'central-separator-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('width',w,'separator',S,'blocks',list(map(len,blocks)),flush=True)
