"""Reviewed early work archives and literal incidence registrations, not proofs."""
import argparse, ast, gzip, hashlib, json, re
from pathlib import Path
from collections import Counter
from theory257_role_kernels import SnapshotSources, require, RoleKernels, dict_fields, projection_value, literal_environment, literal_groupings, literal_assignment
from theory257_adjudication import digest

ROOT=Path(__file__).resolve().parents[1]
PATHS={n:f'apoly/theory{n}_'+('integration' if n<143 else 'atlas')+'.py' for n in range(116,150)}

class RegistrationKernels:
    def __init__(self,root=ROOT):
        self.sources=SnapshotSources(root);self.trees={};self.groups={};self.specific={}
        for n,p in PATHS.items():self.trees[n]=ast.parse(self.sources.text(p))

    @staticmethod
    def theory(row):
        m=re.search(r'atlas-deltas/theory(\d+)/',row['source_address']['path'])
        return int(m[1]) if m else None

    def matches(self,row):
        return self.theory(row) in PATHS and (row['collection']=='higher_cells' or
            row['collection']=='proof_routes' and row['payload'].get('role') in ('campaign receipt','native campaign receipt'))

    def work(self,n,p):
        m=re.fullmatch(rf'T{n}-WORK-(\d+)',p['id']);require(m is not None,'work route ID not exact')
        w=int(m[1]);ev=p.get('evidence');receipt,refs=RoleKernels._work_evidence(self,n,w,ev,require_work_link=False,allow_document_link=True)
        # Source generators either scan receipts by work, or use Work markdown.
        # In either case native receipt work identity is load-bearing.
        require(receipt.get('work')==w,'receipt work mismatch')
        tree=self.trees[n];templates=[]
        for node in ast.walk(tree):
            fields=dict_fields(node)
            if fields is None or not {'id','role','evidence'}<=fields.keys():continue
            try:role=ast.literal_eval(fields['role'])
            except (ValueError,TypeError):continue
            if role not in ('campaign receipt','native campaign receipt'):continue
            for carrier in (ev,{w:ev}):
                env={**literal_environment(tree),'work':w,'w':w,'status':p['status'],'receipt':ev,'e':ev,
                     'evidence':carrier,'ev':{w:ev},'__work_evidence__':ev}
                try:expected=projection_value(node,env)
                except (ValueError,KeyError,TypeError):continue
                if digest(expected)==digest(p):templates.append(node.lineno)
        require(templates,'receipt not exact inspected native template')
        refs.append(self.sources.ref(PATHS[n],line=min(templates)))
        return 'work-archive-registration',{'work':w,'claim':receipt.get('claim',receipt.get('work_document_claim')),
            'document':receipt['document'],'declared_authority':receipt.get('authority'),
            'declared_theorem':receipt.get('theorem',receipt.get('claim_statement')),
            'declared_boundary':receipt.get('boundary',receipt.get('open')),
            'operative_scope':'archive registration of this exact Work/receipt/document claim; no native construction is invoked by the route template'},refs,[
            'Receipt check counters and source authority labels are archival fields, not independent mathematical checks.',
            'Reuse as a theorem needs the actual document argument and receiver-local coefficient/domain/map guards.']

    def grouping(self,n,p,row):
        special_claim=None;special_refs=[]
        if n not in self.groups:self.groups[n]=literal_groupings(self.trees[n])
        if p['id'] not in self.groups[n]:
            env=literal_environment(self.trees[n]);extra=[]
            if n in (136,137,138):
                for first,last,name in env['PHASES']:
                    available=[w for w in range(first,last+1) if w in env['ATLAS_WORKS']]
                    if available:extra.append({'id':f't{n}-h-phase-{name}','name':f'Theory{n} {name} step coherence','rank':3,'status':'proved-scoped','incidence':[f't{n}-e-work-{w}' for w in available]})
            elif n in (139,141):
                for i,name in enumerate(env['STEPS'][:23] if n==139 else env['STEPS']):
                    first=(4912 if n==139 else 5152)+5*i
                    available=[w for w in range(first,first+5) if w<=5022] if n==139 else list(range(first,min(first+5,5288)))
                    extra.append({'id':f't{n}-h-phase-{name}','name':f'Theory{n} {name} coherence','rank':3,'status':'proved-scoped','incidence':[f't{n}-e-work-{w}' for w in available]})
            elif n==126:
                for key,name,works in env['BRIDGES']:
                    extra.append({'id':f't126-h-bridge-{key}','name':name,'rank':4,'status':'proved-or-partial-as-labelled','incidence':[f't126-e-work-{w}' for w in works]})
            if n==141 and p['id'].startswith('t141-h-macro-'):
                src='apoly/theory141_reflection.py';panel='theory141-reflection-panel.json';i=int(p['id'].rsplit('-',1)[1]);r=self.sources.data(panel)['macrofolds'][i]
                edges=literal_assignment(ast.parse(self.sources.text(src)),'EDGE_DATA');emap={frozenset((s,t)):f't141-e-rel-{j:02d}' for j,(s,t,st,law) in enumerate(edges)}
                extra.append({'id':p['id'],'name':r['name'],'rank':len(r['path']),'status':'residual-preserving-macrofold','incidence':[emap[frozenset((a,b))] for a,b in zip(r['path'],r['path'][1:])]})
                special_claim={'native_macrofold':r,'scope':'addressed path grouping; quadratic schema explicitly not semantic identity'};special_refs=[self.sources.ref(src,line=194),self.sources.ref(panel,json_pointer=f'/macrofolds/{i}')]
            elif n==142 and p['id'].startswith('t142-h-rel-'):
                src='apoly/theory142_relation.py';panel='theory142-relation-panel.json';i=int(p['id'].rsplit('-',1)[1]);r=self.sources.data(panel)['cells'][i]
                extra.append({'id':p['id'],'name':r['name'],'rank':len(r['cycle']),'status':r['status'],'incidence':[f't142-e-rel-{x}' for x in r['incidence']]})
                special_claim={'native_cell':r,'scope':'registered oriented graph-cycle/addressed relation; local edge source guards are not discharged by the cell label'};special_refs=[self.sources.ref(src),self.sources.ref(panel,json_pointer=f'/cells/{i}')]
            elif n==143 and p['id'].startswith('t143-h-reflect-'):
                src='apoly/theory143_reflection.py';panel='theory143-reflection-panel.json';rs=self.sources.data(panel)['schemas'];i,r=next((i,r) for i,r in enumerate(rs) if 't143-h-reflect-'+r['id']==p['id'])
                extra.append({'id':p['id'],'name':r['schema'],'rank':r['arity'],'status':r['status'],'incidence':[f't143-e-object-{x}' for x in r['inputs']]})
                require(r['authority']=='heuristic-nonproof','unexpected reflective authority')
                special_claim={'native_schema':r,'scope':'native-attack denotes a selected candidate request, not completed native proof; separate fixed Schur fixture does not prove all instances and residual_boundary_natural is a source literal'};special_refs=[self.sources.ref(src,line=132),self.sources.ref(panel,json_pointer=f'/schemas/{i}')]
            elif n==149 and p['id'].startswith('t149-h-interaction-'):
                src='apoly/typed_interactions.py';tree=ast.parse(self.sources.text(src));fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='standard_calculus')
                relations=[x for x in ast.walk(fn) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='RuleRelation'];i=int(p['id'].rsplit('-',1)[1]);call=relations[i]
                relation,left,right,witness=[ast.literal_eval(x) for x in call.args[:4]]
                extra.append({'id':p['id'],'name':f'{left} {relation} {right}','rank':3,'status':'witnessed-scoped','incidence':['t149-e-result-04'],'relation':relation,'witness':witness})
                special_claim={'relation':relation,'left':left,'right':right,'witness_label':witness,'scope':'registered rule relation; relate checks relation vocabulary and endpoint names only, not the mathematical witness string'}
                special_refs=[self.sources.ref(src,line=call.lineno)]
            for x in extra:self.groups[n][x['id']]=(x,1)
            if special_claim is not None:self.specific[p['id']]=(special_claim,special_refs)
        if p['id'] in self.specific:special_claim,special_refs=self.specific[p['id']]
        require(p['id'] in self.groups[n],'grouping not generated by inspected literal projection')
        expected,line=self.groups[n][p['id']];require(digest(expected)==digest(p),'grouping full source projection mismatch')
        require(set(p)<={'id','name','rank','status','incidence','fiber','description'} or special_claim is not None,'grouping has separate witness fields')
        require(isinstance(p.get('incidence'),list),'not literal incidence list')
        refs=[self.sources.ref(PATHS[n],line=line)]+special_refs;members=[]
        base=Path(row['source_address']['path']).parent
        for name in p['incidence']:
            require(isinstance(name,str),'non-string incidence datum')
            matches=[]
            for col in ('nodes','edges','higher_cells'):
                path=str(base/(col+'.jsonl'))
                if not self.sources.path(path).exists():continue
                index=self.sources.by_id(path,col)
                if name in index:
                    payload,ref=index[name];matches.append({'collection':col,'payload':payload,'source_ref':ref});refs.append(ref)
            members.append({'descriptor':name,'source_occurrences':matches})
        return 'literal-addressed-incidence-registration',{'declared_cell':p,'members':members,
            'specific_source_scope':special_claim,
            'operative_scope':'the native constructor assembles a labelled list of incidences; this record registers the displayed coherence claim but supplies no native higher map',
            'grouping_only':True},refs,[
            'Resolve individual maps and their common endpoints, signs, coefficients and coherence equation before theorem use.',
            'A phase or modulo-index grouping of results is organizational; equal group membership is not common mathematical applicability.',
            'Existing external mathematical evidence is neither refuted nor re-proved by this registration judgment.']

    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(self.matches(row),'not in inspected registration era/role');p,ref=self.sources.selected_occurrence(row);n=self.theory(row)
            k,c,refs,debt=self.work(n,p) if row['collection']=='proof_routes' else self.grouping(n,p,row)
            out.update(record_role_verified=True,kernel_id=k,disposition='supported-source-registration',source_ref=ref,retained_claim=c,retained_debt=debt,support_sources=refs)
        except (ValueError,KeyError,IndexError,TypeError,StopIteration) as e:out.update(disposition='requires-separate-registration-review',reason=str(e))
        return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);args=ap.parse_args()
    rows=[json.loads(x) for x in gzip.open(ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')];k=RegistrationKernels()
    out=[k.adjudicate(r) for r in rows if k.matches(r)];require(all(k.sources.verify_unchanged().values()),'source changed')
    dest=ROOT/args.output;require(dest.parent.resolve()==ROOT/'adjudication/theory257' and not dest.exists(),'invalid/existing output')
    report={'schema':'theory257-registration-review/v1','records':out,'source_pins':k.sources.pins,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'counts':dict(Counter(r['disposition'] for r in out)),'automatic_promotions':0}
    dest.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'counts':report['counts'],'unsupported':{r['record_id']:r.get('reason') for r in out if not r['record_role_verified']}}))

if __name__=='__main__':main()
