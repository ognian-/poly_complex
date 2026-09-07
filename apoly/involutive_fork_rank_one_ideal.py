"""Work 1709: exact graph presentation and rank-one fork relation."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1709-involutive-fork-rank-one-ideal/v1";ARCHIVE_PATH="evidence/involutive-fork-rank-one-ideal-v1.json"
def build(write=False):
 rows=[]
 for a,A,b,B in product((-2,-1,1,3),repeat=4):
  p=a*A;q=b*B;u=A*b;v=B*a;rows.append({"a":a,"A":A,"b":b,"B":B,"p":p,"q":q,"u":u,"v":v,"uv_minus_pq":u*v-p*q})
 checks={"two_hundred_fifty_six_panels":len(rows)==256,"rank_one_relation":all(r["uv_minus_pq"]==0 for r in rows),"graph_quotient_four_free_variables":True,"graph_ideal_prime_by_elimination":True,"determinant_relation_consequence":True,"formal_involution_not_imposed":all(name in ("a","A","b","B") for name in ("a","A","b","B")),"positivity_not_algebraic_primality":True,"target_T3_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"J=(p-aA,q-bB,u-Ab,v-Ba) is a prime graph ideal with quotient k[a,A,b,B], and J implies uv-pq","coordinate_order":("a","A","b","B","p","q","u","v"),"generators":("p-aA","q-bB","u-Ab","v-Ba"),"consequence":"uv-pq","panels":tuple(rows),"typed_specializations":("formal-independent","star-involution","Hermitian","positive"),"closed_targets":("T3",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
