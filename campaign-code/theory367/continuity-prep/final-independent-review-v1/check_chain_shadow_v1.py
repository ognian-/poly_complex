"""Independent finite table reconstruction; no Source, Git or checker replay."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from collections import Counter
from itertools import combinations
from hashlib import sha256
import gzip,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
P=ROOT/'campaign-code/theory367/continuity-prep/punctured-skeleton-chain-shadow-v1'
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def check(r):assert pin(ROOT/r['path'])==r,r['path']
def sparse(xs):return dict(xs)
def evaluate(a,b):return sum(c*a.get(i,0)for i,c in b.items())
def encode(xs):return [[i,c]for i,c in sorted(xs.items())if c]
def main():
 out=HERE/'chain-shadow-review-v1.json';assert not out.exists()
 receipt=read(P/'exact-receipt-v1.json')
 for k in ['freeze','expected_goal','Q_chain_map','source95_tables','actual95_pullback','primitive95_witness','all_basis_cups','full4D_hostile']:check(receipt[k])
 for r in receipt['actual_source_import_pins']:check(r)
 freeze=read(P/'freeze-manifest-v1.json')
 for r in freeze['pins']:check(r)
 table=read(P/'Q-chain-map-columns-v1.json.gz');source=read(P/'source95-primal-dual-tables-v1.json.gz')
 actual=read(P/'full95-actual-pullback-v1.json');expected=read(P/'independent-expected-goal-v1.json')
 witnesses=read(P/'primitive95-witness-v1.json');cups=read(P/'all95-basis-cup-identities-v1.json.gz')
 assert source['native_source_cell_counts']==list(N.CELL_COUNTS[:4])==[81,324,486,324]
 assert source['root']==table['retained_X_root']==79
 columns={d:[]for d in range(4)}
 for c in table['columns']:columns[c['degree']].append(c)
 assert [len(columns[d])for d in range(4)]==[1,573,1713,1711]
 top=N.top_basis(79);dual=N.top_dual(79)
 for d,cs in columns.items():
  for i,c in enumerate(cs):
   assert c['Q_address']==i
   f=sparse(c['X_chain']);assert not N.boundary(d,f,N.RETAINED)
   g=c['graph_index'];I=tuple(c['torus_axes'])
   if g is None:want=N.coordinate_inclusion(d,{I:1},N.RETAINED)
   elif g==0:want=N.coordinate_inclusion(d,{(0,*I):1},N.RETAINED)
   elif d==3 and I==(1,2):want=top[('boundary',c['inserted_beta_v'])]
   else:want={}
   assert f==want
 classes=source['classes'];assert len(classes)==95
 assert Counter(c['degree']for c in classes)=={0:1,1:4,2:6,3:84}
 assert {c['v']for c in classes if c['kind']=='beta'}==set(range(81))-{79}
 recomputed=[];bylabel={}
 for c in classes:
  d=c['degree'];co=sparse(c['actual_X_cochain'])
  want=dual[('boundary',c['v'])]if c['kind']=='beta'else ({a:1for a in range(81)}if d==0 else N.cubical.seam_cochain(tuple(c['axes'])))
  assert co==want
  row={i:val for i,col in enumerate(columns[d])if(val:=evaluate(co,sparse(col['X_chain'])))}
  r=dict(label=c['label'],degree=d,cochain=encode(row));recomputed.append(r);bylabel[c['label']]=(d,row)
 assert recomputed==actual['rows']==expected['pullback_rows']
 for a in recomputed:
  row=sparse(a['cochain'])
  for w in witnesses['cells']:
   if w['degree']==a['degree']:assert row.get(w['Q_cell'],0)==int(w['label']==a['label'])
 def q_product(left,right):
  d,A=left;e,B=right
  if d+e>3:return{}
  result={};lookup={(c['graph_index'],tuple(c['torus_axes'])):i for i,c in enumerate(columns[d+e])}
  for i,ca in A.items():
   a=columns[d][i];g=a['graph_index'];I=tuple(a['torus_axes'])
   for j,cb in B.items():
    b=columns[e][j];h=b['graph_index'];J=tuple(b['torus_axes'])
    if(g is not None and h is not None)or set(I)&set(J):continue
    sign=(-1)**(len(I)*int(h is not None)+sum(x>y for x in I for y in J))
    k=lookup[(g if g is not None else h,tuple(sorted(I+J)))];result[k]=result.get(k,0)+sign*ca*cb
  return{k:c for k,c in result.items()if c}
 assert len(cups['identities'])==9025
 for r in cups['identities']:assert encode(q_product(bylabel[r['left']],bylabel[r['right']]))==r['Q_product']
 full=read(P/'full4D-additive-extension-hostile-v1.json')
 assert full['full_Q_cell_counts']==[1,573,1713,1711,570]
 assert all(c['X4_chain']==[]for c in full['F4_columns'])
 assert full['coordinate_fourfold_cup']['full_Q_product']==[[0,1]]
 assert len(full['beta_times_xi3_cup_defects'])==80
 assert sum(len(v)for v in full['beta_times_xi3_cup_defects'].values())==569
 # A NEW hostile outside the95 closed source basis: nonclosed vertex delta
 # and outgoing edge show this chain pullback is not a strict cup-DGA map.
 loop=next(c for c in columns[1]if c['graph_index']==0)
 v=(1,0,0,0);vertex=N.cell_address(v,());edge=N.cell_address(v,(0,))
 A={vertex:1};B={edge:1};native_cup=N.cubical.cup(0,A,1,B)
 left=evaluate(native_cup,sparse(loop['X_chain']))
 pull_A=evaluate(A,sparse(columns[0][0]['X_chain']));pull_B=evaluate(B,sparse(loop['X_chain']))
 assert left==1 and pull_A*pull_B==0
 assert any(evaluate(A,c)for c in N.boundary_columns(1,N.RETAINED))
 result=dict(schema='Theory367IndependentQChainShadowReview-v1',status='PASS_BOUNDED',
  authority='Independent exact reconstruction of frozen finite chain/cohomology tables and a new strict-cup hostile; no continuous or singular-DGA realization',
  Q_cell_counts=[1,573,1713,1711],actual_X_chain_columns_checked=3998,
  actual_source_95_cochain_provenance_reconstructed=True,complete_expected_95_pullbacks_equal=True,
  graded_primitive_minor_sizes=[1,4,6,84],primitive_minor_determinant=1,
  independently_reconstructed_Q_cohomology_basis_cup_records=9025,
  full4D_additive_extension_possible=True,full4D_cohomology_ring_extension_rejected=True,
  new_arbitrary_cellular_cochain_cup_hostile=dict(vertex=vertex,edge=edge,graph0_Q1_address=loop['Q_address'],
   cochain_A_not_closed=True,Fstar_A_cup_B_on_loop=left,Fstar_A_cup_Fstar_B_on_loop=pull_A*pull_B),
  actual_continuous_map=False,actual_cellular_attaching_pinches_whiskers=False,singular_cochain_DGA=False,
  new_native_interfaces=0,Source_initialized=False,Git_used=False,global_files_mutated=False,automatic_promotions=0,
  reviewed_receipt=pin(P/'exact-receipt-v1.json'),new_independent_script=pin(Path(__file__)))
 out.write_text(json.dumps(result,indent=2)+'\n')
 print('PASS3998actualcolumns/95pullbacks/9025Qcups/primitive95minor; new nonclosed-cochain strict-cup hostile1vs0; no continuous-DGA claim')
if __name__=='__main__':main()
