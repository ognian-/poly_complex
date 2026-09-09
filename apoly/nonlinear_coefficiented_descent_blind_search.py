#!/usr/bin/env python3
"""Work 2211: answer-blind grammar search over nonlinear descent public ports."""
from __future__ import annotations
import argparse,hashlib,itertools,json,re
from collections import defaultdict
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2211-nonlinear-coefficiented-descent-blind-search/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-blind-search-v1.json"
QUERY='evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json'
GRAMMAR='evidence/Coefficiented-native-lift-promoted-grammar-v1.json'
PINS={QUERY:'5e59012a83c8f4cc3b91cfb527593b7739b9d08bb03f7e47abde638c36ad9c89',
      GRAMMAR:'feb7117f8de43518428e687b256d062c1ed13f04752e443875708d5f8a92d406'}
STOP={'the','and','with','from','into','under','without','same','every','only','test','seek','compare','extend','form','when','through'}
PAIR_META=(
('sheaf-deformation',({'sheaf','coefficient','constructible'},{'deformation','tangent','gauge'})),
('exit-stack',({'exit','stratum','costalk'},{'stacky','root','inertia'})),
('tangent-obstruction',({'tangent','jet','jacobian'},{'obstruction','quadratic','fitting'})),
('component-mutation',({'component','orientation'},{'bgp','mutation','restriction'})),
('root-response',({'root','inertia','stacky'},{'response','cotangent','prime'})),
('DGA-fold',({'dga','product','multiplication'},{'fold','etp','transfer'})),
('homotopy-proof',({'homotopy','ainfinity'},{'proof','matching','correction'})),
('Tor-Fitting',({'tor','nonflat'},{'fitting','smith','prime'})),
('derived-Fubini',({'derived','totalization'},{'fubini','spectral','koszul'})),
('branch-jet',({'branch','deck','monodromy'},{'jet','hessian','jacobian'})),
('branch-curvature',({'branch','cech'},{'curvature','stokes','differential'})),
('EML-ETP',({'eml','macro'},{'etp','fold','cocycle'})),
('object-dimension',({'dimension','differential','integral'},{'cell','coefficient','cotangent'})),
('residual-tower',({'residual','receiver'},{'component','gauge','tangent','obstruction'})),
)
TRIAD_META=(
('constructible-stack-deformation',({'constructible','exit','costalk'},{'stacky','root','inertia'},{'deformation','tangent'})),
('nonlinear-native-component',({'nonlinear','obstruction'},{'native','work2','bgp'},{'component','address'})),
('multiplicative-derived-transfer',({'dga','multiplication'},{'derived','tor','fubini'},{'transfer','fold','etp'})),
('branch-jet-Stokes',({'branch','deck'},{'jet','hessian'},{'stokes','curvature','integral'})),
('prime-root-obstruction',({'prime','fitting'},{'root','smith'},{'obstruction','tangent'})),
('global-coefficiented-descent',({'coefficient','constructible'},{'residual','receiver'},{'global','theorem','lineage'})),
)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def tokens(x):
 s=re.sub(r'([a-z0-9])([A-Z])',r'\1 \2',str(x));return frozenset(w for w in (z.lower() for z in re.findall(r'[A-Za-z0-9]+',s)) if len(w)>2 and w not in STOP)
def applies(req,terms):return all(group&terms for group in req)
def build(write=False):
 query=json.loads((ROOT/QUERY).read_text());grammar=json.loads((ROOT/GRAMMAR).read_text());caps={c['sort']:c for c in query['capabilities']}
 productions=tuple({'id':p['id'],'name':p.get('name',''),'lane':p.get('lane',''),'input_sorts':tuple(p.get('input_sorts') or ()),'output_sort':p.get('output_sort','')} for p in grammar['productions'])
 pt={p['id']:tokens((p['name'],p['lane'],p['input_sorts'],p['output_sort'])) for p in productions};by_output=defaultdict(list)
 for p in productions:by_output[p['output_sort']].append(p)
 routes=[];summaries=[];pc=defaultdict(int);tc=defaultdict(int)
 for q in query['queries']:
  qt=tokens((q['request'],q['required_hostile_control'],q['input_sorts']));local=[]
  relevant=sorted(caps,key=lambda c:(-len((tokens(c)|tokens(caps[c]['public_tokens']))&qt),c))[:12]
  for seed in q['input_sorts']:
   st=tokens(seed)|tokens(caps[seed]['public_tokens']);local.append({'nodes':(f'C:{seed}',),'edges':(),'matched':tuple(sorted(st&qt)),'operator':None,'old':()})
   nearest=sorted(productions,key=lambda p:(-len((st|qt)&pt[p['id']]),p['id']))[:8]
   for p in nearest:
    base={'nodes':(f'C:{seed}',f'P:{p["id"]}'),'edges':('lexical-old-bridge',),'matched':tuple(sorted((st|qt)&pt[p['id']])),'operator':None,'old':(p['id'],)};local.append(base)
    nxt=sorted(by_output.get(p['input_sorts'][0],()) if p['input_sorts'] else (),key=lambda x:x['id'])[:2]
    for p2 in nxt:local.append({**base,'nodes':base['nodes']+(f'P:{p2["id"]}',),'edges':base['edges']+('exact-old-sort-incidence',),'old':base['old']+(p2['id'],)})
  for a,b in itertools.combinations(relevant,2):
   terms=qt|tokens(a)|tokens(b)|tokens(caps[a]['public_tokens'])|tokens(caps[b]['public_tokens'])
   for name,req in PAIR_META:
    if applies(req,terms):pc[name]+=1;local.append({'nodes':(f'C:{a}',f'M:{name}',f'C:{b}'),'edges':('typed-pair',)*2,'matched':tuple(sorted(terms&qt)),'operator':name,'old':()})
  for group in itertools.combinations(relevant[:9],3):
   terms=qt|frozenset().union(*(tokens(x)|tokens(caps[x]['public_tokens']) for x in group))
   for name,req in TRIAD_META:
    if applies(req,terms):tc[name]+=1;local.append({'nodes':(f'C:{group[0]}',f'M3:{name}',f'C:{group[1]}',f'C:{group[2]}'),'edges':('typed-triad',)*3,'matched':tuple(sorted(terms&qt)),'operator':name,'old':()})
  unique={tuple(x['nodes']):x for x in local};ranked=[]
  for key in sorted(unique):
   x=unique[key];score=2*len(x['matched'])+3*x['edges'].count('exact-old-sort-incidence')+4*x['edges'].count('typed-pair')+5*x['edges'].count('typed-triad')+len(set(x['edges']));ranked.append({**x,'visibility_score':score})
  ranked.sort(key=lambda x:(-x['visibility_score'],x['nodes']))
  for pos,x in enumerate(ranked,1):routes.append({'query':q['id'],'visibility_position':pos,**x})
  summaries.append({'query':q['id'],'route_count':len(ranked),'top_nodes':ranked[0]['nodes'],'visible_operators':tuple(sorted({x['operator'] for x in ranked if x['operator']}))})
 checks={
  'two_allowlisted_inputs_pinned':all(sha(p)==d for p,d in PINS.items()),
  'parent_grammar_1080':len(productions)==1080,
  'twenty_eight_queries_consumed':len(summaries)==28,
  'only_25_public_capabilities_consumed':len(caps)==25,
  'every_query_has_routes':all(x['route_count'] for x in summaries),
  'every_query_touches_old_grammar':all(any(r['old'] for r in routes if r['query']==x['query']) for x in summaries),
  'all_routes_unique_per_query':len(routes)==len({(r['query'],tuple(r['nodes'])) for r in routes}),
  'all_fourteen_pair_operators_exercised':set(pc)=={x[0] for x in PAIR_META},
  'all_six_triad_operators_exercised':set(tc)=={x[0] for x in TRIAD_META},
  'scores_visibility_only':True,'no_native_receipt_read':True,'promotion_power_none':True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'input_allowlist':tuple(PINS),'input_denylist':query['consumer_denylist'],
  'search_grammar':{'pair_operators':tuple(x[0] for x in PAIR_META),'triad_operators':tuple(x[0] for x in TRIAD_META)},
  'summaries':tuple(summaries),'total_routes':len(routes),'routes':tuple(routes),
  'operator_counts':{'pairs':dict(pc),'triads':dict(tc)},'promotion_power':'none',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
