"""Main-reviewed canonical declarations and missing realization contracts.

Review a declaration as a declaration, not as its advertised theorem. Exact
ancestry, endpoint carriers and coinputs are retained. No historical strength,
reflects bit or empty residual enables execution. See the accompanying argument.
"""
from collections import Counter
import json
import re
from theory257_adjudication import ROOT, selected, install, json_data, digest
from theory257_role_kernels import SnapshotSources, require

ATLAS='evidence/Relative-presentation-descent-promoted-atlas-v1.json'
GRAMMAR='evidence/Residual-relift-second-jet-promoted-grammar-v1.json'


class CanonicalDeclarations:
    def __init__(self):
        self.s=SnapshotSources();self.cache={}
        self.atlas=self.s.data(ATLAS);self.grammar=self.s.data(GRAMMAR)
        self.nodes={r['id']:r for r in self.atlas['nodes']}
        self.rules={r['id']:r for r in self.grammar['productions']}

    def ancestry(self,path,collection,payload):
        field='productions' if collection=='grammar' else collection
        refs=[]; seen=set()
        while True:
            require(path not in seen,'cyclic historical ancestry');seen.add(path)
            data=self.s.data(path)
            key=(path,field)
            if key not in self.cache:
                require(len({r['id'] for r in data[field]})==len(data[field]), 'duplicate historical record IDs')
                self.cache[key]={r['id']:(i,r) for i,r in enumerate(data[field])}
            i,r=self.cache[key][payload['id']]
            require(digest(r)==digest(payload),'historical declaration changed on inherited path')
            refs.append(self.s.ref(path,json_pointer=f'/{field}/{i}'))
            parent=data.get('parent')
            if not isinstance(parent,str) or not parent.endswith('.json'):break
            p=self.s.data(parent)
            if field not in p or not any(x['id']==payload['id'] for x in p[field]):break
            path=parent
        return refs

    def adjudicate(self,row):
        p,ref=self.s.selected_occurrence(row);c=row['collection']
        require(row['stratum']=='canonical-base' and c in ('nodes','edges','grammar'),'outside reviewed canonical frame')
        refs=self.ancestry(GRAMMAR if c=='grammar' else ATLAS,c,p)
        debt=['Historical authority is retained as attribution, not independently reproved here.',
              'An addressed declaration is not an executable map; supply a named native receiver and check its hypotheses.',
              'Rank is the source relative-address grade, not automatically topological dimension.']
        if c=='grammar':
            require(isinstance(p.get('name'),str) and type(p.get('arity')) is int,'missing declaration name/arity')
            sorts=p.get('input_sorts');out=p.get('output_sort')
            if sorts is not None:require(len(sorts)==p['arity'] and all(isinstance(x,str) for x in sorts),'arity/sorts mismatch')
            guards=p.get('guards',[p['guard']] if p.get('guard') else [])
            require(isinstance(guards,list),'guards not a list')
            receipt=(p.get('lane')=='evidence-ingestion' or p['name'].startswith('Ingest'))
            kernel='canonical-receipt-production' if receipt else 'canonical-guarded-production-declaration'
            claim={'operation':p['name'],'arity':p['arity'],'ordered_coinputs':sorts,
                   'requested_output':out,'native_status':p.get('status'),
                   'native_authority':p.get('authority'),'guard_obligations':guards,
                   'native_residual':p.get('residual'),
                   'operative_scope':'receipt registration, not a mathematical input-output rule' if receipt else
                   'guarded signature available for requesting a construction; each coinput denotes a separate mathematical obligation'}
            if sorts is None or out is None:debt.append('Old rank-only production lacks a complete sort signature; native port binding is not admissible.')
            if receipt:debt.append('Work-address input/output sorts encode publication chronology, not a functor between the named mathematical objects.')
            else:debt.append('Even proof-backed status requires the source theorem instantiated on these actual inputs; name reachability alone cannot instantiate it.')
        elif c=='nodes':
            require(isinstance(p.get('carrier'),str) and type(p.get('rank')) is int,'node lacks literal carrier/rank')
            kernel='canonical-carrier-description'
            claim={'carrier_description':p['carrier'],'source_rank':p['rank'],
                   'native_lineage':p.get('lineage'),'native_status':p.get('status',p.get('authority')),
                   'operative_scope':'named carrier/statement/observer interface; existence of a concrete object is not asserted by registering its name'}
            m=re.search(r'[-pP](\d+)$',p['id'])
            if m and 'P'+m[1] in self.rules:
                rule=self.rules['P'+m[1]]
                claim['associated_numeric_rule']={'id':rule['id'],'output_sort':rule.get('output_sort'),
                    'same_output_name':rule.get('output_sort')==p['carrier']}
                debt.append('Numeric/name association is recorded as an inspection lead only; false output-name equality forbids using it as a binding.')
            if p.get('status') in ('unresolved','open-frontier') or p.get('authority')=='frozen-open-interface':
                debt.append('This node is an open request, not an available mathematical object.')
        else:
            require(p.get('source') in self.nodes and p.get('target') in self.nodes,'unresolved endpoint')
            require(isinstance(p.get('kind'),str),'edge lacks declared role')
            for key in ('lossy','reflects','invertible','open_frontier'):
                if key in p:require(type(p[key]) is bool,'nonboolean declared flag')
            a,b=self.nodes[p['source']],self.nodes[p['target']]
            kernel='canonical-addressed-arrow-declaration'
            claim={'source_id':a['id'],'target_id':b['id'],'source_carrier':a['carrier'],
                   'target_carrier':b['carrier'],'requested_relation':p['kind'],
                   'guard_obligations':p.get('guards',[]),'native_residual':p.get('residual'),
                   'native_strength':p.get('strength'),
                   'declared_flags':{k:p[k] for k in ('lossy','reflects','invertible','open_frontier') if k in p},
                   'operative_scope':'addressed relation assertion/request; existence and reflection require a receiver-local theorem, not graph incidence'}
            debt.append('A path through this edge is an investigative route only; endpoint matching does not verify functorial composition.')
            target_rule=re.search(r'[pP](\d+)$',b['id'])
            if target_rule and 'P'+target_rule[1] in self.rules:
                rule=self.rules['P'+target_rule[1]]
                inputs=rule.get('input_sorts',[])
                matched=[i for i,s in enumerate(inputs) if s==a['carrier']]
                claim['production_contact']={'production':rule['id'],'ordered_coinputs':inputs,
                    'matching_source_slots':matched,'target_output_name_matches':rule.get('output_sort')==b['carrier'],
                    'unmatched_name_slots':[{'slot':i,'sort':s} for i,s in enumerate(inputs) if i not in matched],
                    'uninstantiated_slots':[{'slot':i,'sort':s} for i,s in enumerate(inputs)],
                    'binding_verified':False}
                if matched:
                    debt.append('A dependency edge supplies at most a source-name contact with one or more input positions; every other coinput and actual instance is still required.')
                else:
                    debt.append('The source carrier name matches no target production input: keep this as publication/context contact, not direct composition.')
            if p.get('invertible'):debt.append('Actual inverse and both inverse identities remain necessary before inverse transport.')
            if p.get('reflects'):debt.append('The reflects flag has no supplied observer-faithfulness witness in this declaration; recover its scoped proof before inference.')
            if p.get('lossy'):debt.append('Retain kernel/fibre/residual data; reversing this arrow is not justified.')
        evidence=p.get('evidence')
        if isinstance(evidence,str) and (ROOT/evidence).is_file():refs.append(self.s.ref(evidence))
        provenance=p.get('provenance','');m=re.fullmatch(r'Work (\d+)',str(provenance))
        if m:
            work=f'work-{m[1]}.md';self.s.raw(work);refs.append(self.s.ref(work))
            claim['named_work']=work
        return {'record_id':row['record_id'],'collection':c,'payload_sha256':row['payload_sha256'],
                'source_ref':ref,'support_sources':refs,'record_role_verified':True,
                'review_complete':True,'mathematical_claim_verified':False,
                'kernel_id':kernel,'retained_claim':claim,'retained_debt':debt,
                'disposition':'reviewed-declaration-with-native-realization-debt',
                'authority':'main source-role argument; not theorem certification','automatic_promotions':0}


def main():
    k=CanonicalDeclarations();rows=[r for r in selected() if r['stratum']=='canonical-base' and r['collection'] in ('nodes','edges','grammar')]
    out=[k.adjudicate(r) for r in rows]
    require(len(out)==719 and all(k.s.verify_unchanged().values()),'canonical source changed or wrong frame')
    result={'schema':'Theory257CanonicalDeclarationReview-v3','records':out,'source_pins':k.s.pins,
            'counts':dict(Counter(r['kernel_id'] for r in out)),
            'proofs_certified_by_this_role':0,'automatic_promotions':0}
    install('adjudication/theory257/canonical-declarations-v3.json',json_data(result))
    print(json.dumps({'records':len(out),'counts':result['counts'],'source_files':len(k.s.pins)}))


if __name__=='__main__':main()
