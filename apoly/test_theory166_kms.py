#!/usr/bin/env python3
from theory166_kms import VirtualIndex,full_panel,matrix_unit_kms,shift_kms


def main():
 assert matrix_unit_kms()["all_exact"]
 assert shift_kms()["all_exact"]
 x=VirtualIndex((1<<512)-1);assert x.shift(6).shift(35)==x.shift(210)
 p=full_panel();assert p["virtual_core"]["factor_queries_in_core"]==0
 assert p["factor_observer"]["factor_queries"]>0
 assert not p["scope_guards"]["Bost_Connes_Cstar_completion"]
 print("theory166 KMS tests passed")
if __name__=="__main__":main()
