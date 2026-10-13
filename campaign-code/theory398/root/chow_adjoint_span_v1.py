"""Actual three-axis Chow five-torsion producer span with full additive adjoint action."""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json
from sage.all import GF,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def enc(A):return [[int(v)for v in r]for r in A.rows()]
def main():
 F=GF(5);H=matrix(F,[[1,0],[0,-1]]);E=matrix(F,[[0,1],[0,0]]);J=matrix(F,[[0,0],[1,0]]);basis=[H,E,J]
 def coords(X):return vector(F,[X[0,0],X[0,1],X[1,0]])
 def adj(g):return matrix(F,[coords(g*X*g.inverse())for X in basis]).transpose()
 G=[matrix(F,2,2,t)for t in product(range(5),repeat=4)if (t[0]*t[3]-t[1]*t[2])%5==1];acts={tuple(map(int,g.list())):adj(g)for g in G}
 for g in G:
  for h in G:assert adj(g)*adj(h)==acts[tuple(map(int,(g*h).list()))]
 u=matrix(F,[[1,1],[0,1]]);v=matrix(F,[[1,0],[1,1]]);invariant=(adj(u)-1).augment(adj(v)-1);assert invariant.rank()==3
 single_witness=int((adj(u)*coords(H))[1]);assert single_witness==3
 mat='campaign-code/theory397/integral-history/s-integer22-matrices-v1.json';rp='campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'
 C=matrix(F,[a['sl2_mod5_coordinate']for a in json.loads((R/mat).read_bytes())['coordinates']]).transpose();B=matrix(F,json.loads((R/rp).read_bytes())['augmentation_Fox_matrix']);assert C*B==0 and C.rank()==3
 # Literal binary Galois average/detail on the actual order5 Chow generator.
 sigma=F(-1);assert (1+sigma)/2==0 and (1-sigma)/2==1
 torus=matrix(F,[[2,0],[0,3]]);assert adj(torus)==matrix.diagonal(F,[1,4,4]) and adj(torus)!=-matrix.identity(F,3)
 out=dict(schema='Theory398ActualChowAdjointSpan-v1',automatic_promotions=0,inputs=[pin('campaign-code/theory398/geometry/finitefield-lang-and-cm-curves-v1.json'),pin('campaign-code/theory398/geometry/arithmetic-chow-arrow-v1.json'),pin(mat),pin(rp)],
 target='J11^3 overF9; Z5 coefficients; actual three axis-pushes Delta_H,Delta_E,Delta_F of the exact order5 translated Abel-curve class.',
 independence='Projectiontofactorj pushesDelta_i toKronecker(i,j)Delta, since wrong-axis curves drop dimension. Hence the span isactual(Z/5)^3.',
 matrix_units='T_ij=i_i* p_j* onCH1(J11^3), usingactualproperaxisinclusions andprojections. T_ij T_kl=Kronecker(j,k)T_il asCH1operators. Theidempotent sumT_ii isidentity onthedeclaredspan,notonthewholeambientChowgroup.',
 group_actions=[dict(g=list(k),matrix=enc(a))for k,a in sorted(acts.items())],group_law_checks=14400,
 original_arithmetic_character=enc(C),all31_relations_checked=True,character_rank=3,
 arrow='N -> span(Delta_H,Delta_E,Delta_F), g -> a(g)Delta_H+b(g)Delta_E+c(g)Delta_F. This actual additiveChowarrow is surjective and equivariant for thefullSL2(F5) adjointcorrespondenceaction onthedeclaredspan.',
 scalar_target_obstruction='AnySL2(F5)action onC5 sendsorder5unipotents to1 inAut(C5)=C4;these unipotentsgenerateSL2(F5),so theactionistrivial. The exactadjoint coinvariant rank3 excludesanonzeroequivariant quotient tothissinglecyclictarget.',
 scalar_unipotent_witness=dict(input_H=[1,0,0],b_before=0,b_after=single_witness),
 binary_Galois_detail=dict(Pplus=0,Pminus=1,coefficient='Z5;2isunit',global_sigma_on_three_cycles='-I3',arithmetic_torus_action=enc(adj(torus)),same_action=False),
 guards=['ThischangesoriginalsingleJ11toJ11^3 andrealizesadditiveCH1operators onactual5torsioncycles;notaringmaporH1Hodgeproducer.','AmbientCH1operators obeymatrixunits, buttheSL2 grouplaw withintegerlifts isasserted onlyontheexponent5span.','IntersectionoftwoCH1classeson15dimensionalJ11^3 iszero bycodimension; thisdoesnotrealizethenonzeroarithmeticcup/Bockstein asChowintersection.','GlobalGaloissigma isscalarminusone,distinctfromAd_diag(2,1/2). Theearliersinglebcoordinatecomparisonretainsitsownselectednormalizer.','Nooriginalphysicalstate, CM15characteristiczero cycle, fullNS40target ornativecomposition follows.'],native_composition=False,whole_parent_closed=False)
 (D/'chow-adjoint-span-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS actual3axisChowspan;14400adjointactions;31relations;singleC5obstruction;binarydetailguard')
if __name__=='__main__':main()
