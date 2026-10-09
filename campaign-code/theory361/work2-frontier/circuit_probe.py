"""Complete C4 ordered receiver and actual Work2-to-central quotient maps."""
from pathlib import Path
from collections import deque
import json
from heisenberg_probe import mul,inv,E,X,Y,Z
OUT=Path(__file__).resolve().parent
EDGE_IMAGES={1:X,2:Y,3:inv(Y),4:inv(X)}
def image(word):
    g=E
    for v in word:g=mul(g,EDGE_IMAGES[abs(v)] if v>0 else inv(EDGE_IMAGES[abs(v)]))
    return g
def main():
    vertices=list(range(4));edges=[(i,(i+1)%4) for i in vertices]
    circuits=[[1,2,3,4],[-4,-3,-2,-1]]
    endpoints=[['tail'+str(i),'head'+str((i-1)%4)] for i in vertices]
    failures=[]
    for omitted in range(4):
        tree=[e for i,e in enumerate(edges) if i!=omitted];adj={v:[] for v in vertices}
        for a,b in tree:adj[a].append(b);adj[b].append(a)
        u,v=edges[omitted];q=deque([(u,[u])]);seen={u};path=None
        while q:
            z,p=q.popleft()
            if z==v:path=p;break
            for h in adj[z]:
                if h not in seen:seen.add(h);q.append((h,p+[h]))
        absent=[(a,b) for i,a in enumerate(path) for b in path[i+1:] if (a,b) not in edges and (b,a) not in edges]
        if len(path)!=4 or not absent:raise ArithmeticError('genuine chordless supportingclique failure')
        failures.append(dict(omitted_edge=omitted+1,tree_path=path,absent_supporting_clique_pairs=absent))
    checks=[]
    for k in range(-6,7):
        word=[1]*k+[2]*k+[3]*k+[4]*k if k>=0 else [-1]*(-k)+[-2]*(-k)+[-3]*(-k)+[-4]*(-k)
        value=image(word)
        if value!=E:raise ArithmeticError('completefamily typedpoweredrelator specialization')
        checks.append(dict(k=k,value=list(value)))
    if image([1,2,4,3])!=Z:raise ArithmeticError('nonabelian order-reversal hostile')
    # Finite k=1-only shortcut admits a receiver rejecting k=2.
    shortcut_images={1:X,2:Y,3:E,4:inv(mul(X,Y))}
    def shortcut(k):
        g=E
        for j in range(1,5):
            h=shortcut_images[j]
            for z in range(abs(k)):g=mul(g,h if k>=0 else inv(h))
        return g
    if shortcut(1)!=E or shortcut(2)!=Z:raise ArithmeticError('k1 truncation versus k2 central hostile')
    source=json.loads((OUT.parents[1]/'theory358/root/work2-poly-group-comparison.json').read_text())
    chordmaps={source['source_chords'][0]:[1],source['source_chords'][1]:[2],source['source_chords'][2]:[2,3]}
    inc=json.loads((OUT.parents[2]/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence']['face_endpoints']
    adj={}
    for a in source['source_tree']:
        u,v=inc[a];adj.setdefault(u,[]).append((v,a+1));adj.setdefault(v,[]).append((u,-a-1))
    def path(u,v):
        q=deque([(u,[])]);seen={u}
        while q:
            z,p=q.popleft()
            if z==v:return p
            for h,a in adj[z]:
                if h not in seen:seen.add(h);q.append((h,p+[a]))
        raise ArithmeticError('actualnative tree disconnected')
    based=[]
    for i,a in enumerate(source['source_chords']):
        u,v=inc[a];native=path(29,u)+[a+1]+[-z for z in reversed(path(29,v))]
        target=[]
        for v in native:
            tw=chordmaps.get(abs(v)-1,[])
            target+=tw if v>0 else [-z for z in reversed(tw)]
        wanted=X if i==0 else Y if i==1 else E
        if image(target)!=wanted:raise ArithmeticError('actualbasedF14 quotient composition')
        based.append(dict(generator=i+1,source_chord=a,native_based_edge_word=native,C4_presentation_word=target,Heisenberg_value=list(wanted)))
    r=dict(schema='Theory361ChordlessOrderedCentralComparison-v1',automatic_promotions=0,source_source_scoped_premise='2609.16345 DicksLeary completepoweredpresentation; identification withBBG requires that namedsource theorem',graph=dict(vertices=vertices,oriented_edges=edges,biconnected=True,chordless=True,complete_ordered_simple_circuits_up_to_rotation=circuits,endpoint_quotient_classes=endpoints,flag_complex='actualS1; pi1=Z',tree_clique_spanner_failures=failures),presentation=dict(generators=['e1','e2','e3','e4'],all_relators='e1^k e2^k e3^k e4^k for every integerk; inverses/reversedcircuit retained',k1_elimination='e4=(e1e2e3)^-1; allotherpoweredrelators retained',abelianization='Z^3',finite_presentation_claim=False),actual_nonabelian_receiver=dict(group='integralHeisenberg',edge_images=['x','y','y^-1','x^-1'],all_k_proof='x^k y^k y^-k x^-k=identity by adjacent literal freecancellation, valid everyintegerk',exact_bounded_checks=checks,surjective=True,order_hostile=dict(reordered=[1,2,4,3],value=list(Z),same_abelianized_word=True),k1_only_hostile=dict(images=['x','y','1','(xy)^-1'],k1=list(shortcut(1)),k2=list(shortcut(2)),all_k_formula='z^(k(k-1)/2)')),actual_original_Work2_comparison=dict(source='actualbasedF14 native41/54 graph',target='changed C4 completepoweredpresentationcomplex with infinitelymany2cells',basis_words=based,group_map='a1->e1,a2->e2,a3->e2e3,other11->identity',surjective=True,composition_to_Heisenberg='original a1->x,a2->y,remaining12->identity',native_edge_map={str(a):chordmaps.get(a,[]) for a in range(54)},presentation_2cell_extension='each poweredrelator maps to literal adjacentcancellation disk in Heisenberg nilmanifold; retained allintegerk',original_commutator_disk='still fails because [x,y]=z',original_graph_group_isomorphism=False,graph_C4_pi1_identified_with_edge_presentation=False),native_realization_guard='actual graph-to-presentationcomplex and presentation2cell-to-nilmanifold maps; no claim that matricesalone produceattachingmaps')
    (OUT/'chordless-ordered-central-comparison.json').write_text(json.dumps(r,indent=2)+'\n');print('chordlessC4 completefamily + actualF14 centralcomposition verified')
if __name__=='__main__':main()
