#!/usr/bin/env python3
from theory166_building import PARAMETERS,full_panel,packet


def main():
 p=full_panel();assert len(p["packets"])==len(PARAMETERS)
 for q in PARAMETERS:
  row=packet(q);assert row["graph_betti"]==q**3;assert row["apartments_span_H1"]
  assert row["incidence"]["BBt_equals_qI_plus_J"]
  assert row["chamber_Hecke"]["quadratic"] and row["chamber_Hecke"]["braid"]
 print("theory166 building tests passed")
if __name__=="__main__":main()
