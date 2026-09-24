"""Checked middle-era proposal/control histories, never label-to-proof casts."""
import argparse,ast,gzip,hashlib,json,re
from pathlib import Path
from collections import Counter
from theory257_role_kernels import SnapshotSources,require,literal_assignment

ROOT=Path(__file__).resolve().parents[1]
DEBT=['Historical source disposition, not independent receiver-local proof.',
      'Preserve the actual input carrier, coinput compatibility, coefficient, branch, variance and realization guards.',
      'Ranking, membership, expected rejection and named native certificates cannot discharge these guards.']

class MiddleRouteKernels:
    def __init__(self,root=ROOT):self.sources=SnapshotSources(root);self.cache={}
    def tree(self,path):
        if path not in self.cache:self.cache[path]=ast.parse(self.sources.text(path))
        return self.cache[path]
    def matches(self,row):
        if row['collection']!='proof_routes':return False
        p=row['payload'];m=re.match(r'T(\d+)-',p['id'])
        if not m:return False
        n=int(m[1])
        return (n in (144,145) and p.get('role') in ('recursive grammar candidate','multi-observer pair','perturbation-stable pair candidate')) or (144<=n<=149 and p.get('role') in ('hostile control','prospective outcome')) or (147<=n<=149 and p.get('role')=='warning-free formal shadow')
    def feature(self,n,p):
        src=f'apoly/theory{n}_'+('search.py' if n==144 else 'reflection_integration.py');tree=self.tree(src)
        panel='theory144-grammar-search-panel.json' if n==144 else 'theory145-reflection-integration-panel.json'
        data=self.sources.data(panel);grammar=data if n==144 else data['grammar'];i=int(p['id'].rsplit('-',1)[1])
        spectral='SPECTRAL' in p['id']
        if spectral:
            panel='theory144-spectral-search-panel.json' if n==144 else panel
            data=self.sources.data(panel);chart=data if n==144 else data['chart'];r=chart['top_pairs'][i]
            field='top20_hits' if n==144 else 'top30_hits';require(p['route']==[r['source'],r['target']] and p['status']==('robust' if r[field]==4 else 'retained'),'spectral pair projection differs')
            claim={'source_pair':r,'operative_scope':'pair ranked under four perturbed graph observers; stability is a visibility property, not a native comparison map'}
        else:
            lane='relaxed_candidates' if 'RELAXED' in p['id'] else 'exact_candidates' if n==144 else 'strict_candidates';r=grammar[lane][i]
            require(p['route']==[*r['inputs'],r['output']] and p['status']==r['status'],'recursive route source projection differs')
            schemas={name:(set(required),output) for name,required,output in literal_assignment(tree,'SCHEMAS')}
            objects={name:{'lineage':lin,'features':set(fs),'status':st} for name,lin,fs,st in literal_assignment(tree,'RAW_OBJECTS')}
            required,output=schemas[r['schema']];inputs=r['inputs'];require(r['output']==output and all(x in objects for x in inputs),'feature interface absent')
            union=set().union(*(objects[x]['features'] for x in inputs));missing=required-union
            require(sorted(missing)==r['missing'] and r['arity']==len(inputs) and 2<=len(inputs)<=(4 if n==144 else 5),'exact feature debt/arity differs')
            if 'relaxed' not in lane:require(not missing and all(not required<=set().union(*(objects[y]['features'] for y in inputs if y!=x)) for x in inputs),'not actual minimal full facet cover')
            else:require(len(missing)==1 and all(objects[x]['features']&(required-missing) for x in inputs),'not an actual one-facet obligation')
            claim={'source_candidate':r,'required_features':sorted(required),'actual_missing_features':sorted(missing),
                   'operative_scope':'minimal cover or one-facet request over named object features; dependent ports and concrete carrier compatibility are not checked by the generator'}
            if n==145:require(grammar['dependent_port_compatibility_enforced'] is False and grammar['mixed_carrier_false_positives_retained'] is True,'unexpected dependent-port contract')
        return 'feature-cover-proposal-history',claim,DEBT,[self.sources.ref(src),self.sources.ref(panel)]
    def control(self,n,p):
        path=p['evidence'];data=self.sources.data(path);i=int(p['id'].rsplit('-',1)[1]);hostile=p['role']=='hostile control'
        src=f'apoly/theory{n}_'+('assurance.py' if n in (144,145,146,148) else 'reflection.py')
        if not hostile and n==148:src='apoly/theory148_reflection.py'
        tree=self.tree(src);refs=[self.sources.ref(path),self.sources.ref(src)]
        if hostile:
            if n<=146:
                key,r=sorted(data.items())[i];require(p['route']==[key,r['first_separator']] and p['status']=='rejected','hostile route projection differs')
                reasons=literal_assignment(tree,'FIRST');require(r['first_separator']==reasons[r['kind']],'native hostile separator differs')
            else:
                r=data[i];require(p['route']==[r['kind'],r['facet']] and p['status']=='rejected','hostile facet projection differs')
                require(r['observed']=='reject' and r['passed']==(r['expected']=='reject'),'native hostile assignment differs')
                if n in (148,149):
                    reasons=literal_assignment(tree,'REASONS' if n==148 else 'HOSTILE_REASONS')
                    expected=f'{r["facet"]} guard: {reasons[r["kind"]]}' if n==148 else reasons[r['kind']]
                    require(r['reason']==expected,'native hostile reason differs')
            original=f'theory{n}-hostile-controls.json';controls=self.sources.data(original);matches=[x for x in controls if x['id']==r['id']]
            require(len(matches)==1 and all(r.get(k)==v for k,v in matches[0].items()),'original hostile control binding differs');refs.append(self.sources.ref(original))
            claim={'original_control':matches[0],'source_outcome':r,
                   'operative_scope':'registered rejection of the displayed cast/facet; source generator writes reject/True and a keyed separator, not a fresh receiver test for each replica'}
            debt=DEBT+['The reason may be mathematically sound, but repeated control labels and expected==reject do not count as independent hostile executions.']
            return 'hostile-cast-obligation-history',claim,debt,refs
        r=data[i];field='status' if n==148 else 'verdict' if n==149 else 'outcome'
        require(p['route']==[r['packet'],r[field]] and p['status']==r[field] and p['authority']=='commitment-integrity-only','prospective outcome projection differs')
        original=f'theory{n}-prospective-commitments.jsonl';controls=self.sources.data(original);matches=[x for x in controls if x['id']==r['id']]
        require(len(matches)==1,'prospective ID absent/ambiguous');control=matches[0]
        require(r['packet']==control['packet'] and r.get('commitment')==control.get('commitment'),'prospective packet/hash binding differs');refs.append(self.sources.ref(original))
        if n<=146:
            outcomes=literal_assignment(tree,'OUTCOMES');require(r['outcome']==outcomes.get(r['packet'],'sealed-future-assurance-or-synthesis' if n==146 else 'sealed-future-phase'),'packet outcome table differs')
            scope='packet-to-outcome lookup after native work; not an individual prediction or construction execution'
        elif n==147:
            require(r['outcome']==('scoped-result-or-sharp-separator' if i%2==0 else 'scope-stop-retained'),'parity outcome template differs')
            scope='alternating construction-or-separator / scope-stop labels by source index; no per-instance receiver test is run'
        elif n==148:
            constructed=literal_assignment(tree,'constructed',function='prospective_outcomes');separators=literal_assignment(tree,'separators',function='prospective_outcomes')
            expected='constructed' if r['packet'] in constructed else 'sharp-separator' if r['packet'] in separators else 'scope-stop-retained';require(r['status']==expected,'constructed-set label differs')
            scope='packet-membership outcome classification; a constructed label is not this route\'s native constructor certificate'
        else:
            expected='construction-with-Gersten-exactness-separator' if r['packet'] in ('K2-mixed','two-parameter','Bloch-closure') else 'construction-and-rank-1644-monodromy-separator' if r['packet']=='matching-obstruction' else 'scoped-construction';require(r['verdict']==expected,'packet branch differs')
            scope='packet-name conditional outcome; retained source boundary is not an independently predicted answer'
        return 'prospective-commitment-history',{'source_commitment':control,'source_outcome':r,'operative_scope':scope},DEBT+['Repeated packet outcomes have family-level effective sample size; commitment integrity is not mathematical success.'],refs
    def formal(self,n,p):
        path=p['evidence'];panel=self.sources.data(path);i=int(p['id'].rsplit('-',1)[1]);name=panel['theorems'][i]
        require(p['route']==[name] and p['authority']=='Lean scoped shadow' and p['status']=='passed','formal source name projection differs')
        lean=panel.get('Lean_file',panel.get('file'));text=self.sources.text(lean)
        m=re.search(r'^(?:theorem|lemma)\s+'+re.escape(name)+r'\b',text,re.M);require(m is not None,'named formal declaration absent')
        boundary=re.search(r'\n(?=(?:theorem|lemma|def|inductive|structure|end)\b)',text[m.end():])
        end=m.end()+boundary.start() if boundary else len(text);decl=text[m.start():end]
        return 'formal-shadow-exact-declaration-address',{'declaration_name':name,'declaration':decl,
            'operative_scope':'source address of the displayed Lean type; arithmetic, inductive-tag and abstract assumption conclusions are not the semantic geometry suggested by the name'},DEBT+['No fresh Lean compile or proof of an external semantic interpretation is claimed.'],[self.sources.ref(path),self.sources.ref(lean,line=text[:m.start()].count('\n')+1)]
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(self.matches(row),'outside reviewed middle family');p,ref=self.sources.selected_occurrence(row);n=int(re.match(r'T(\d+)-',p['id'])[1]);src=f'apoly/theory{n}_atlas.py';self.sources.raw(src)
            if p['role'] in ('hostile control','prospective outcome'):k,c,d,refs=self.control(n,p)
            elif p['role']=='warning-free formal shadow':k,c,d,refs=self.formal(n,p)
            else:k,c,d,refs=self.feature(n,p)
            out.update(record_role_verified=True,kernel_id=k,source_ref=ref,retained_claim=c,retained_debt=d,support_sources=refs+[self.sources.ref(src)],disposition='supported-source-proposal-control-or-address')
        except (ValueError,KeyError,IndexError,TypeError) as e:out.update(disposition='requires-separate-middle-review',reason=str(e))
        return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);args=ap.parse_args();k=MiddleRouteKernels();rows=[json.loads(x) for x in gzip.open(ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')];out=[k.adjudicate(r) for r in rows if k.matches(r)];require(all(k.sources.verify_unchanged().values()),'source changed');dest=ROOT/args.output;require(not dest.exists() and dest.parent.resolve()==ROOT/'adjudication/theory257','invalid output')
    report={'schema':'theory257-middle-route-review/v1','records':out,'source_pins':k.sources.pins,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'counts':dict(Counter(r['disposition'] for r in out)),'automatic_promotions':0};dest.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps({'counts':report['counts'],'unsupported':{r['record_id']:r.get('reason') for r in out if not r['record_role_verified']}}))
if __name__=='__main__':main()
