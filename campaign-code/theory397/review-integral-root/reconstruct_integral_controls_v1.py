"""Independent bounded central counts, reversal homotopy and source controls."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import product
import json,gzip,hashlib,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;I=R/'campaign-code/theory397/integral-history'
def load(p):return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def clean(d):return {k:v for k,v in d.items() if v}
def main():
 used=[];checks=[]
 # Enumerate independent small components, rather than using the primary
 # C++ counter or counting all 61-variable assignments.
 sj=load(I/'central-separator-v1.json');cj=load(I/'central-separator-conditional-v1.json');used.extend([I/'central-separator-v1.json',I/'central-separator-conditional-v1.json'])
 old=load(R/'campaign-code/theory396/integral-history/central-count-blocks-v1.json')['rows'][1]
 cs=[]
 for p,n,l,h in old['constraints']:
  assert p&n==0
  if l<=-n.bit_count() and h>=p.bit_count():continue
  cs.append((p,n,l,h))
 S=sj['separator'];blocks=sj['blocks'];assert len(S)==26 and sorted(sum(blocks,[])+S)==list(range(61))
 assert len(cs)==150 and all(sum(bool((p|n)&sum(1<<i for i in b)) for b in blocks)<=1 for p,n,l,h in cs)
 counts=[]
 for row in cj['rows']:
  fixed=sum(v<<i for i,v in zip(S,row['separator_values']));product_count=1;factor_counts=[]
  for p,n,l,h in sj['separator_only_constraints']:
   if not l<=(p&fixed).bit_count()-(n&fixed).bit_count()<=h:product_count=0
  for block in blocks:
   mask=sum(1<<i for i in block);index={v:i for i,v in enumerate(block)};local=[]
   for p,n,l,h in cs:
    if not (p|n)&mask:continue
    offset=(p&fixed).bit_count()-(n&fixed).bit_count()
    pp=sum(1<<index[i] for i in block if p>>i&1);nn=sum(1<<index[i] for i in block if n>>i&1)
    local.append((pp,nn,l-offset,h-offset))
   count=sum(all(l<=(pp&x).bit_count()-(nn&x).bit_count()<=h for pp,nn,l,h in local) for x in range(1<<len(block)))
   product_count*=count;factor_counts.append(count)
  assert product_count==row['exact_conditional_count'];counts.append(dict(label=row['label'],factor_counts=factor_counts,total=product_count))
 assert sum(c['total'] for c in counts)==3018752
 checks.append('independent exhaustive conditional block counts: two 1509376 slices, two empty slices; total only a lower bound')
 print('PASS independent separator enumeration',counts,flush=True)
 # Direct one-dimensional Alexander–Whitney reversal identity. This does
 # not import the primary tensor-Hom implementation.
 hom_checks=0;strict_failures=0
 for m in (-3,-2,-1,1,2,3):
  for address in (-2,0,1,2):
   start=m*address;end=m*(address+1);walk=list(range(start,end)) if m>0 else list(range(start-1,end-1,-1));sg=1 if m>0 else -1
   rhs=defaultdict(int)
   for e in walk:
    rhs[((0,e),(1,e))]+=sg;rhs[((1,e),(0,e+1))]+=sg
    rhs[((0,start),(1,e))]-=sg;rhs[((1,e),(0,end))]-=sg
   for weak in (False,True):
    lhs=defaultdict(int)
    for i,a in enumerate(walk):
     for b in walk[i if weak else i+1:]:
      lhs[((0,a+1),(1,b))]+=1;lhs[((0,a),(1,b))]-=1
      lhs[((1,a),(0,b+1))]-=1;lhs[((1,a),(0,b))]+=1
    if weak==(m<0):assert clean(lhs)==clean(rhs);hom_checks+=1
    elif m<0:assert clean(lhs)!=clean(rhs);strict_failures+=1
 assert hom_checks==24 and strict_failures==12
 checks.append('24 independent oriented interval cup-homotopy identities; strict negative pairs fail in all 12 controls')
 # Full native source law, independently read from the literal cylinder
 # intervals and recovered initialized words. Primitive execution is the
 # sealed primary evidence, not replayed here as an independent proof.
 sel=load(I/'two-independent-selectors-v1.json.gz');used.append(I/'two-independent-selectors-v1.json.gz');graphcounts=defaultdict(Counter)
 endpoints=[];native_states=set()
 for r in sel['rows']:
  a,b=map(Q,r['h_interval']);assert b-a==Q(2,2916);endpoints.append((a,b))
  k,l=r['selectors'];assert r['word'][-8:]==format(k,'04b')+format(l,'04b')
  assert r['bits']==[int(k<4),int(l<4)] and r['native']['full_inverse']
  graphcounts[tuple(r['graphs'])][tuple(r['bits'])]+=1;native_states.add(r['word'])
 endpoints.sort();assert endpoints[0][0]==-1 and endpoints[-1][1]==1 and all(a[1]==b[0] for a,b in zip(endpoints,endpoints[1:]))
 assert len(native_states)==2916 and len(graphcounts)==36
 assert all(c==Counter({(1,1):16,(1,0):20,(0,1):20,(0,0):25}) for c in graphcounts.values())
 checks.append('all 2916 disjoint source cylinders, full initialized-word injectivity, and every 81-atom independent selector fibre')
 # Correct exact isogeny restriction counts for the literal translated
 # half-integer puncture coset. Old punctures survive iff m is odd.
 half=[Q(1,2),Q(3,2),Q(5,2)];power=[]
 for m in (-2,-1,2,3):
  old_hits=sum(1 for x in product(half,repeat=4) if all((m*t)%3 in half for t in x))
  full=81*abs(m)**4;inside=full-old_hits
  assert old_hits==(81 if m%2 else 0)
  power.append(dict(m=m,total_preimages=full,old_removed_preimages=old_hits,preimages_inside_U=inside))
 correction=dict(schema='Theory397ReviewerOriginalPowerParityCorrection-v1',status='exact correction required in current view',historical_input=pin(I/'original-full-signed-powers-v1.json.gz'),rows=power,
  statement='For the literal half-integer puncture coset, even multiplication sends every old removed point to the integer grid, disjoint from the removed coset. Thus all 1296 preimages are inside U when m=±2. The sealed extra_preimages=1215 count incorrectly subtracts 81 in the even cases; the restriction obstruction is valid and stronger.',automatic_promotions=0)
 (D/'original-power-parity-correction-v1.json').write_text(json.dumps(correction,indent=2)+'\n')
 # Explicit repair of connected-Y basepoints: retain every original map
 # and map new intervals to lexicographic integer-grid paths.
 sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
 labels=C.top_labels();paths=[]
 for label in labels:
  if label[0]!='boundary':continue
  target=C.VERTICES[label[1]];v=[0,0,0,0];edges=[]
  for a in range(4):
   for _ in range(target[a]):edges.append(C.cell_address(tuple(v),(a,)));v[a]+=1
  boundary=C.boundary(1,dict(Counter(edges))) if edges else {}
  expected={C.cell_address(target,()):1,C.cell_address((0,0,0,0),()):-1} if any(target) else {}
  assert boundary==expected
  paths.append(dict(component=list(label),basepoint=list(target),tree_edge_target_path=edges))
 assert len(paths)==80
 repair=dict(schema='Theory397ReviewerConnectedYBasepointRepair-v1',source=pin(I/'connected-graded-correspondence-v1.json'),status='advisory explicit construction qualification',
  omitted_boundary_root=C.DEFAULT_ROOT,hub='First coordinate T3 component, based at the origin',boundary_component_paths=paths,other_torus_connectors='Three constant paths at the origin',tree_intervals=83,
  derivation='Keep the original component maps. Choose the basepoint of each degree-one nilmanifold collapse to map to its marked cube corner. Send the 80 new interval edges from the hub along the saved cubical grid paths; send the other three intervals constantly. This gives a continuous connected Y map, retaining the original component maps exactly. The tree adds no positive homology, so the matrices, sections, and cup comparison remain unchanged. A wholly collapsed target tree would instead require explicit basepoint-changing homotopies.',
  automatic_promotions=0,root_adoption_required=True)
 (D/'connected-y-basepoint-repair-v1.json').write_text(json.dumps(repair,indent=2)+'\n')
 out=dict(schema='Theory397IndependentIntegralControls-v1',status='PASS with two explicit current-view qualifications',inputs=[pin(p) for p in used],checks=checks,conditional_counts=counts,negative_interval_checks=hom_checks,negative_strict_pair_hostiles=strict_failures,original_power_correction=pin(D/'original-power-parity-correction-v1.json'),connected_Y_repair=pin(D/'connected-y-basepoint-repair-v1.json'),automatic_promotions=0)
 (D/'integral-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS independent integral controls; parity correction and retained path repair frozen',flush=True)
if __name__=='__main__':main()
