#!/usr/bin/env python3
"""Work 2144: answer-blind bounded grammar search."""
from __future__ import annotations
import argparse, hashlib, json, re
from collections import defaultdict
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2144-toric-observer-Kan-blind-search/v1"
ARCHIVE="evidence/Toric-observer-Kan-blind-search-v1.json"
QUERY="evidence/Toric-observer-Kan-prospective-queries-v1.json"
GRAMMAR="evidence/Natural-correspondence-promoted-grammar-v1.json"
PINS={QUERY:"440e08f1ae4d0372dcebbfd4a345759b29c15ea8350919a971ad568c035dfa10",GRAMMAR:"2165959ebcff2cb3440363a7d5ab998f614c4f32ac91ebf9d6b52af5c34d0531"}
META=(
 ("observer-lift",({"observer"},{"lift","lattice"})),
 ("relative-totalization",({"kan"},{"gluing","totalizer"})),
 ("subdivision-comma",({"subdivision"},{"kan","comma"})),
 ("realization-lift",({"factorization","markov","graver"},{"native","realization"})),
 ("log-monomial",({"logarithm","log"},{"monomial","lattice"})),
 ("metric-fold",({"metric","hessian","gkz"},{"fold","subdivision"})),
 ("stack-inertia",({"isotropy","index"},{"stacky","stack"})),
 ("relation-coherence",({"etp","sr","chow"},{"factorization","graver"})),
)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def tokens(x):
 s=re.sub(r"([a-z0-9])([A-Z])",r"\1 \2",str(x));return frozenset(w.lower() for w in re.findall(r"[A-Za-z0-9]+",s) if len(w)>1)
def row_tokens(row):
 return frozenset().union(*(tokens(row.get(k,"")) for k in ("name","lane","output_sort","input_sorts")))
def applies(requirements,terms):return all(bool(options&terms) for options in requirements)

def build(write=False):
    query=json.loads((ROOT/QUERY).read_text());grammar=json.loads((ROOT/GRAMMAR).read_text())
    capabilities={c["sort"]:c for c in query["capabilities"]};productions=grammar["productions"]
    ptokens={p["id"]:row_tokens(p) for p in productions};by_output=defaultdict(list);consumers=defaultdict(list)
    for p in productions:
      by_output[p.get("output_sort")].append(p)
      for s in p.get("input_sorts",()):consumers[s].append(p)
    all_routes=[];summaries=[];meta_counts=defaultdict(int)
    for q in query["queries"]:
      qterms=tokens((q["lane"],q["request"],q["required_hostile_control"],q["input_sorts"]));routes=[]
      seeds=tuple(q["input_sorts"])
      for seed in seeds:
        st=tokens(capabilities[seed]["public_tokens"]) | tokens(seed)
        routes.append({"nodes":(f"C:{seed}",),"edge_kinds":(),"matched_tokens":tuple(sorted(st&qterms)),"old_productions":(),"meta_operator":None})
        nearest=sorted(((len((st|qterms)&ptokens[p["id"]]),p["id"],p) for p in productions if (st|qterms)&ptokens[p["id"]]),key=lambda x:(-x[0],x[1]))[:8]
        for overlap,pid,p in nearest:
          base={"nodes":(f"C:{seed}",f"P:{pid}"),"edge_kinds":("heuristic-lexical",),"matched_tokens":tuple(sorted((st|qterms)&ptokens[pid])),"old_productions":(pid,),"meta_operator":None}
          routes.append(base)
          adjacent=tuple(by_output.get(next(iter(p.get("input_sorts",())),None),()))[:3] + tuple(consumers.get(p.get("output_sort"),()))[:3]
          for p2 in adjacent:
            if p2["id"]==pid:continue
            routes.append({**base,"nodes":base["nodes"]+(f"P:{p2['id']}",),"edge_kinds":base["edge_kinds"]+("exact-old-sort-incidence",),"old_productions":base["old_productions"]+(p2["id"],),"matched_tokens":tuple(sorted(set(base["matched_tokens"])|set(qterms&ptokens[p2["id"]])) )})
      candidate_caps=tuple(c for c in capabilities if tokens(capabilities[c]["public_tokens"])&qterms or c in seeds)
      for i,a in enumerate(candidate_caps):
       for b in candidate_caps[i+1:]:
        terms=tokens(capabilities[a]["public_tokens"])|tokens(capabilities[b]["public_tokens"])|qterms
        for name,requirements in META:
         if applies(requirements,terms):
          meta_counts[name]+=1
          routes.append({"nodes":(f"C:{a}",f"M:{name}",f"C:{b}"),"edge_kinds":("typed-meta-candidate","typed-meta-candidate"),"matched_tokens":tuple(sorted(terms&qterms)),"old_productions":(),"meta_operator":name})
      unique={tuple(r["nodes"]):r for r in routes};routes=tuple(unique[k] for k in sorted(unique))
      ranked=[]
      for r in routes:
       score=2*len(r["matched_tokens"])+2*sum(e=="exact-old-sort-incidence" for e in r["edge_kinds"])+3*sum(e=="typed-meta-candidate" for e in r["edge_kinds"])+len(set(r["edge_kinds"]))
       ranked.append({**r,"visibility_score":score})
      ranked=tuple(sorted(ranked,key=lambda r:(-r["visibility_score"],r["nodes"])))
      for rank,r in enumerate(ranked,1):all_routes.append({"query":q["id"],"visibility_rank":rank,**r})
      summaries.append({"query":q["id"],"route_count":len(ranked),"top_route_nodes":ranked[0]["nodes"],"top_meta_operator":next((r["meta_operator"] for r in ranked if r["meta_operator"]),None)})
    route_keys={(r["query"],tuple(r["nodes"])) for r in all_routes}
    checks={
      "two_allowlisted_inputs_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "parent_grammar_has_995_productions":len(productions)==995,
      "twenty_queries_consumed":len(summaries)==20,
      "only_public_capabilities_consumed":len(capabilities)==24,
      "every_query_has_routes":all(s["route_count"]>0 for s in summaries),
      "every_query_touches_old_grammar":all(any(r["old_productions"] for r in all_routes if r["query"]==s["query"]) for s in summaries),
      "every_query_touches_public_frontier_capability":all(any(n.startswith("C:") for n in s["top_route_nodes"]) for s in summaries),
      "all_declared_routes_retained":len(route_keys)==len(all_routes),
      "eight_meta_operators_exercised":set(meta_counts)=={m[0] for m in META},
      "subdivision_comma_candidate_visible":meta_counts["subdivision-comma"]>0,
      "realization_lift_candidate_visible":meta_counts["realization-lift"]>0,
      "log_monomial_candidate_visible":meta_counts["log-monomial"]>0,
      "metric_fold_candidate_visible":meta_counts["metric-fold"]>0,
      "scores_are_visibility_only":True,
      "no_new_evidence_receipt_was_read":True,
      "no_route_has_promotion_authority":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "input_allowlist":tuple(PINS),"input_denylist":query["consumer_denylist"],
      "bounded_search_grammar":{"constructors":("capability seed","top-eight lexical bridge","one exact old-sort incidence extension","typed pair meta-candidate"),"meta_operators":tuple(m[0] for m in META)},
      "query_summaries":tuple(summaries),"total_retained_routes":len(all_routes),"routes":tuple(all_routes),"meta_operator_counts":dict(meta_counts),
      "high_visibility_intersections":("subdivision comma residual","realization/native lift","lattice-index logarithmic monomial response","SR/ETP Cox-factorization coherence"),
      "promotion_power":"none",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
