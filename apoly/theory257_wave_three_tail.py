"""Remaining selected Wave-III routes: native carriers, not name-based casts."""
import cmath,json,re
from collections import Counter
from theory257_adjudication import selected,install,json_data,digest
from theory257_role_kernels import require
from theory257_canonical_declarations import CanonicalDeclarations,ATLAS

FIELDS={'work2-context':'inherited_context_panels','work2-nested-context':'nested_context_panels',
        'cluster-geometry':'centered_Gram_panels','tangent-carrier':'carriers','tangent-outer-sheet':'outer_sheet_panels','tangent-hostile':'quadratic_hostile_controls'}
GENS={'work2-context':'work2_unit_exchange_context_tower','work2-nested-context':'work2_unit_exchange_context_tower','cluster-geometry':'pipe_multicluster_incidence_geometry','bgp-rank':'bgp_rank_stratified_braid_boundary','eml-nested':'nonlinear_eml_nested_branch_tower','tangent-carrier':'eml_bgp_tangent_complex_bridge','tangent-outer-sheet':'eml_bgp_tangent_complex_bridge','tangent-hostile':'eml_bgp_tangent_complex_bridge','independent-review':'wave_three_independent_reconstruction'}

def declaration(s,path,name):
    data=s.data(path);src=data.get('Lean_source');require(src is not None,'no native Lean source');txt=s.text(src);m=re.search(r'^(?:theorem|lemma)\s+'+re.escape(name)+r'\b.*?(?=\n(?:theorem|lemma|def|inductive|structure|end)\b|\Z)',txt,re.M|re.S);require(m is not None,'theorem name not declared');return m.group(),s.ref(src,line=txt[:m.start()].count('\n')+1)

class WaveThreeTail:
    def __init__(self):self.c=CanonicalDeclarations();self.s=self.c.s
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(row['collection']=='proof_routes' and row['record_id'].startswith('RW3-'),'outside Wave III');p,ref=self.s.selected_occurrence(row);refs=self.c.ancestry(ATLAS,'proof_routes',p);require(refs[-1]['path']=='evidence/Retrospective-wave-three-promoted-atlas-v1.json','different origin');refs.append(self.s.ref('apoly/retrospective_wave_three_promoted_atlas.py'))
            role=p['role'];data=self.s.data(p['evidence']);refs.append(self.s.ref(p['evidence']));math=False;computational=False;debt=['Actual ordered carrier/branch/variance guards remain necessary; this is not unrestricted receiver transport.'];claim={}
            if role in GENS:refs.append(self.s.ref('apoly/'+GENS[role]+'.py'))
            if role in FIELDS:
                i=p['witness']['index'];require(i==int(p['id'].rsplit('-',1)[1])-1,'route index mismatch');r=data[FIELDS[role]][i];claim['native_panel']=r;refs.append(self.s.ref(p['evidence'],json_pointer=f'/{FIELDS[role]}/{i}'))
                if role=='cluster-geometry':
                    from pipe_multicluster_incidence_geometry import matrix_rank,determinant
                    ap='evidence/Pipe-multicluster-transition-atlas-v1.json';pp='evidence/pipe-subword-complement-map-v1.json';charts={x['id']:x for x in self.s.data(ap)['charts']};chart=charts[r['chart']];pc=[x for x in self.s.data(pp)['classes'] if [x['n'],x['subword_target']]==r['class']];require(len(pc)==1,'ambiguous pipe carrier');pc=pc[0];size=len(pc['triangular_word']);ambient=chart['level']*(chart['n']-1)+size
                    def differences(facets,n):
                        vectors=[[int(j in f) for j in range(n)] for f in facets];return [[a-b for a,b in zip(v,vectors[0])] for v in vectors[1:]]
                    def gram(vs):return [[sum(a*b for a,b in zip(v,w)) for w in vs] for v in vs]
                    a=gram(differences([x['facet'] for x in pc['maps']],size));b=gram(differences(chart['images'],ambient));require(a==r['source_Gram']==b==r['ambient_Gram'] and matrix_rank(a)==r['affine_rank'] and determinant(a)==r['squared_parallelotope_volume'],'incidence geometry differs');math=True;kind='exact-centered-incidence-gram';claim['operative_scope']='centered incidence vectors have identical Gram form on this chart; a weighted form or a convex polytope is not supplied';claim['single_point_vacuity']=len(pc['maps'])==1;refs.extend([self.s.ref(ap),self.s.ref(pp)]);debt+=['Repeated charts of one pipe fibre are correlated; zero-by-zero Gram equality is a single-point statement.']
                elif role.startswith('work2-'):
                    pp='evidence/Work2-relative-unit-prism-boundaries-v1.json';native=[x for x in self.s.data(pp)['derived_parent_faces'] if x['transport_index']==r['transport_index']];require(len(native)==1,'Work2 source transport differs');native=native[0];refs.append(self.s.ref(pp))
                    if role=='work2-nested-context':
                        a=native['left_parent_path']+r['left_context']+r['right_context'];require(digest(a)==r['staged_digest']==r['direct_digest'] and r['strictly_equal'],'free context associativity mismatch');math=True
                    else:
                        signature={'source':native['left_parent_path']+r['context'],'middle':native['middle_path']+r['context'],'target':native['right_parent_path']+r['context'],'context':r['context']};require(digest(signature)==r['context_boundary_digest'] and digest({'transport_index':r['transport_index'],'signature':signature})==r['provenance_boundary_digest'],'context boundary mismatch');require(r['native_filler_fibre']==[] and r['authority']=='formal-free-relative-completion','free/native authority mixed')
                    kind='free-context-concatenation-with-native-obstruction';claim['operative_scope']='right list-concatenation action in the formally adjoined UX extension; source-native filler fibre remains empty';debt+=['A freely adjoined generator is not an old Work2 geometric 3-cell.']
                elif role=='tangent-hostile':
                    require(r['base_germ']=='N_n' and r['hostile_germ']=='N_n+(x-x0)^2','quadratic control differs');a,b=map(complex,[complex(*r['base_hxx']),complex(*r['hostile_hxx'])]);require(abs(b-a-2)<1e-9 and r['same_value'] and r['same_differential'] and not r['same_two_jet'],'quadratic control values differ');math=True;kind='same-tangent-distinct-two-jet-control';claim['operative_scope']='adding (x-x0)^2 has zero value/first derivative and second x-derivative 2 at the marked point; tangent data cannot identify nonlinear germs'
                elif role=='tangent-outer-sheet':
                    require(r['outer_sheet'] in range(-2,3) and r['inner_sheet'] in range(-2,3) and r['differential_error']<2e-10,'outer sheet frame mismatch');kind='outer-deck-first-order-forgetting';math=True;claim['operative_scope']='M_(n,m)=N_n-2*pi*i*m differs only by a constant, so positive-order derivatives forget the outer integer; inner branch is retained';debt+=['No assertion identifies total branch count with the addressed pair of sheets.'];refs.append(self.s.ref('apoly/nonlinear_eml_nested_branch_tower.py'))
                else:
                    x,y=r['point'];n=r['inner_sheet'];A=cmath.exp(x)-cmath.log(y)-2j*cmath.pi*n;d=[cmath.exp(x)*(1-1/A),1/(y*A)];stored=[complex(*z) for z in r['EML_tangent_differential']];require(abs(A)>0 and max(abs(a-b) for a,b in zip(d,stored))<1e-10 and r['EML_tangent_differential']==r['BGP_source_fork_stacked_map'],'literal derivative carrier mismatch');require(r['chosen_bases']==['dx','dy','dz'] and r['source_dimension']==2 and r['neighbour_sum_dimension']==1,'different tangent bases/dimensions');computational=True;kind='based-first-order-tangent-adapter';claim['operative_scope']='after chosen bases both descriptions use the literal row (exp(x)*(1-1/A),1/(y*A)); for y*A nonzero it has rank1 and kernel span(dy,-dx). Numerical source-row binding is checked, not exact floating-point analytic equality';debt+=['Only first-order based complexes coincide, not the nonlinear germ or arbitrary quiver representation.']
            elif role=='bgp-rank':
                r=p['witness'];require(r in data['rank_panels'],'rank panel missing');from pipe_multicluster_incidence_geometry import matrix_rank
                rank=matrix_rank(r['matrix']);a=r['source_dimension'];b=r['neighbour_sum_dimension'];require(rank==r['computed_rank']==r['rank'] and a-rank==r['derived_H_minus_1']==r['comparison_kernel_dimension'] and b-rank==r['derived_H_0']==r['reflected_heart_dimension'] and rank==r['double_reflected_heart_dimension'] and b-a==r['derived_Euler_dimension']==r['root_virtual_dimension'] and (a==rank)==r['heart_involution'],'rank/nullity formulas differ');math=True;kind='exact-bgp-kernel-cokernel-dimension';claim={'native_panel':r,'operative_scope':'coker(A), im(A), and kernel/cokernel dimensions for this literal finite matrix; V->im(A) is invertible iff ker(A)=0'};debt+=['Root-lattice braid equality does not supply simultaneously admissible heart-functor braids.']
            elif role=='eml-nested':
                r=p['witness'];require(data['reference_transitions'][r['name']]==r['transition'],'nested transition projection');require(r['name']=='outer','unreviewed nested type');require(abs(complex(*r['transition'][0])+2j*cmath.pi)<1e-10 and all(complex(*v)==0 for v in r['transition'][1:]),'outer transition differs');math=True;kind='addressed-constant-outer-deck';claim={'native_transition':r,'operative_scope':'outer deck adds -2*pi*i to the value and zero to all positive jets; no quotient by codiagonal branch count is valid'}
            elif role=='independent-review':
                r=p['witness'];require(r in data['shell_adjudications']+data['rule_adjudications'] and p['status']==r['disposition'],'review binding mismatch');require(r.get('global_parent_promoted',r.get('global_schema_promoted',False)) is False,'unexpected global promotion');kind='native-guarded-incidence-review-history';claim={'native_review':r,'operative_scope':'historical receiver-specific incidence or rule review: same carrier means one occurrence and one terminal invocation; equality of intermediate outputs is not asserted'};debt+=['The named guarded instance is not a promotion of the unrestricted source grammar.']
            elif role=='receipt':
                gp='evidence/Retrospective-wave-three-promoted-grammar-v1.json';rules=[x for x in self.s.data(gp)['productions'] if x['id']==p['witness']];require(len(rules)==1,'receipt production absent');r=rules[0];require(r['work'] in p['works'] and r['evidence']==p['evidence'],'receipt source work/evidence mismatch');kind='named-production-receipt';claim={'production':r,'operative_scope':'archival production evidence address, with every coinput and guard retained; not an executable constructor'};refs.append(self.s.ref(gp))
            elif role=='formal-theorem':
                require(p['witness'] in data['theorem_names'],'formal name absent');stmt,lr=declaration(self.s,p['evidence'],p['witness']);refs.append(lr);kind='exact-lean-statement-address';claim={'declaration':stmt,'operative_scope':'only the displayed Lean type is addressed; its assumptions are not discharged on an external receiver'}
            else:raise ValueError('not a reviewed Wave III tail role')
            out.update(source_ref=ref,support_sources=refs,record_role_verified=True,review_complete=True,mathematical_claim_verified=math,computational_binding_verified=computational,kernel_id=kind,retained_claim=claim,retained_debt=debt,disposition='reviewed-bounded-native-kernel' if math else 'reviewed-source-scope-with-realization-debt')
        except (ValueError,KeyError,IndexError,TypeError) as e:out['unsupported_reason']=str(e)
        return out

def main():
    k=WaveThreeTail();k.s.raw('apoly/theory257_wave_three_tail.py');ids=set(k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith('RW3-')];out=[k.adjudicate(r) for r in rows];require(all(k.s.verify_unchanged().values()),'source changed');packet={'schema':'Theory257WaveThreeTail-v1','records':out,'source_pins':k.s.pins,'automatic_promotions':0};install('adjudication/theory257/wave-three-tail-review-v1.json',json_data(packet));print(json.dumps({'records':len(out),'supported':sum(x['record_role_verified'] for x in out),'math':sum(x['mathematical_claim_verified'] for x in out),'counts':dict(Counter(x.get('kernel_id','unsupported') for x in out)),'unsupported':[(x['record_id'],x.get('unsupported_reason')) for x in out if not x['record_role_verified']]}))

if __name__=='__main__':main()
