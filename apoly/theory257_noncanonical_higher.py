"""Main-reviewed93later higher declarations and their native boundary roles.

Literal factory equality and individually interpreted indexed operands are
separate checks. Neither constructs the named higher mathematical filler.
"""
import ast,json,re
from pathlib import Path
from collections import Counter
from theory257_adjudication import selected,install,json_data,digest
from theory257_role_kernels import SnapshotSources,require,literal_groupings

class LaterHigher:
    def __init__(self):self.s=SnapshotSources();self.groups={}
    def source(self,row):
        n=int(re.search(r'theory(\d+)',row['source_address']['path'])[1])
        path='apoly/residual_relift_atlas.py' if n==109 else f'apoly/theory{n}_'+('closure.py' if n<=115 else 'atlas.py' if n<=158 else 'publication.py')
        if 'supplement' in row['source_address']['path']:path='apoly/theory158_supplement_atlas.py'
        return n,path
    def operand(self,path,pointer=''):
        from theory257_interfaces import json_pointer
        return json_pointer(self.s.data(path),pointer),self.s.ref(path,json_pointer=pointer)
    def morphism_binding(self,n,p,r,base):
        safe=lambda x:re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')
        files=[(n,f'theory{n}-coordinate-delta.json')]
        if n in (196,197):files.insert(0,(196,'theory196-coordinate-registry.json'))
        if n==197:files.insert(1,(196,'theory196-coordinate-delta.json'))
        names={};refs=[]
        for era,path in files:
            for c in self.s.data(path)['records']:names[c['id']]=f't{era}-coordinate-'+safe(c['id'])
            refs.append(self.s.ref(path))
        nativeid=r['id'] if n==196 else safe(r['id'])
        cell=f't{n}-cell-'+('morphism-' if n in (196,197) else '')+nativeid
        require(p['id']==cell and p['rank']==2 and p['status']==('native-exact' if n==196 else r['status']),'morphism ID/status differs')
        edges=self.s.by_id(str(base/'edges.jsonl'),'edges');expected=[]
        if r['target'] in names:
            for j,source in enumerate(r['sources']):
                if source not in names:continue
                eid=f't{n}-e-morphism-{nativeid}-{j}';require(eid in edges,'morphism edge absent')
                edge,ref=edges[eid];refs.append(ref);expected.append(eid)
                require(edge['source']==names[source] and edge['target']==names[r['target']] and edge['kind']==r['operation'] and edge['strength']==('exact-coordinate-morphism' if n==196 else r['status']),'morphism ordered endpoint/status projection differs')
        require(p['incidence']==expected,'morphism incidence sequence differs')
        return refs
    def adjudicate(self,row):
        p,ref=self.s.selected_occurrence(row);n,src=self.source(row);text=self.s.text(src)
        if src not in self.groups:self.groups[src]=literal_groupings(ast.parse(text))
        literal=self.groups[src].get(p['id']);exact=bool(literal and digest(literal[0])==digest(p))
        refs=[ref,self.s.ref(src,line=literal[1] if exact else 1)];ops=[]
        scope='Explicit labelled incidence/comparison declaration: its name records a scoped claim or request, not a supplied higher map.'
        rid=p['id']
        if n==109 and '-question-' in rid:
            i=int(rid.rsplit('-',1)[1])-1;r,h=self.operand('evidence/Residual-relift-second-jet-synthesis-v1.json',f'/prospective_outcomes/{i}')
            require(p['name']==f'prospective {r[0]} outcome: {r[1]}' and p['status']==r[1],'question outcome differs');ops.append(r);refs.append(h)
            scope='Prospective outcome classified in the synthesis and joined to the freeze/review Work addresses; not a new proof of that outcome.'
        elif n==109 and '-op-' in rid:
            tree=ast.parse(text);a=next(x for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='GRAMMAR' for t in x.targets));path=ast.literal_eval(a.value)
            data=self.s.data(path);hits=[(i,r) for i,r in enumerate(data['new_productions']) if r['name']==rid.split('-op-',1)[1] and r['lane']=='reusable-residual-relift-operation'];require(len(hits)==1,'operation missing');i,r=hits[0]
            require(p['status']==r['status'],'operation status differs');ops.append(r);refs.append(self.s.ref(path,json_pointer=f'/new_productions/{i}'))
            scope='Guarded operation signature attached to publication; actual coinputs, coefficient receiver and proof instantiation are separate.'
        elif n==109 and '-theorem-' in rid:
            i=int(rid.rsplit('-',1)[1])-1;r,h=self.operand('evidence/Residual-relift-second-jet-synthesis-v1.json',f'/lane_theorems/{i}')
            require(r==p['evidence'],'theorem source differs');self.s.raw(r);ops.append({'evidence':r,'operation_assignment':'native (i-1) modulo number-of-reusable-operations'});refs.extend([h,self.s.ref(r)])
            scope='Theorem-source address with a cyclically assigned operation incidence; the modulo assignment is not a theorem dependency proof.'
        elif n==160:
            r,h=self.operand('theory160-joint-spectral-panel.json','/chart/faces/4');require(p['name']==r['id'] and p['incidence']==sorted(r['boundary']),'signed face differs');ops.append(r);refs.append(h)
            scope='Addressed signed comparison face; the boundary coefficients are retained in its native chart, not erased by the sorted incidence list.'
        elif n==167 and '-interaction-' in rid:
            i=int(rid.rsplit('-',1)[1])-1;r,h=self.operand('theory167-interaction-matrix.json',f'/rows/{i}');require(p['name']==r['id'] and p['status']==r['authority'],'interaction row differs');ops.append(r);refs.append(h)
            scope='Native interaction row projects only endpoint names present in result_by_name; a missing endpoint can disappear from incidence, and must remain an unbound request.'
        elif n==168:
            data=self.s.data('theory168-naturality-comparison-nerve.json');key='cubes' if '-cube-' in rid else 'filled_squares';hits=[(i,r) for i,r in enumerate(data[key]) if 't168-nerve-'+r['id']==rid];require(len(hits)==1,'nerve cell missing');i,r=hits[0]
            require(p['incidence']==['t168-nerve-'+x for x in r['boundary']] and p['name']==r['law'],'nerve projection differs');ops.append(r);refs.append(self.s.ref('theory168-naturality-comparison-nerve.json',json_pointer=f'/{key}/{i}'))
            scope='A specific finite naturality-square/cube certificate is registered. Observer-order commutation carries evidence, not proof authority for arbitrary client maps.'
        elif n==169:
            data=self.s.data('theory169-homotopy-comparison-panel.json')['object'];key='faces' if '-obs-' in rid else 'adjoined_cells';rs=data['observer_cube']['faces'] if key=='faces' else data[key];hits=[(i,r) for i,r in enumerate(rs) if 't169-'+r['id']==rid];require(len(hits)==1,'comparison cell missing');i,r=hits[0]
            require(p['incidence']==r['boundary'],'comparison boundary differs');ops.append(r);refs.append(self.s.ref('theory169-homotopy-comparison-panel.json',json_pointer=f'/object/'+('observer_cube/faces' if key=='faces' else key)+f'/{i}'))
            scope='Specific comparison-object filler or metadata observer face. Its short boundary names live in the native comparison namespace; metadata commutation is not mathematical proof transfer.'
        elif n in (180,181):
            i=int(rid.rsplit('-',1)[1])-1;r,h=self.operand(f'theory{n}-integration-higher-cells.json',f'/cells/{i}');require(p['name']==r['name'] and p['incidence']==[r['shape'],r['meaning']],'integration descriptor differs');ops.append(r);refs.append(h)
            scope='Shape-and-meaning descriptor, not two addressed morphisms: provide the proper square or the actual F4/m4 maps before executing it.'
        elif n in (196,197,198,199):
            path=f'theory{n}-coordinate-morphisms.json';rs=self.s.data(path)['morphisms'];hits=[(i,r) for i,r in enumerate(rs) if r['operation']==p['name']];require(len(hits)==1,'coordinate operation ambiguous');i,r=hits[0];ops.append(r);refs.append(self.s.ref(path,json_pointer=f'/morphisms/{i}'))
            refs.extend(self.morphism_binding(n,p,r,Path(row['source_address']['path']).parent))
            scope='Coordinate-operation declaration with ordered source/target coordinates. Exact numerical transformation, geometric naturality and coefficient base change have different guards.'
        elif n==184:
            require(rid=='t184-cell-13' and p['name']=='counterfactual-5' and p['incidence']==['positive-5','hostile-5','same ranking','opposite check'],'counterfactual index differs')
            scope='Registered counterfactual pair: equal ranking with opposite native verdict is a reason not to use ranking as a proof.'
        elif n==158 and 'proof-forest' in rid:
            scope='The supplement lists all selected candidate-edge addresses as a proof forest; native authority is explicitly heuristic/proposal-only.'
        elif '-phase-' in rid or '-lane-' in rid or rid in ('t153-h-braid','t153-h-assurance'):
            scope='A phase/Work-range evidence grouping. Shared membership and the assigned rank do not supply a new simultaneous coherence theorem.'
        elif n>=219:
            scope='Client-artifact comparison/synthesis cell. Existing source-scoped constructions remain available in their own receivers; joining their addresses supplies no new comparison or benchmark theorem.'
        elif n in (150,151,152,153,157,158,161,162,165,171,172,173) or (n==109 and (exact or rid=='rrsj-h-formula-nullchoice')) or n in (111,113,114,115):
            scope='Manually interpreted native formula/interaction/bridge declaration: retain every incident result and its separate hypotheses; the cell declaration is not a new proof or native filler.'
        else:
            require(exact,'unreviewed higher-declaration family')
        # Concrete edges retain endpoint sorts/guards; non-address boundary
        # descriptors are labelled as such, never fabricated into atlas edges.
        members=[];base=Path(row['source_address']['path']).parent
        for address in p['incidence']:
            require(isinstance(address,str),'nonstring native boundary term');hits=[]
            for col in ('nodes','edges','higher_cells'):
                path=str(base/(col+'.jsonl'))
                if self.s.path(path).is_file():
                    index=self.s.by_id(path,col)
                    if address in index:
                        v,h=index[address];hits.append({'collection':col,'payload':v,'source_ref':h});refs.append(h)
            members.append({'native_term':address,'local_occurrences':hits,
                'unresolved_namespace':'native symbol or historical external address; no global binding inferred' if not hits else None})
        if isinstance(p.get('evidence'),str):self.s.raw(p['evidence']);refs.append(self.s.ref(p['evidence']))
        require(isinstance(p.get('name'),str) and type(p.get('rank')) is int and p['rank']>=0,'malformed declaration')
        return {'record_id':rid,'collection':'higher_cells','payload_sha256':row['payload_sha256'],
            'source_ref':ref,'support_sources':refs,'review_complete':True,'record_role_verified':True,
            'mathematical_claim_verified':False,'automatic_promotions':0,'disposition':'reviewed-higher-declaration-and-boundary-role',
            'kernel_id':'main-noncanonical-higher-declaration',
            'retained_claim':{'native_declaration':p,'native_operands':ops,'boundary_roles':members,
                'literal_factory_equality_checked':exact,'operative_scope':scope,
                'interpretation_authority':'main source-family/manual role review; not universal native-filler verification'},
            'retained_debt':['Actual map/coherence/filler and all receiver-local hypotheses remain required.',
                'Incidence may contain native symbolic descriptors, missing projected endpoints or old addresses; resolve their namespace explicitly.',
                'Source proved/native status and rank are retained declarations, not new proof authority.']}

def main():
    k=LaterHigher();ids=set(k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);rows=[r for r in selected() if r['record_id'] in ids and r['collection']=='higher_cells'];require(len(rows)==93,'allocation changed')
    out=[k.adjudicate(r) for r in rows];require(all(k.s.verify_unchanged().values()),'source changed')
    packet={'schema':'Theory257LaterHigherReview-v2','records':out,'source_pins':k.s.pins,'automatic_promotions':0,
            'literal_factory_equalities':sum(r['retained_claim']['literal_factory_equality_checked'] for r in out),
            'manually_interpreted_native_roles':len(out),'mathematical_claims_verified':0}
    install('adjudication/theory257/noncanonical-higher-v2.json',json_data(packet));print({k:v for k,v in packet.items() if k not in ('records','source_pins')})

if __name__=='__main__':main()
