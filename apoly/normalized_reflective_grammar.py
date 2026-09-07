"""Work 1759: normalize all 607 persistent grammar entries as spans."""
from collections import Counter
from cotangent_ramification_common import sha256_path
from reflective_rule_common import normalized_grammar,authority_class,GRAMMAR_PATH
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1759-normalized-reflective-grammar/v1"
ARCHIVE="evidence/normalized-reflective-grammar-v1.json"


def build(write=False):
    rules=normalized_grammar();ground=tuple(r for r in rules if r["kind"]=="ground-production")
    schemas=tuple(r for r in rules if r["kind"]=="schema-template")
    sorts={r["right"] for r in ground}|{s for r in ground for s in r["left"]}
    classes=Counter(authority_class(r["status"]) for r in rules)
    signatures={(r["left"],r["right"],r["guards"],r["rank_effect"],r["residual"]) for r in ground}
    checks={
        "all_607_rules_normalized":len(rules)==607,
        "559_ground_productions":len(ground)==559,
        "48_schema_templates":len(schemas)==48,
        "1017_declared_sorts":len(sorts)==1017,
        "all_interfaces_match_arity":all(len(r["interface"])==r["arity"] for r in rules),
        "all_ground_rules_have_outputs":all(r["right"] for r in ground),
        "schemas_not_given_invented_outputs":all(r["right"] is None for r in schemas),
        "ground_structural_signatures_unique":len(signatures)==559,
        "candidate_authority_retained":classes["heuristic-or-review"]>0,
        "obstruction_authority_retained":classes["obstruction"]>0,
        "grammar_source_pinned":bool(sha256_path(GRAMMAR_PATH)),
    }
    body={
        "source":GRAMMAR_PATH,"source_sha256":sha256_path(GRAMMAR_PATH),
        "rules":rules,"counts":{"all":len(rules),"ground":len(ground),"schemas":len(schemas),"sorts":len(sorts)},
        "authority_classes":tuple(sorted(classes.items())),
        "span_convention":"left tuple <- slot-indexed typed interface -> right sort; schema templates keep formal slots and no fabricated sort",
        "normalization_authority":"representation only; status, guards, residual, evidence and original id are preserved verbatim",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
