"""Selected Wave-I native certificates, with explicitly bounded fresh checks."""
import json,re
from collections import Counter
from fractions import Fraction as F
from theory257_adjudication import selected,install,json_data,digest
from theory257_role_kernels import SnapshotSources,require
from theory257_canonical_declarations import CanonicalDeclarations,ATLAS

GEN='apoly/retrospective_wave_one_promoted_atlas.py'
ORIGIN='evidence/Retrospective-wave-one-promoted-atlas-v1.json'
DEBT=['Only the named finite carrier and ordered occurrence are in scope.',
      'No arbitrary-rank Schubert theorem, generic ETP completeness, global analytic continuation, or Work2 higher filler follows.']

def poly_add(a,b,scale=1):
    out=dict(a)
    for m,c in b.items():out[m]=out.get(m,F(0))+scale*c
    return {m:c for m,c in out.items() if c}

def poly_mul(a,b):
    out={}
    for m,c in a.items():
        for n,d in b.items():
            e=tuple(x+y for x,y in zip(m,n));out[e]=out.get(e,F(0))+c*d
    return {m:c for m,c in out.items() if c}

def decode(rows):return {tuple(r['exponents']):F(*r['coefficient']) for r in rows}

def check_syzygy(cell):
    from matrix_schubert_determinantal_ideals import generators
    from bounded_antidiagonal_groebner import leading,s_polynomial
    bits=cell['id'].split('-');n=int(bits[2]);w=tuple(map(int,bits[3:3+n]));left,right=map(int,bits[-2:])
    require(n in (3,4) and sorted(w)==list(range(1,n+1)),'outside finite permutation frame')
    basis=[r['polynomial'] for r in generators(w)];require(len(basis)==cell['ordered_generators'],'basis length differs')
    require(cell['S_pair']==[left,right] and 0<=left<right<len(basis),'pair identity differs')
    pending=s_polynomial(basis[left],basis[right],n)
    for i,step in enumerate(cell['trace']):
        require(bool(pending),'extra trace after zero');j=step['reducer'];require(type(j) is int and 0<=j<len(basis),'reducer outside basis');mon=leading(pending,n);lm=leading(basis[j],n)
        q=tuple(a-b for a,b in zip(mon,lm));require(all(a>=0 for a in q),'nondividing reducer')
        require(q==tuple(step['quotient_monomial']) and F(*step['quotient_scalar'])==F(pending[mon],basis[j][lm]),'wrong contextual subtraction')
        require(step['address']==['matrix-Schubert',n,list(w),'S-pair',left,right,'reduction',i,'generator',j],'trace address mismatch')
        require(len(pending)==step['before_term_count'],'before count mismatch')
        pending=poly_add(pending,poly_mul({q:F(*step['quotient_scalar'])},basis[j]),-1)
        require(len(pending)==step['after_term_count'],'after count mismatch')
    total={}
    require(len(cell['coefficient_vector'])==len(basis),'coefficient arity mismatch')
    decoded=[decode(a) for a in cell['coefficient_vector']]
    for a,b in zip(decoded,basis):total=poly_add(total,poly_mul(a,b))
    require(not pending and not total and not cell['remainder'] and cell['closes'] and cell['boundary_nonzero'] and any(c!=0 for a in decoded for c in a.values()),'nonzero reduction/syzygy residual or trivial coefficient vector')
    return {'coefficient_ring':cell['coefficient_ring'],'permutation':w,'ordered_pair':[left,right],
            'replayed_subtractions':len(cell['trace']),'literal_syzygy_sum_zero':True}

class WaveOneKernels:
    def __init__(self):self.c=CanonicalDeclarations();self.s=self.c.s
    def data(self,name):return self.s.data('evidence/'+name+'-v1.json')
    def ref(self,name):return self.s.ref('evidence/'+name+'-v1.json')
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],
             'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(row['collection']=='proof_routes' and row['record_id'].startswith('RWO-'),'outside Wave I')
            p,ref=self.s.selected_occurrence(row);refs=self.c.ancestry(ATLAS,'proof_routes',p)
            require(refs[-1]['path']==ORIGIN,'wrong source ancestor');refs.append(self.s.ref(GEN))
            role=p['role'];math=False;debt=list(DEBT);claim={};i=int(p['id'].rsplit('-',1)[1]) if not p['id'].startswith(('RWO-RECON','RWO-ETP')) else None
            if role=='ETP-S-pair-proof-fibre':
                name='matrix-Schubert-ETP-syzygy-cells';cells=self.data(name)['cells'];hits=[(j,r) for j,r in enumerate(cells) if 'RWO-'+r['id']==p['id']];require(len(hits)==1,'ambiguous cell');j,r=hits[0]
                claim=check_syzygy(r);claim['operative_scope']='one occurrence-addressed exact rational polynomial syzygy; no comparison of alternate traces';math=True
                refs.extend(self.s.ref('apoly/'+x+'.py') for x in ('matrix_schubert_etp_syzygy_cells','matrix_schubert_determinantal_ideals','bounded_antidiagonal_groebner','schubert_bott_common'));refs.append(self.s.ref('evidence/'+name+'-v1.json',json_pointer=f'/cells/{j}'));kind='exact-selected-polynomial-syzygy'
            elif role in ('Work2-composite-boundary','Work2-three-way-connector'):
                boundary=role.endswith('boundary');name='Work2-composite-tail-boundaries' if boundary else 'Work2-composite-tail-completion';field='boundary_rows' if boundary else 'rows';key='boundary_digest' if boundary else 'row_digest'
                hits=[(j,r) for j,r in enumerate(self.data(name)[field]) if r['transport_index']==i];require(len(hits)==1,'transport ID mismatch');j,r=hits[0];raw=dict(r);h=raw.pop(key)
                require(h==p['witness']==digest(raw),'native row digest mismatch')
                if boundary:
                    faces=[r['child_pair_face'],*r['side_faces']];require(len(faces)==3 and all(x['closes'] and x['phi_equal'] and x['defect_equal'] for x in faces),'source face scope differs');require(r['fourth_face_status']=='open-composite-pasting','fourth face upgraded')
                else:require(r['closes'] and r['common_exact_sink'] and r['derived_parent_boundary_closes'] and r['status']=='endpoint-closed-composite-boundary','endpoint certificate scope differs')
                claim={'native_certificate':r,'operative_scope':'frozen Work2 endpoint-map/defect certificate with its exact route addresses, not a native 3-filler'};kind='work2-endpoint-certificate-history';refs.extend([self.ref(name),self.s.ref('apoly/'+name.lower().replace('-','_')+'.py')]);debt+=['Pinned Work2 materialization and native replay were not rerun; source endpoint certificate remains historical authority.']
            elif role=='EML-Cech-gauge-route':
                name='EML-branch-addressed-jet-adapter';r=self.data(name)['gauge_tests'][i-1];require(p['witness']==r,'gauge projection differs');local=self.data('local-EML-log-branch-sheaf');base={tuple(x['edge']):x['integer_transition'] for x in local['overlaps']};g=r['gauge'];require(len(g)==5 and all(x in (-1,0,1) for x in g),'gauge out of frame')
                shifted={e:t+g[e[1]]-g[e[0]] for e,t in base.items()};cycle=local['fundamental_cycle'];mono=sum(shifted[(a,b)] if a<b else -shifted[(b,a)] for a,b in zip(cycle,cycle[1:]));tri=shifted[0,1]+shifted[1,2]-shifted[0,2]
                require(tri==r['triple']==0 and mono==r['monodromy']==1,'gauge telescoping fails');math=True;kind='exact-finite-integral-gauge-cocycle';claim={'gauge':g,'triangle':tri,'cycle_period':mono,'operative_scope':'integer coboundary preserves the triangle and one-turn period on this five-chart nerve; no analytic Hessian assertion is tested'};refs.extend([self.ref(name),self.ref('local-EML-log-branch-sheaf'),self.s.ref('apoly/eml_branch_addressed_jet_adapter.py')])
            elif role=='pipe-subword-complement':
                name='pipe-subword-complement-map';flat=[(c,r) for c in self.data(name)['classes'] for r in c['maps']];c,r=flat[i-1];require(p['witness']==r,'pipe witness projection differs');cells=[tuple(x) for x in c['staircase_cells']];cross=set(map(tuple,r['crosses']));facet=[j for j,x in enumerate(cells) if x not in cross];recovered={cells[j] for j in range(len(cells)) if j not in facet};weight=[sum(a==k for a,b in recovered) for k in range(1,c['n']+1)]
                require(facet==r['facet'] and recovered==cross and weight==r['weight']==r['recovered_weight'],'complement support/weight mismatch');math=True;kind='exact-selected-complement-witness';claim={'native_class':{'n':c['n'],'w':c['w'],'subword_target':c['subword_target']},'witness':r,'operative_scope':'literal cross-support complement and recovered weight; graph-isomorphism theorem is not independently reproved'};refs.extend([self.ref(name),self.s.ref('apoly/pipe_subword_complement_map.py')])
            elif role=='initial-SR-generator':
                name='Schubert-initial-subword-SR-identification';flat=[(c,r) for c in self.data(name)['ideals'] for r in c['minimal_initial_generators']];c,r=flat[i-1];require(p['witness']==r and r in c['subword_minimal_nonfaces'],'SR source generator mismatch');minimal=[x for x in c['unique_initial_generators'] if not any(set(y)<set(x) for y in c['unique_initial_generators'])];require(sorted(minimal)==c['minimal_initial_generators']==c['subword_minimal_nonfaces'],'minimal antichain differs');kind='selected-initial-ideal-generator-certificate';claim={'permutation':c['w'],'generator':r,'operative_scope':'one indexed minimal generator of the source antidiagonal/SR identification; arbitrary-rank and scheme claims remain outside scope'};refs.extend([self.ref(name),self.s.ref('apoly/schubert_initial_subword_sr_identification.py')])
            elif role=='proof-fibre-information-route':
                from proof_fibre_information_geometry import profile,fold_length,triangular,total_variation
                name='proof-fibre-information-geometry';r=self.data(name)['panels'][i-1];require(p['witness']==r,'information panel differs');a=profile(r['n'],tuple(r['left']));b=profile(r['n'],tuple(r['right']));fa,fb=fold_length(a),fold_length(b)
                vals={'full_triangular':triangular(a,b),'folded_triangular':triangular(fa,fb),'full_TV':total_variation(a,b),'folded_TV':total_variation(fa,fb)};vals['conditional_residual']=vals['full_triangular']-vals['folded_triangular'];require(all(v==F(*r[k]) for k,v in vals.items()) and vals['conditional_residual']>=0,'exact information values differ');math=True;kind='exact-selected-positive-information-panel';claim={'native_panel':r,'operative_scope':'normalized positive subword-outcome probabilities; phase and total mass are not recovered by the metric'};refs.extend([self.ref(name),self.s.ref('apoly/proof_fibre_information_geometry.py'),self.s.ref('apoly/schubert_bott_common.py')])
            elif role=='metric-guided-search-panel':
                name='proof-fibre-metric-search-guide';r=self.data(name)['panels'][i-1];require(p['witness']==r and p['status']=='search-evaluation-only','search receipt differs');kind='finite-astar-comparison-history';claim={'native_panel':r,'operative_scope':'source finite graph evaluation with TV divided by maximum edge TV (zero if it vanishes); scores guide search and cannot prove external mathematics'};refs.extend([self.ref(name),self.s.ref('apoly/proof_fibre_metric_search_guide.py')])
            elif role=='prospective-independent-adjudication':
                name='retrospective-independent-reconstruction';data=self.data(name);hits=[r for r in data['shell_adjudications']+data['rule_adjudications'] if p['id']=='RWO-RECON-'+r['id']];require(len(hits)==1,'review source identity');r=hits[0];require(p['status']==r['disposition'],'review outcome mismatch');kind='addressed-nonparallel-or-missing-witness-history';claim={'native_review':r,'operative_scope':'addressed syntax comparison: distinct port words or absent proof fields retain the filler obligation; endpoint equality never creates a cell'};refs.extend([self.ref(name),self.s.ref('apoly/retrospective_independent_reconstruction.py')])
            else:
                name='Retrospective-wave-one-formal-gate';data=self.data(name);require(p['id'].startswith('RWO-FORMAL-') and data['theorem_names'][i-1]==role,'unreviewed Wave I role');src=data['Lean_source'];text=self.s.text(src);m=re.search(r'^(?:theorem|lemma)\s+'+re.escape(role)+r'\b.*?(?=\n(?:theorem|lemma|def|end)\b|\Z)',text,re.M|re.S);require(m is not None,'Lean declaration absent');kind='formal-exact-statement-address';claim={'declaration':m.group(),'operative_scope':'address of precisely this Lean statement, not a theorem suggested by its name'};refs.extend([self.ref(name),self.s.ref(src,line=text[:m.start()].count('\n')+1)])
            out.update(source_ref=ref,support_sources=refs,record_role_verified=True,review_complete=True,mathematical_claim_verified=math,kernel_id=kind,retained_claim=claim,retained_debt=debt,disposition='reviewed-finite-native-claim' if math else 'reviewed-source-role-with-authority-clamp')
        except (ValueError,KeyError,IndexError,TypeError) as e:out['unsupported_reason']=str(e)
        return out

def main():
    k=WaveOneKernels();k.s.raw('apoly/theory257_wave_one_kernels.py');ids=set(k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith('RWO-')];out=[k.adjudicate(r) for r in rows];require(all(k.s.verify_unchanged().values()),'source changed');artifact={'schema':'Theory257WaveOneReview-v2','records':out,'source_pins':k.s.pins,'counts':dict(Counter(x.get('kernel_id','unsupported') for x in out)),'automatic_promotions':0};install('adjudication/theory257/wave-one-review-v2.json',json_data(artifact));print(json.dumps({'records':len(out),'supported':sum(x['record_role_verified'] for x in out),'mathematical':sum(x['mathematical_claim_verified'] for x in out),'counts':artifact['counts'],'unsupported':[(x['record_id'],x.get('unsupported_reason')) for x in out if not x['record_role_verified']]}))

if __name__=='__main__':main()
