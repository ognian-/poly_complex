"""Artifact-only exact witness multiplication; no Sage or producer imports."""
from pathlib import Path
from fractions import Fraction as Q
import json
P=Path(__file__).resolve().parent;R=P.parents[2]
def mat(a):return [[Q(x)for x in row]for row in a]
def tr(a):return list(map(list,zip(*a)))
def mm(a,b):
 bt=tr(b);return [[sum(x*y for x,y in zip(row,col))for col in bt]for row in a]
def eye(n):return [[Q(int(i==j))for j in range(n)]for i in range(n)]
f=json.loads((P/'full-pham-output-v2.json').read_text());g=json.loads((P/'galois-marking-output-v1.json').read_text());m=json.loads((P/'marked-preimages-v1.json').read_text());h=json.loads((P/'rank37-corollary-v1.json').read_text());old=json.loads((R/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
B=mat(f['full_projective_period_matrix']);U=mat(f['integral_dual_cycles_in_Pham_plus_plane']);assert mm(B,tr(U))==eye(36)
P128=mat(f['all_orbit_Pham_period_matrix']);C=mat(old['Aoki']['orbit_in_integral_basis']);assert mm(C,[r[:-1]for r in B])==P128
G=mat(old['Aoki']['Gram']);actions={r['label']:mat(r['Aoki_basis_action'])for r in g['field_embeddings']};labels=list(actions)
for label,T in actions.items():assert mm(mm(T,G),tr(T))==G
for i,sigma in enumerate(labels):
 for j,tau in enumerate(labels):assert mm(actions[tau],actions[sigma])==actions[g['composition_table'][i][j]]
Mark=mat(g['Aoki_to_original_marked']);assert mm(mat(m['Aoki_coordinate_rows']),Mark)==eye(4)
Eval37=[[Q(0)]*128+[Q(1)]]+B;assert mm(Eval37,tr(mat(h['explicit_dual_cycles_in_Pham_plus_plane'])))==eye(37)
assert f['ambient_saturation_index']=='1' and h['ambient_saturation_index']==1
out={'schema':'Theory438OcticArtifactWitnessVerification-v1','status':'PASS','checks':['integer36 dual pairing','all128 orbit reconstruction from36 basis','eight integral Gram isometries','64 composition identities','four integral marked preimages','rank37 hyperplane-plus-residual dual pairing'],'authority':'independent arithmetic code path over stored exact witnesses; analytic/source proof still separately required','automatic_promotions':0}
(P/'certificate-verification-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS artifact-only rational witness multiplication')
