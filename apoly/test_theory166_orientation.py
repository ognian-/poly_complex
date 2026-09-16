#!/usr/bin/env python3
from theory166_orientation import audit


def main():
    panel=audit(); rows=panel["classification"]["rows"]
    assert len(rows)==38
    assert sum(panel["classification"]["counts"].values())==38
    assert all(row["all_edges_evidenced"] for row in rows)
    assert all(not row["line"]["canonical_generator"] for row in rows)
    assert all(not row["semantic_line_promoted"] for row in rows
               if row["category"].endswith("not-promoted"))
    assert panel["semantic_sidecar"]["promoted_count"]+panel["semantic_sidecar"]["withheld_count"]==38
    print("theory166 orientation tests passed")


if __name__=="__main__":main()
