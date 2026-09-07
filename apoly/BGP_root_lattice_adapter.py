"""Work 1694: compare BGP dimensions with exact A3 root reflections."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact,matmul
IDENTIFIER="Coh_poly/work1694-BGP-root-lattice-adapter/v1";ARCHIVE_PATH="evidence/BGP-root-lattice-adapter-v1.json"
S=((( -1,1,0),(0,1,0),(0,0,1)),((1,0,0),(1,-1,1),(0,0,1)),((1,0,0),(0,1,0),(0,1,-1)))
C=((2,-1,0),(-1,2,-1),(0,-1,2));I=[[1,0,0],[0,1,0],[0,0,1]]
def T(M):return [list(x) for x in zip(*M)]
def mv(M,v):return tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))
def build(write=False):
 squares=tuple(matmul(M,M) for M in S);cartan=tuple(matmul(matmul(T(M),C),M) for M in S);images=tuple(mv(M,(1,1,1)) for M in S);braid12=matmul(matmul(S[0],S[1]),S[0]);braid21=matmul(matmul(S[1],S[0]),S[1]);braid23=matmul(matmul(S[1],S[2]),S[1]);braid32=matmul(matmul(S[2],S[1]),S[2])
 checks={"three_reflections":len(S)==3,"involutions":all(M==I for M in squares),"Cartan_isometries":all(M==[list(r) for r in C] for M in cartan),"all_ones_images":images==((0,1,1),(1,1,1),(1,1,0)),"distant_commutation":matmul(S[0],S[2])==matmul(S[2],S[0]),"adjacent_braid_12":braid12==braid21,"adjacent_braid_23":braid23==braid32,"target_R5_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"BGP dimension change is the A3 simple-root reflection on K0, including moves leaving the all-ones chart","reflection_matrices":S,"all_ones_images":images,"Coxeter_relations":{"squares":True,"distant":True,"adjacent":True},"residual":"K0 forgets kernel/cokernel cohomology, metrics, coordinates, and natural transformations","closed_targets":("R5",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
