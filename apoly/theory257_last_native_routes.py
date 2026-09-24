"""Last 76 canonical routes: bounded witnesses and explicit history scopes."""
import ast,json,re
from collections import Counter
from fractions import Fraction
from theory257_adjudication import selected,install,json_data,digest
from theory257_role_kernels import require
from theory257_canonical_declarations import CanonicalDeclarations,ATLAS

RWT={
'receipt':('Retrospective-wave-two-promoted-grammar','retrospective_wave_two_promoted_atlas'),
'work2-schema':('Work2-addressed-seam-schema-atlas','work2_addressed_seam_schema_atlas'),
'work2-parent':('Work2-relative-unit-prism-boundaries','work2_relative_unit_prism_boundaries'),
'cluster-prefix':('Pipe-cluster-prefix-strata','pipe_cluster_prefix_strata'),
'multicluster-witness':('Pipe-multicluster-isometric-completion','pipe_multicluster_isometric_completion'),
'multicluster-flip':('Pipe-multicluster-isometric-completion','pipe_multicluster_isometric_completion'),
'multicluster-metric':('Pipe-multicluster-isometric-completion','pipe_multicluster_isometric_completion'),
'stanley-shuffle':('Stanley-direct-sum-proof-fibration','stanley_direct_sum_proof_fibration'),
'eml-overlap':('nonlinear-EML-local-system','nonlinear_eml_local_system'),
'hdag-nerve':('HDAG-higher-arity-joint-nerve','hdag_higher_arity_joint_nerve'),
'bgp-double':('BGP-addressed-double-reflection','bgp_addressed_double_reflection'),
'search-candidate':('wave-two-enabled-grammar-search','wave_two_enabled_grammar_search'),
'independent-review':('wave-two-independent-reconstruction','wave_two_independent_reconstruction')}

class LastNativeRoutes:
    def __init__(self):self.c=CanonicalDeclarations();self.s=self.c.s
    def data(self,name):return self.s.data('evidence/'+name+'-v1.json')
    def ref(self,name):return self.s.ref('evidence/'+name+'-v1.json')
    def sbg(self,p):
        from schubert_bott_common import length,longest,right_simple,word_product,compose
        refs=[];math=False;debt=['The four proof-forest species are distinct: common endpoints or counts do not identify them.'];role=p['role'];parts=p['id'].split('-');kind=parts[1];i=int(parts[-1]) if parts[-1].isdigit() else None
        if kind=='PROOF':
            name='Schubert-pipe-proof-forest';data=self.data(name);flat=[(c,s,w) for c in data['roots'] for s in ('nilHecke_paths','pipe_witnesses','subword_facets','Bott_words') for w in c[s]];c,s,w=flat[i-1];require(role==s and p['witness']==w and p['root']==f'S{c["n"]}-'+ '-'.join(map(str,c['w'])),'forest root/species/witness binding differs');n=c['n'];target=tuple(c['w']);require(n in (3,4),'forest finite frame')
            if s=='nilHecke_paths':
                state=longest(n)
                for j in w:require(1<=j<n and state[j-1]>state[j],'non-descending nilHecke address');state=right_simple(state,j)
                require(state==target,'descending word wrong endpoint');scope='one descending adjacent-transposition word from longest to the marked permutation; its polynomial/operator interpretation is not separately reproved'
            elif s=='Bott_words':require(word_product(n,w)==target and len(w)==length(target),'nonreduced Bott word');scope='one reduced word for the marked permutation, retained as an ordered resolution history rather than identified with another species'
            elif s=='subword_facets':
                Q=(1,2,1) if n==3 else (1,2,3,1,2,1);opposite=compose(longest(n),compose(target,longest(n)));complement=[Q[j] for j in range(len(Q)) if j not in w];require(sorted(set(w))==w and all(0<=j<len(Q) for j in w) and len(complement)==length(opposite) and word_product(n,complement)==opposite,'complementary reduced word differs');scope='one complementary facet after the explicitly opposite-chamber target adapter'
            else:
                word,seq,exponents=w;require(len(word)==len(seq)==length(target) and word_product(n,word)==target,'pipe reduced word differs');require(all(1<=b<=a for a,b in zip(word,seq)) and all(seq[j]<=seq[j+1] and (word[j]>=word[j+1] or seq[j]<seq[j+1]) for j in range(len(word)-1)),'incompatible pipe sequence');require([seq.count(j) for j in range(1,n+1)]==exponents,'pipe term multiplicity differs');scope='one compatible-sequence monomial witness; repeated monomials retain multiplicity, not a Boolean Newton support'
            claim={'root':c['w'],'species':s,'witness':w,'operative_scope':scope};math=True;kernel='exact-selected-schubert-forest-witness';refs.extend([self.ref(name),self.s.ref('apoly/schubert_pipe_proof_forest.py'),self.s.ref('apoly/schubert_bott_common.py')])
        elif kind=='HELDOUT':
            name='Schubert-prospective-heldout-freeze';r=self.data(name)['cases'][i-1];require(p['role']==r['id'] and p['family']==r['family'],'heldout input projection differs');claim={'frozen_query':r,'operative_scope':'address of a frozen input/answer commitment; reconstruction status is historical attribution, not evidence from the commitment'};kernel='frozen-native-question-address';refs.append(self.ref(name))
        elif kind=='SEARCH':
            name='Schubert-recursive-grammar-search';r=next(x for x in self.data(name)['candidate_extensions'] if 'SBG-SEARCH-'+x['id']==p['id']);require(role==r['name'] and p['guard']==r['guard'],'candidate guard/name differs');claim={'native_candidate':r,'operative_scope':'typed candidate request with the actual finite/chamber/multiplicity guard; search does not discharge it'};kernel='source-guarded-candidate-request';refs.extend([self.ref(name),self.s.ref('apoly/schubert_recursive_grammar_search.py')])
        elif kind=='RECON':
            name='Schubert-independent-reconstruction';require(p['role']=='SC02' and self.data(name)['promotion_challenges']['SC02'] is True,'different selected review');claim={'native_challenge':'SC02','operative_scope':'source registers SC02 as True literally in the challenge table; that flag is not an independent replay of a Cech proof'};kernel='literal-review-assertion-with-proof-debt';debt+=['Recover the actual finite-profile coboundary argument before using SC02 as a constructor.'];refs.extend([self.ref(name),self.s.ref('apoly/schubert_independent_reconstruction.py')])
        else:
            require(kind=='FORMAL','unreviewed Schubert role');name='Schubert-Bott-formal-gate';names=self.data(name)['formal_groups'][role];src='env-lean/EnvLean/SchubertBottSpine.lean';text=self.s.text(src);decls=[]
            for theorem in names:
                m=re.search(r'^(?:theorem|lemma)\s+'+re.escape(theorem)+r'\b.*?(?=\n(?:theorem|lemma|def|structure|inductive|end)\b|\Z)',text,re.M|re.S);require(m is not None,'formal group declaration absent');decls.append(m.group())
            claim={'declarations':decls,'operative_scope':'named group of the displayed Lean types: algebraic telescoping, observer updates or fixed finite counts, not an external geometric theorem'};kernel='precise-formal-group-address';refs.extend([self.ref(name),self.s.ref(src),self.s.ref('apoly/schubert_bott_formal_gate.py')])
        return kernel,claim,debt,refs,math
    def eag(self,p):
        kind=p['id'].split('-')[1];refs=[];i=int(p['id'].rsplit('-',1)[1]) if kind!='RULE' else None;math=False
        if kind=='CANDIDATE':
            name='recursive-rule-anti-unification';r=self.data(name)['derived_rule_candidates'][i-1];require(all(p[k]==r[k] for k in ('parent','schema','guard')) and p['role']==r['id'],'anti-unified source projection differs');claim={'native_candidate':r,'operative_scope':'Cartesian generation of seven schema names per parent candidate, retaining rather than solving the parent obligation'};kernel='schema-on-candidate-proposal';refs.extend([self.ref(name),self.s.ref('apoly/recursive_rule_anti_unification.py')])
        elif kind=='RULE':
            name='elliptic-adaptive-cleanroom';r=next(x for x in self.data(name)['rule_adjudication'] if p['id']=='EAG-RULE-'+x['id']);require(p['status']==r['verdict'] and p['reason']==r['reason'],'review verdict differs');scope={'R05':'two fixed response matrices of ranks1 and2, not a Jacobian refinement of an arbitrary named MC factor','R12':'the cone for diag(1,-1) over Q has kernel and cokernel dimensions1; not universal derived descent'}[r['id']];claim={'native_review':r,'operative_scope':scope};kernel='specific-native-laboratory-review-history';refs.extend([self.ref(name),self.s.ref('apoly/elliptic_adaptive_cleanroom.py')])
        else:
            require(kind=='HELDOUT','unreviewed elliptic route');name='elliptic-adaptive-prospective-freeze';r=self.data(name)['cases'][i-1];require(p['role']==r['id'] and p['family']==r['family'],'heldout input differs');claim={'frozen_query':r,'operative_scope':'coefficient-change typing question (Q to F3) with sealed answer commitment; matching type names cannot erase the coefficient guard'};kernel='coefficient-sensitive-frozen-query';refs.append(self.ref(name))
        return kernel,claim,['No schema name or historical accepted label proves a receiver-local theorem.'],refs,math
    def rwt(self,p):
        role=p['role'];name,gen=RWT[role];data=self.data(name);refs=[self.ref(name),self.s.ref('apoly/'+gen+'.py')];i=int(p['id'].rsplit('-',1)[1])-1;w=p.get('witness');math=False;debt=['Preserve exact source carrier, ordered inputs and occurrence guards; no arbitrary-rank or global construction is inferred.']
        if role=='receipt':
            r=data['productions'][-25:][i];require(w==r['evidence'] and p['works']==[r['work']],'receipt projection differs');scope='one publication receipt for a source production with all guard obligations retained';kernel='native-production-receipt'
        elif role=='work2-schema':
            r=data['alpha_classes'][i];require(w=={'id':r['id'],'count':r['count']} and p['status']==('literal' if r['literal'] else 'retained-nonliteral'),'seam class differs');require(sum(x['alpha_class']==r['id'] for x in data['seams'])==r['count'],'alpha-class multiplicity differs');scope='oriented seam class after common prefix/suffix removal and first-occurrence vertex renaming; nonliteral cores still require an actual seam cell';kernel='addressed-seam-normalization-history'
        elif role=='work2-parent':
            r=data['derived_parent_faces'][i];require(w==r['boundary_digest'],'Work2 boundary index differs');scope='native composite 2-boundary certificate, not a supplied unit-exchange 3-filler';kernel='work2-two-boundary-certificate-history'
        elif role=='cluster-prefix':
            r=data['classes'][i];require(w=={'n':r['n'],'target':r['target']} and p['status']==r['disposition'],'prefix scope differs');scope='bounded length-additive prefix embedding or the exact dimension/no-prefix obstruction; equal cardinalities cannot repair missing positions';kernel='bounded-prefix-applicability-history'
        elif role in ('multicluster-witness','multicluster-flip'):
            flat=[(r,im) for r in data['classes'] for im in r['images' if role=='multicluster-witness' else 'pipe_edges']];r,im=flat[i];expected={'n':r['n'],'target':r['target']}
            if role=='multicluster-witness':expected.update(level=r['minimal_level'],image=im)
            else:expected['edge']=im
            require(w==expected,'addressed multicluster projection differs');scope='indexed facet or flip inside the specified minimum-level prefix stratum; graph realization is retained with its source proof, not generalized';kernel='addressed-multicluster-witness-history'
        elif role=='multicluster-metric':
            r=data['metric_pair_tests'][i];require(w==r,'metric pair index differs');require(r['pipe_distance']==r['ambient_distance'],'source distance disagreement');scope='one finite source/ambient graph-distance comparison, not an arbitrary Euclidean metric or convex realization';kernel='finite-graph-distance-certificate-history'
        elif role=='stanley-shuffle':
            from stanley_direct_sum_proof_fibration import direct_sum,shuffles,stanley_truncation,multiply
            from schubert_bott_common import reduced_words
            r=data['finite_packet'][i];require(w==r,'Stanley pair differs');a,b=r['sizes'];u,v=tuple(r['u']),tuple(r['v']);left,right=reduced_words(u),reduced_words(v);words={z for l in left for q in right for z in shuffles(l,tuple(a+x for x in q))};target=set(reduced_words(direct_sum(u,v)));require(words==target and len(left)==r['left_word_count'] and len(right)==r['right_word_count'] and len(target)==r['direct_word_count'],'shuffle fibre differs');require(stanley_truncation(direct_sum(u,v),4)==multiply(stanley_truncation(u,4),stanley_truncation(v,4)),'stable coefficient product differs');math=True;scope='exact addressed reduced-word shuffle fibre and four-variable Stanley truncation; ordinary Schubert multiplication is separately retained and may fail';kernel='exact-selected-stanley-shuffle'
        elif role=='eml-overlap':
            flat=[(o,r) for o in data['overlaps'] for r in o['samples']];o,r=flat[i];require(w=={'edge':o['edge'],'step':o['inner_deck_transition'],'sample':r},'EML overlap index differs');scope='historical local transition sample. The old local generator has a dyy sign error already corrected at Work2082; use the corrected tower for actual Hessians';kernel='historical-eml-transition-with-correction';refs.extend([self.ref('nonlinear-EML-higher-jet-tower'),self.s.ref('apoly/nonlinear_eml_higher_jet_tower.py')]);debt+=['Hessian transition arithmetic alone cannot certify that its entries are true derivatives.'];r={'overlap':o['edge'],'step':o['inner_deck_transition'],'sample':r,'selected_zero_deck_transition_unaffected':o['inner_deck_transition']==0}
        elif role=='hdag-nerve':
            from hdag_higher_arity_joint_nerve import profile
            r=data['panels'][i];require(w==r and digest(profile(r['arity'],r['filled']))==digest(r),'joint witness nerve differs');math=True;scope='complement witness family: every proper joint intersection is inhabited but total intersection empty, giving boundary-simplex homology; a genuine shared witness, not a formal label, fills it';kernel='exact-selected-joint-witness-nerve'
        elif role=='bgp-double':
            from bgp_addressed_double_reflection import q,mm
            from pipe_multicluster_incidence_geometry import matrix_rank
            r=data['rows'][i];require(w==r,'BGP source lab differs');A=[[q(x) for x in line] for line in r['stacked_map']];B=[[q(x) for x in line] for line in r['quotient_map']];rank=matrix_rank(A);require(rank==r['rank']==r['double_reflection_comparison_rank'] and 2-rank==r['derived_kernel_dimension']==r['heart_reflected_dimension'] and all(x==0 for line in (mm(B,A) if B else []) for x in line),'BGP kernel quotient differs');math=True;scope='this literal rational source-fork matrix and quotient annihilation, not a Gram-channel-commutation or arbitrary braid criterion';kernel='exact-selected-bgp-quotient'
        elif role=='search-candidate':
            r=(data['shell_ranking']+data['rule_ranking'])[i];require(w==r,'lexical candidate index differs');scope='capability token-overlap ranking with retained feature commitment; a capability name is not a mathematical producer';kernel='capability-overlap-proposal-history'
        else:
            r=(data['shell_adjudications']+data['rule_adjudications'])[i];require(w==r and p['status']==r['disposition'],'native review index differs');scope='source-address and theorem-hypothesis review retaining missing same-carrier maps; finite guarded SR/BGP instances do not promote their global parent';kernel='same-carrier-obligation-review-history'
        return kernel,{'native_witness':r,'operative_scope':scope},debt,refs,math
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(row['collection']=='proof_routes' and row['record_id'].startswith(('RWT-','SBG-','EAG-')),'outside last-native frame');p,ref=self.s.selected_occurrence(row);refs=self.c.ancestry(ATLAS,'proof_routes',p);prefix=p['id'].split('-')[0];src={'RWT':'retrospective_wave_two_promoted_atlas','SBG':'schubert_bott_promoted_atlas','EAG':'elliptic_adaptive_promoted_atlas'}[prefix];refs.append(self.s.ref('apoly/'+src+'.py'));kind,claim,debt,rr,math=getattr(self,prefix.lower())(p);out.update(source_ref=ref,support_sources=refs+rr,record_role_verified=True,review_complete=True,mathematical_claim_verified=math,kernel_id=kind,retained_claim=claim,retained_debt=debt,disposition='reviewed-bounded-native-witness' if math else 'reviewed-native-role-with-exact-scope')
        except (ValueError,KeyError,IndexError,TypeError,FileNotFoundError,StopIteration) as e:out['unsupported_reason']=str(e)
        return out

def main():
    k=LastNativeRoutes();k.s.raw('apoly/theory257_last_native_routes.py');ids=set(k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);rows=[r for r in selected() if r['record_id'] in ids and r['record_id'].startswith(('RWT-','SBG-','EAG-'))];out=[k.adjudicate(r) for r in rows];require(all(k.s.verify_unchanged().values()),'source changed');packet={'schema':'Theory257LastNativeRoutes-v1','records':out,'source_pins':k.s.pins,'automatic_promotions':0};install('adjudication/theory257/last-native-routes-v1.json',json_data(packet));print(json.dumps({'records':len(out),'supported':sum(x['record_role_verified'] for x in out),'math':sum(x['mathematical_claim_verified'] for x in out),'counts':dict(Counter(x.get('kernel_id','unsupported') for x in out)),'unsupported':[(x['record_id'],x.get('unsupported_reason')) for x in out if not x['record_role_verified']]}))

if __name__=='__main__':main()
