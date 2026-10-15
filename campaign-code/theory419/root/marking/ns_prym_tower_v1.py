"""Source17703 polarization mechanism on every actual retained double quotient."""
from sage.all import ZZ, GF, matrix, vector
from pathlib import Path
from hashlib import sha256
import importlib.util,json,gzip
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
s=importlib.util.spec_from_file_location('cells',D/'ns_cellular_prym_v1.py');cells=importlib.util.module_from_spec(s);s.loader.exec_module(cells)
def rd(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
priorp='campaign-code/theory418/review-continuity-independent/cover-mean-detail-output-v1.json'
prior=rd(priorp);rawp=D/'ns-cellular-prym-matrices-v1.json.gz';raw=json.loads(gzip.decompress(rawp.read_bytes()))
pairs=[tuple(x)for x in raw['ordered_pairs']];idx={x:i for i,x in enumerate(pairs)}
certp='campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json'
by={r['center']:r['anti_conic_permutation']for r in rd(certp)['results']}
gs=[[idx[(by[k][a],by[k][b])]for a,b in pairs]for k in[-1,0,1]]
models=[];labels=[]
for part in prior['partitions']:
 lab=part['block_by_label'];reps=[b[0]for b in part['blocks']]
 mg=[[lab[g[v]]for v in reps]for g in gs]
 M=cells.cell_model(mg);models.append(M);labels.append(lab)
 print('model',M['n'],'b1',M['betti'],flush=True)
results=[];artifacts=[]
for k in range(1,5):
 C=models[k];B=models[k-1];lc=labels[k];lb=labels[k-1]
 reps=[b[0]for b in prior['partitions'][k]['blocks']];q=[lb[v]for v in reps]
 assert all(q[lc[v]]==lb[v]for v in range(144))
 fibers=[[v for v in range(C['n'])if q[v]==w]for w in range(B['n'])]
 assert all(len(f)==2 for f in fibers)
 F=cells.map_h1(C,B,[j*B['n']+q[v]for j in range(3)for v in range(C['n'])])
 L=F.right_kernel_matrix();P=L*C['J']*L.transpose();ed=P.elementary_divisors()
 gb=B['betti']//2;gc=C['betti']//2;r=2*gc-4*gb+2
 smith=F.elementary_divisors();assert all(x in[1,2]for x in smith)
 kernel_dim=sum(x==2 for x in smith)
 # Source formula for degree2: K-perp/K has rank2g-2dimK over F2.
 source_two_count=gb-kernel_dim
 actual_type=[int(ed[i])for i in range(0,len(ed),2)]
 expected_type=[1]*(gc-gb-source_two_count)+[2]*source_two_count
 assert ed==[x for a in expected_type for x in[a,a]] and actual_type==expected_type
 assert kernel_dim==(1 if r==0 else 0)
 lifts=[f[0]for f in fibers]
 eta=vector(GF(2),[int(C['gs'][j][lifts[v]]!=lifts[B['gs'][j][v]])for j in range(3)for v in range(B['n'])])
 boundary=eta*matrix(GF(2),B['D2'])
 assert (boundary==0)==(r==0)
 row=dict(source_genus=gc,target_genus=gb,degree=2,branch_degree=r,prym_dimension=gc-gb,
          push_smith=[int(x)for x in smith],embedded_pullback_kernel_dimension=kernel_dim,
          polarization_type=actual_type,anti_lattice_rank=L.nrows(),eta_closes_on_compact_curve=boundary==0,
          nonzero_face_values=sum(bool(x)for x in boundary))
 if r==0:
  etah=matrix(GF(2),B['H'])*eta;assert etah!=0 and etah*matrix(GF(2),F)==0
  row['eta_H1']=[int(x)for x in etah]
 results.append(row)
 artifacts.append(dict(source_cells=[C['n'],3*C['n'],len(C['faces'])],target_cells=[B['n'],3*B['n'],len(B['faces'])],
                       source_H1_cycles=cells.rows(C['H']),target_H1_cycles=cells.rows(B['H']),source_intersection=cells.rows(C['J']),target_intersection=cells.rows(B['J']),
                       push=cells.rows(F),prym_basis=cells.rows(L),prym_pairing=cells.rows(P)))
path=D/'ns-prym-tower-matrices-v1.json.gz'
with gzip.GzipFile(filename=str(path),mode='wb',mtime=0)as f:f.write(json.dumps(artifacts,sort_keys=True,separators=(',',':')).encode())
source=ROOT.parent/'poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex'
out=dict(schema='Theory419ActualNSPrymTower-v1',status='PASS-SOURCE-EXECUTED-ON-FOUR-ACTUAL-COVERS',automatic_promotions=0,
         inputs=[pin(p)for p in[priorp,rawp,certp,D/'ns_cellular_prym_v1.py',Path(__file__),source]],results=results,artifact=pin(path),
         source_mechanism='Embedded pullback kernel K and induced polarization kernel K-perp/K on each degree2 map.',
         guard='Index-two adjacent subgroups are normal in their parent, giving actual connected degree2 compact quotient maps. Ramified characters are not compact etale2torsion: their face cochains fail closure.',
         remaining=['Explicit algebraic intermediate quotient equations and period matrices.','Product-isogeny polarized compatibility and original K3/Work2/octic marking maps.','General integral Haar decomposition remains nonunimodular.'])
(D/'ns-prym-tower-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(results,indent=2))
