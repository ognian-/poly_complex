#!/usr/bin/env python3
from theory166_integral import PATTERNS,PRIMES,full_panel,kernel_boundary_matrix,modular_homology


def main():
 p=full_panel()
 assert len(p["packets"])==len(PATTERNS)
 assert p["census"]["integrally_nonsplit"]>0
 for packet in p["packets"]:
  for prime in PRIMES: assert modular_homology(packet["exponents"],prime)["exact"]
  for degree in range(packet["top_degree"]+1):
   matrix,upper,lower=kernel_boundary_matrix(packet["exponents"],degree)
   assert len(matrix)==len(lower)
   assert not matrix or len(matrix[0])==len(upper)
 assert all(x["kernel_integral_homology"]["torsion"]==[] for x in p["packets"])
 print("theory166 integral tests passed")
if __name__=="__main__":main()
