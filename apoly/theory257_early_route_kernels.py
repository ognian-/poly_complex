"""Exact early reflective-history projections; no receiver theorem promotion.

The inspected source generators distinguish proposals, typed closures, family
labelled heldouts, and declarations. This module certifies those distinctions,
not the mathematics denoted by names in their source ledgers.
"""
from __future__ import annotations
import argparse, ast, gzip, hashlib, json, re
from collections import Counter
from pathlib import Path
from theory257_role_kernels import SnapshotSources, require, literal_assignment
from theory257_adjudication import digest

ROOT=Path(__file__).resolve().parents[1]
THEORIES=(118,119,120,121,122,126,127,128)
SOURCES=[p for n in THEORIES for p in [f'apoly/theory{n}_integration.py',f'apoly/theory{n}_{"search" if n==118 else "reflection"}.py',*([f'apoly/theory{n}_adjudication.py'] if n<122 else [])]]
SOURCE_SET_SHA='c3443051ce8561fdbab2caed931afa2ebf6af01117d40b7b47b5c2c953eeb433'
DEBT=['Source-role judgment is not a newly checked receiver theorem.',
      'Retain actual coefficient, domain, variance, source/target maps and occurrence guards before reuse.',
      'A source native/proved label is retained as historical attribution, never used as this audit\'s proof.']

class EarlyRouteKernels:
    def __init__(self,root=ROOT):
        self.sources=SnapshotSources(root)
        for p in SOURCES:self.sources.raw(p)
        require(digest({p:self.sources.pins[p] for p in SOURCES})==SOURCE_SET_SHA,'early generator source set changed')
        self.cache={}

    @staticmethod
    def theory(row):
        m=re.search(r'atlas-deltas/theory(\d+)/',row['source_address']['path'])
        return int(m[1]) if m else None

    def matches(self,row):
        if row['collection']!='proof_routes':return False
        n=self.theory(row);p=row['payload']
        return n in THEORIES and (p.get('role') in {f'Theory{n} heuristic contact','Theory118 relaxed-search contact','Theory122 reflective route'} or p['id'].startswith(f'ATLAS:T{n}:'))

    def find(self,path,identifier):
        if path not in self.cache:self.cache[path]={r['id']:(r,i+1) for i,r in enumerate(self.sources.data(path))}
        require(identifier in self.cache[path],'source candidate ID absent')
        return self.cache[path][identifier]

    def heuristic(self,n,p):
        path=f'theory{n}-'+('native-search-adjudication.jsonl' if n==118 else 'reflection-candidates.jsonl')
        r,line=self.find(path,p['id']);refs=[self.sources.ref(path,line=line)]
        v=r if n==118 else self.cache.get(f'theory{n}-native-adjudication.jsonl',{}).get(p['id'])
        if n!=118:
            vp=f'theory{n}-native-adjudication.jsonl'
            if vp not in self.cache:self.cache[vp]={x['id']:(x,i+1) for i,x in enumerate(self.sources.data(vp))}
            v=self.cache[vp].get(p['id'])
            if v:v,vl=v;refs.append(self.sources.ref(vp,line=vl))
        expected={'id':r['id'],'role':f'Theory{n} heuristic contact' if n!=118 else 'Theory118 relaxed-search contact',
                  'source_sort':r['source_sort'],'target_sort':r['target_sort'],'route':r['production_path'],'pass':r['pass'],
                  **{x:r[x] for x in ('observer_agreement','first_separator','guard_debt','adapter_debt','residual_signature','novelty_coordinates')},
                  'status':v['native_disposition'] if v else 'candidate-unselected',
                  'evidence':v['native_evidence'] if v else [],'authority':v['native_authority'] if v else r['authority']}
        if n==121:expected.update(native_witness=v['native_witness'] if v else None,promoted_schema=v['promoted_schema'] if v else None)
        require(p==expected,'candidate/adjudication projection mismatch')
        claim={'source_sort':r['source_sort'],'target_sort':r['target_sort'],'pass':r['pass'],
               'source_candidate':r,'source_native_annotation':v,
               'operative_scope':'retained heuristic contact and its exact unresolved guards; native annotation is a separately cited source claim, not route-wide proof',
               'mechanism':'sort-name fixed-point reachability, observer overlap, relaxed guard/adapter contact, or masked producer request'}
        debt=DEBT+[f"First separating test: {r['first_separator']}",f"Guard debt: {r['guard_debt']}",f"Adapter debt: {r['adapter_debt']}"]
        if not r['production_path']:debt.append('An empty/missing-production result is bounded by this frozen grammar and search, not a nonexistence theorem.')
        return 'early-heuristic-obligation-history',claim,debt,refs

    def bivariant(self,p):
        files=['theory122-reflection-candidates.jsonl','theory122-reflection-query-deck.jsonl','theory122-reflection-meta-schemas.jsonl','theory122-native-adjudication.jsonl']
        hits=[]
        for path in files:
            for i,r in enumerate(self.sources.data(path)):
                if 'ATLAS:'+r['id']==p['id']:hits.append((path,i,r))
        require(len(hits)==1,'bivariant source identity absent or ambiguous');path,i,r=hits[0]
        require(p=={'id':'ATLAS:'+r['id'],'role':'Theory122 reflective route','status':r.get('verdict',r.get('pass','candidate')),'authority':r['authority'],'payload':r},'bivariant projection differs')
        pass_=r.get('pass');scope={
            'B0-parent':'fixed-point reachability of inherited rule sort names, not fresh input instances',
            'B0-native':'registered source-native arrow with work pointer, not replayed native construction',
            'BG':'geometry-transport request; observer similarity supplies no transport',
            'BR':'receiver-realization request; observer similarity supplies no realization',
            'B11':'two independent geometry/realization debts; holonomy retained, square not filled',
            'BL-local':'local atlas contact assigned bidegree; no geometric comparison follows',
            'BM-rule':'meta proposal groups common first observer and rotates operator names, not a proof-producing rule',
            'MASK':'separator-family mask; semantic question not frozen and no predictive discovery evidence',
        }.get(pass_,'separately registered native-scoped adjudication; source work needed for theorem reuse')
        return 'bivariant-reflection-history',{'source_row':r,'operative_scope':scope},DEBT,[self.sources.ref(path,line=i+1)]

    def mixed(self,n,p):
        kind=p['id'].split(':')[2];i=int(p['id'].split(':')[-1]);refs=[]
        files={'rule-schema':'rule-schemas','reflection-candidate':'reflection-candidates','heldout-validation':'heldout-results','native-adjudication':'native-adjudication'}
        if kind in files:
            path=f'theory{n}-{files[kind]}.jsonl';r=self.sources.data(path)[i];refs.append(self.sources.ref(path,line=i+1))
            status=r.get('verdict',r.get('result',r.get('status','visible') if n!=126 else 'visible'))
            expected={'id':p['id'],'role':kind,'status':status,'authority':r.get('authority','heuristic-visibility-only'),'payload':r}
        elif kind=='hostile':
            path=f'theory{n}-hostile-controls.json';name,r=sorted(self.sources.data(path).items())[i];r={'name':name,**r}
            refs.append(self.sources.ref(path,json_pointer='/'+name));expected={'id':p['id'],'role':'hostile falsifier','status':'passing-negative-control','authority':'negative-scope-assurance','payload':r}
        elif kind=='partial':
            path=f'theory{n}-reflection-panel.json';r=self.sources.data(path)['partial_similarities'][i];refs.append(self.sources.ref(path,json_pointer=f'/partial_similarities/{i}'))
            expected={'id':p['id'],'role':'partial similarity','status':r['status'],'authority':'heuristic-visibility-only','payload':r}
        elif kind=='lean':
            path=f'evidence/Theory{n}-formal-hostile-assurance-v1.json';r={'name':self.sources.data(path)['formal_statements'][i]};refs.append(self.sources.ref(path,json_pointer=f'/formal_statements/{i}'))
            expected={'id':p['id'],'role':'formal statement','status':'Lean-warning-free','authority':'formal-scoped','payload':r}
        elif kind=='adapter':
            path='theory127-joint-comparison-panel.json';r=self.sources.data(path)['promoted_adapters'][i];refs.append(self.sources.ref(path,json_pointer=f'/promoted_adapters/{i}'))
            expected={'id':p['id'],'role':'guarded adapter','status':'native-promoted-scoped','authority':'native','payload':r}
        else:raise ValueError('unreviewed mixed sidecar kind')
        require(p==expected,'early mixed source projection mismatch')
        claim={'source_row':r};debt=list(DEBT)
        tree=ast.parse(self.sources.text(f'apoly/theory{n}_reflection.py'))
        if kind=='heldout-validation':
            masks=f'theory{n}-prospective-heldouts.jsonl';m=self.sources.data(masks)[i];refs.append(self.sources.ref(masks,line=i+1))
            require(r['id']==m['id'] and r['family']==m['family'] and r['mask_hash']==m['separator_hash'],'heldout mask binding differs')
            if n==126:
                require(r['answer_opened'] is False and r['result']=='mask-integrity-and-guard-evaluation-pass','unexpected T126 evaluation')
                scope='answer-closed mask/arity/guard evaluation; no answer prediction or instance proof was run'
            else:
                counter=sum(x['family']==m['family'] for x in self.sources.data(masks)[:i+1])
                h=hashlib.sha256(f'Theory{n}|{m["family"]}|{counter}|answer-free|2026-09-12'.encode()).hexdigest()
                require(r['mask_integrity']==(h==m['separator_hash']),'heldout hash check differs')
                outcomes=literal_assignment(tree,'outcome' if n==127 else 'outcomes',function='heldouts')
                hostile=m.get('search_status',m.get('lane'))=='hostile-control'
                require(r['result']==('hostile-rejected' if hostile else outcomes[m['family']]),'heldout family result differs')
                scope='post-native family-outcome annotation attached to a correctly bound mask; generator selects result by family lookup, not per-instance proof execution'
                debt.append('Replicated family outcome rows are not independent mathematical tests or discovery hits.')
            claim.update(mask=m,operative_scope=scope)
        elif kind=='rule-schema':
            rules=literal_assignment(tree,'RULES');rr=rules[i]
            require(r==dict(zip(('id','name','inputs','output','status'),rr)),'rule literal differs')
            claim['operative_scope']='typed multi-input declaration; closure tests input sort membership and source status, not actual carriers or theorem hypotheses'
            debt.append('Each listed coinput is a separate obligation; native closure assumes FACTS by name.')
        elif kind=='reflection-candidate':
            require(r['score']==3*r['impact']+2*r['connectivity']+2*r['novelty']+r['feasibility']-2*r['adapter_debt'],'candidate priority score differs')
            claim['operative_scope']='ranked open adapter proposal; weighted editorial scores have no proof authority'
        elif kind=='native-adjudication':
            claim['operative_scope']='historical typed disposition assembled from named rule closure, ranked candidate or hostile table; preserve selected candidate and separate native evidence obligations'
        elif kind=='hostile':
            require(r['rejected'] is True and bool(r['first_separator']),'hostile lacks separator')
            claim['operative_scope']='registered rejection of the displayed implication, with explicit separating obligation; not a blanket theorem about every input'
            claim['target_test']={'proposal':r['proposal'],'first_separator':r['first_separator']}
        elif kind=='lean':
            lean=f'env-lean/EnvLean/Theory{n}Core.lean';text=self.sources.text(lean)
            m=re.search(r'^theorem\s+'+re.escape(r['name'])+r'\s*:',text,re.M);require(m is not None,'named Lean theorem absent')
            end=text.find('\n\n',m.start());decl=text[m.start():end if end>=0 else len(text)]
            claim.update(operative_scope='exact Lean declaration address; arithmetic equalities and distinct inductive tags prove only their displayed type, not the semantic geometry in the name',declaration=decl)
            refs.append(self.sources.ref(lean,line=text[:m.start()].count('\n')+1))
            debt.append('No Lean replay is claimed here; declaration/source interpretation is checked. Semantic interpretation needs independent binding.')
        elif kind=='adapter':
            require(r['name']=='gorenstein.finite-rank-relift' and r['guard']=='explicit paired coordinate chart','unreviewed adapter')
            source='apoly/theory127_joint_comparison.py';refs.append(self.sources.ref(source))
            claim['operative_scope']='declared finite paired-coordinate relift; its 612-dimensional chart uses computed perfect pairings at source prime runs, not arbitrary characteristic-zero or analytic comparison'
        else:claim['operative_scope']='explicit partial similarity with the missing comparison retained'
        return 'early-'+kind+'-source-role',claim,debt,refs

    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(self.matches(row),'not an inspected early route family');p,ref=self.sources.selected_occurrence(row);n=self.theory(row)
            kernel,claim,debt,refs=self.heuristic(n,p) if n<122 else self.bivariant(p) if n==122 else self.mixed(n,p)
            out.update(record_role_verified=True,kernel_id=kernel,disposition='supported-source-role-and-obligation',source_ref=ref,
                       retained_claim=claim,retained_debt=debt,support_sources=refs+[self.sources.ref(x) for x in SOURCES if f'theory{n}_' in x])
        except (ValueError,KeyError,IndexError,TypeError) as e:out.update(disposition='requires-separate-source-review',reason=str(e))
        return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);args=ap.parse_args()
    rows=[json.loads(x) for x in gzip.open(ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')]
    k=EarlyRouteKernels();out=[k.adjudicate(r) for r in rows if k.matches(r)]
    require(all(k.sources.verify_unchanged().values()),'source changed during audit')
    dest=ROOT/args.output;require(dest.parent.resolve()==ROOT/'adjudication/theory257' and not dest.exists(),'invalid/existing output')
    result={'schema':'theory257-early-route-review/v1','checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':out,'source_pins':k.sources.pins,'counts':dict(Counter(x['disposition'] for x in out)),'kernel_counts':dict(Counter(x.get('kernel_id','unsupported') for x in out)),'automatic_promotions':0}
    dest.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps({**{x:result[x] for x in ('counts','kernel_counts')},'unsupported':{x['record_id']:x.get('reason') for x in out if not x['record_role_verified']}}))

if __name__=='__main__':main()
