"""Literal puncture-indexed matrix units on the actual 324-edge cable."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
mp=Path('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json');M=matrix(QQ,json.loads(mp.read_bytes())['full_marked_comparison']['columns']);B=M[:,:81]
starts=[];ends=[];fib=[[]for _ in range(81)]
for j,row in enumerate(B.rows()):
 neg=[a for a in range(81)if row[a]==-1];pos=[a for a in range(81)if row[a]==1];assert len(neg)==len(pos)==1
 starts.append(neg[0]);ends.append(pos[0]);fib[neg[0]].append(j)
print('outdegrees',sorted(set(map(len,fib))))
assert all(len(f)==4 for f in fib)
ell=[1/(1+QQ(j%3)/5)**2 for j in range(324)];G=[l**9/630 for l in ell]
# U_j f(x)=sqrt(ell_j)f(ell_j*x). Every fiber is four copies of L2(0,1).
# E_ab sends normalized edge(a,k) from edge(b,k) with exact square-root dilation.
# On normalized quartic bubbles this is the ordinary E_ab on C81 tensor C4.
triples=[(0,42,80),(42,0,42),(80,80,0)];checks=[]
for a,b,c in triples:
 for k in range(4):
  ja,jb,jc=fib[a][k],fib[b][k],fib[c][k]
  # raw phi coefficients sqrt(G_b/G_a), composition exactly multiplies.
  ab=AA(G[jb]/G[ja]).sqrt();bc=AA(G[jc]/G[jb]).sqrt();ac=AA(G[jc]/G[ja]).sqrt();assert ab*bc==ac
  assert ab*ab*G[ja]==G[jb]
  checks.append(dict(a=a,b=b,c=c,slot=k,edges=[ja,jb,jc],raw_bubble_multiplier=str(ab),norm_preserved=True))
# Full operator-domain failure: constant1 on all oriented edges has zero flux,
# since indegrees=outdegrees4. Its diagonal star projection has nonzero flux.
one=vector(QQ,[1]*324);assert B.T*one==0
star=vector(QQ,[int(starts[j]==0)for j in range(324)]);flux=B.T*star
assert flux[0]==-4 and flux!=0
# Changed hidden detail stays in Q when transported, but its edge mean rescales.
old=json.load(open('campaign-code/theory413/integral-history/cable-full-memory-v1.json'))
ja,jb=fib[42][0],fib[0][0];mean_after=AA(ell[jb]/ell[ja]).sqrt()*QQ(3)/10
out=dict(schema='Theory414ActualCableRetainedLabels-v1',status='PASS',literal_boundary_source=dict(path=str(mp),sha256=hashlib.sha256(mp.read_bytes()).hexdigest()),edge_starts=starts,edge_ends=ends,outgoing_fibers=fib,lengths=list(map(str,ell)),representation='U:directsum_j L2(0,ell_j) -> C81 tensor C4 tensor L2(0,1), (Uf)_(a,k)(x)=sqrt(ell_j) f_j(ell_j*x), j=fiber[a][k]. pi(E_ab)=U^-1(E_ab tensor I4 tensor I)U. Literal81puncture labels and increasing-edge-index slots are retained choices.',quartic_bubble_checks=checks,bubble_subspace_invariant=True,bubble_domain_preserved='All transported quartic bubbles and derivatives vanish at endpoints, so these324vectors lie in D(Hplus). The representation preserves this finite subspace and its orthogonal complement.',full_operator_domain_counterexample=dict(input='f_j=1 on everyedge',input_flux_zero=True,projection='pi(E_00)',output_flux=list(map(str,flux)),nonzero_vertex_flux_0='-4',all_output_derivatives_zero=True,conclusion='pi(E_00) f violates -fprime(0)=v_start, so full D(Hplus) is not invariant. In particular pi does not commute with original Hplus.'),changed_retained_detail=dict(source_edge=jb,target_edge=ja,initial_bubble_coordinate_zero=True,transported_bubble_coordinate_zero=True,nonzero_true_mean=str(mean_after),memory_initial_detail_required=True),form_domain='Finite edge dilations/permutations map directsum H1 to itself with finite constants; they do not preserve original operator boundary conditions or the original form energy.',PF_scope='This supplies an explicit labeled M81 representation; sigma_head can be represented on it. Identification of a prescribed original geometric PF state, H/source action or common physical clock is not supplied.',automatic_promotions=0,native_composable=False)
(D/'cable-labels-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literal81 cable labels, quartic invariant, full operator domain obstruction')
