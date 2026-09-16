#!/usr/bin/env python3
from theory166_multinode import cech_total_complex,cone_packet,full_panel,matrix_product,specialization_matrices


def main():
 c=cech_total_complex();assert c["square_zero"];assert c["betti"]=={0:1,1:2,2:0}
 m=specialization_matrices();assert m["chain_map"]
 cone=cone_packet();assert cone["square_zero"];assert cone["betti"]=={0:0,1:0,2:2}
 p=full_panel();assert p["variation"]["rank"]==2;assert not p["scope"]["derived_nearby_functor"]
 print("theory166 multinode tests passed")
if __name__=="__main__":main()
