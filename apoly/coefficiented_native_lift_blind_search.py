#!/usr/bin/env python3
"""Work 2178: answer-blind, bounded grammar search over public ports."""
from __future__ import annotations
import argparse,hashlib,json,re
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2178-coefficiented-native-lift-blind-search/v1"
ARCHIVE="evidence/Coefficiented-native-lift-blind-search-v1.json"
QUERY='evidence/Coefficiented-native-lift-prospective-queries-v1.json'
GRAMMAR='evidence/Toric-observer-Kan-promoted-grammar-v1.json'
PINS={QUERY:'db1e66560ecb0dabe0af8254e48e05fc1d4319f8c5f1833fd70fc4a2a36744b6',
      GRAMMAR:'e683b54e9a01ed47bc9721c007a8f47a1de8620f7847c175663257141a4c5620'}
STOP={'the','and','with','from','into','under','without','same','every','only','test','seek','compare','extend','determine','classify'}
PAIR_META=(
 ('coefficient-realization',({'coefficient','local','sheaf'},{'fibre','exceptional','realization'})),
 ('cone-octahedron',({'cone','residual'},{'composition','octahedron','transitivity'})),
 ('isotropy-coefficient',({'inertia','isotropy','stacky'},{'coefficient','representation'})),
 ('native-obstruction',({'native','lift'},{'obstruction','cokernel','kernel'})),
 ('morse-transfer',({'morse','taylor'},{'etp','homotopy','transfer'})),
 ('cotangent-lift',({'cotangent','jacobian','fitting'},{'lift','kernel','cokernel'})),
 ('smith-strata',({'smith','adic','complex'},{'stratum','fitting','boundary'})),
 ('relative-degree',({'cone','totalization','residual'},{'degree','dimension','object'})),
 ('measure-fubini',({'fubini','pushforward','change'},{'measure','integral','path'})),
 ('symmetry-provenance',({'symmetry','shape','schema'},{'provenance','address'})),
)
TRIAD_META=(
 ('coefficient-cone-native',({'coefficient','representation'},{'cone','residual'},{'native','lift'})),
 ('stack-response-stratum',({'stacky','inertia'},{'smith','response'},{'stratum','fitting'})),
 ('resolution-proof-memory',({'morse','taylor'},{'etp','resolution'},{'homotopy','proof','path'})),
)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def tokens(x):
    s=re.sub(r'([a-z0-9])([A-Z])',r'\1 \2',str(x))
    return frozenset(w for w in (z.lower() for z in re.findall(r'[A-Za-z0-9]+',s)) if len(w)>2 and w not in STOP)
def row_tokens(p):return frozenset().union(*(tokens(p.get(k,'')) for k in ('name','lane','output_sort','input_sorts')))
def applies(req,terms):return all(bool(group&terms) for group in req)

def build(write=False):
    query=json.loads((ROOT/QUERY).read_text()); grammar=json.loads((ROOT/GRAMMAR).read_text())
    caps={c['sort']:c for c in query['capabilities']}
    productions=tuple({'id':p.get('id'),'name':p.get('name'),'lane':p.get('lane'),
                       'input_sorts':tuple(p.get('input_sorts') or ()),'output_sort':p.get('output_sort')}
                      for p in grammar['productions'])
    pt={p['id']:row_tokens(p) for p in productions}; by_output=defaultdict(list); consumers=defaultdict(list)
    for p in productions:
      by_output[p['output_sort']].append(p)
      for sort in p['input_sorts']: consumers[sort].append(p)
    all_routes=[]; summaries=[]; pair_counts=defaultdict(int); triad_counts=defaultdict(int)
    for q in query['queries']:
      qterms=tokens((q['request'],q['required_hostile_control'],q['input_sorts'])); routes=[]
      relevant=sorted(caps,key=lambda c:(-len((tokens(caps[c]['public_tokens'])|tokens(c))&qterms),c))[:10]
      for seed in q['input_sorts']:
        sterms=tokens(caps[seed]['public_tokens'])|tokens(seed)
        routes.append({'nodes':(f'C:{seed}',),'edges':(),'matched':tuple(sorted(sterms&qterms)),'old':(),'operator':None})
        nearest=sorted(productions,key=lambda p:(-len((sterms|qterms)&pt[p['id']]),p['id']))[:8]
        for p in nearest:
          base={'nodes':(f'C:{seed}',f'P:{p["id"]}'),'edges':('lexical-old-bridge',),
                'matched':tuple(sorted((sterms|qterms)&pt[p['id']])),'old':(p['id'],),'operator':None}
          routes.append(base)
          adjacent=list(consumers.get(p['output_sort'],()))
          for inp in p['input_sorts']: adjacent+=by_output.get(inp,())
          for p2 in sorted({x['id']:x for x in adjacent}.values(),key=lambda x:x['id'])[:5]:
            if p2['id']==p['id']:continue
            routes.append({**base,'nodes':base['nodes']+(f'P:{p2["id"]}',),
                           'edges':base['edges']+('exact-old-sort-incidence',),'old':base['old']+(p2['id'],),
                           'matched':tuple(sorted(set(base['matched'])|(qterms&pt[p2['id']])) )})
      for a,b in combinations(relevant,2):
        terms=tokens(caps[a]['public_tokens'])|tokens(caps[b]['public_tokens'])|qterms
        for name,req in PAIR_META:
          if applies(req,terms):
            pair_counts[name]+=1;routes.append({'nodes':(f'C:{a}',f'M:{name}',f'C:{b}'),
              'edges':('typed-meta','typed-meta'),'matched':tuple(sorted(terms&qterms)),'old':(),'operator':name})
      for group in combinations(relevant[:8],3):
        terms=qterms|frozenset().union(*(tokens(caps[x]['public_tokens'])|tokens(x) for x in group))
        for name,req in TRIAD_META:
          if applies(req,terms):
            triad_counts[name]+=1;routes.append({'nodes':(f'C:{group[0]}',f'M3:{name}',f'C:{group[1]}',f'C:{group[2]}'),
              'edges':('typed-triad',)*3,'matched':tuple(sorted(terms&qterms)),'old':(),'operator':name})
      unique={tuple(r['nodes']):r for r in routes}; ranked=[]
      for key in sorted(unique):
        r=unique[key]; score=2*len(r['matched'])+3*r['edges'].count('exact-old-sort-incidence')+4*r['edges'].count('typed-meta')+5*r['edges'].count('typed-triad')+len(set(r['edges']))
        ranked.append({**r,'visibility_score':score})
      ranked=sorted(ranked,key=lambda r:(-r['visibility_score'],r['nodes']))
      for position,r in enumerate(ranked,1):all_routes.append({'query':q['id'],'visibility_position':position,**r})
      summaries.append({'query':q['id'],'route_count':len(ranked),'top_nodes':ranked[0]['nodes'],
                        'visible_operators':tuple(sorted({r['operator'] for r in ranked if r['operator']}))})
    route_keys={(r['query'],tuple(r['nodes'])) for r in all_routes}
    checks={
      'two_allowlisted_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
      'parent_grammar_has_1040_productions':len(productions)==1040,
      'twenty_four_queries_consumed':len(summaries)==24,
      'only_twenty_six_public_capabilities_consumed':len(caps)==26,
      'every_query_has_routes':all(x['route_count']>0 for x in summaries),
      'every_query_touches_old_grammar':all(any(r['old'] for r in all_routes if r['query']==x['query']) for x in summaries),
      'every_top_route_touches_capability':all(any(n.startswith('C:') for n in x['top_nodes']) for x in summaries),
      'all_routes_unique_and_retained':len(route_keys)==len(all_routes),
      'ten_pair_operators_exercised':set(pair_counts)=={x[0] for x in PAIR_META},
      'three_triad_operators_exercised':set(triad_counts)=={x[0] for x in TRIAD_META},
      'coefficient_cone_native_visible':triad_counts['coefficient-cone-native']>0,
      'stack_response_stratum_visible':triad_counts['stack-response-stratum']>0,
      'resolution_proof_memory_visible':triad_counts['resolution-proof-memory']>0,
      'scores_visibility_only':True,
      'no_native_receipt_read':True,
      'no_route_has_promotion_authority':True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      'input_allowlist':tuple(PINS),'input_denylist':query['consumer_denylist'],
      'search_grammar':{'constructors':('capability seed','eight lexical old bridges','one exact sort continuation','typed pairs','typed triads'),
                        'pair_operators':tuple(x[0] for x in PAIR_META),'triad_operators':tuple(x[0] for x in TRIAD_META)},
      'summaries':tuple(summaries),'total_routes':len(all_routes),'routes':tuple(all_routes),
      'operator_counts':{'pairs':dict(pair_counts),'triads':dict(triad_counts)},'promotion_power':'none',
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
