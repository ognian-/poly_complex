"""Exact applicability of five manually reviewed Theory257 source kernels.

This module does not promote claims. It binds the original selected payload,
checks pinned source arguments/generators, reconstructs native finite objects,
and reports the precise mathematical scope separately from wider source claims.
"""
from __future__ import annotations
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, product
import argparse
import gzip
import hashlib
import json
import re
from pathlib import Path

from theory257_role_kernels import SnapshotSources, require

ROOT = Path(__file__).resolve().parents[1]
PINS = {
  "apoly/schubert_bott_common.py": "715b494472dcd5a645438577743dbb8c663a571735ad202492d4d4c8e2bf7cdc",
  "apoly/retrospective_wave_three_promoted_grammar.py": "22469f463f78d7013737b273fffb504732a993ffa108483b38db16519b80dbf8",
  "evidence/Residual-relift-second-jet-promoted-grammar-v1.json": "fc7ab26e677762ff0bcad1eb9e3ad5acfc3c28eb5f00c822df7d819de41c9c25",
  "apoly/retrospective_wave_three_promoted_atlas.py": "7f12d77b1e8b653f6df6ce796b9dd3e926fc3d0977cb9e785d11a9c0752a82a6",
  "apoly/direct_sum_subword_link.py": "5ed70b209a7ba0240fc9b328f50ee22ea329f83d3854de989f63efbf5cc2d09d",
  "direct-sum-subword-link-theorem.md": "9c17c73f234984b212234f0b691621c865583660b3d8b2f055e78af43842cf95",
  "evidence/Direct-sum-subword-link-v1.json": "f756f055e6f8f0a942b6844f13df9316ca28bea67fe4ea97ada843152ab06663",
  "evidence/subword-Stanley-Reisner-Hochster-v1.json": "beb38aa92827ae4cdccadd4d2f2626556eed46164ac480fb447d712e9f4a19d1",
  "apoly/pipe_multicluster_metric_groupoid.py": "81e5e462f9a532cbd40bcb09a42fe3010b238174ceea5ef5360d9fa5350fc458",
  "apoly/pipe_multicluster_transition_atlas.py": "c47a1ca3fe6355291dc25bf0affafebc571f69f0b2a23a200052ba6893766ffc",
  "apoly/pipe_multicluster_isometric_completion.py": "f9364f90945757895491b1ed903218892322fcd424220823317cebd008896e8c",
  "pipe-multicluster-metric-groupoid.md": "32cb20e0ad399dfc9979b1c11c470088e99de0382ee985742bd1d957bf7fd725",
  "evidence/Pipe-multicluster-metric-groupoid-v1.json": "63ea6841ae94f1d9507e3caabfc0c6439977bbb0a02884fc2df955ef9b31d92b",
  "evidence/Pipe-multicluster-transition-atlas-v1.json": "85caeaf1fbac807958195eb5fe9aa7dcaaa5f6863b280ac795adb04d92ab7322",
  "evidence/pipe-subword-complement-map-v1.json": "462ee66c8645ba5998396a708d63642c6d71511c8f276f12e9d23b6c8c45e045",
  "apoly/sr_etp_fourth_coherence.py": "c1f8bd34c0fd6ba0182049dc558ff14acb35228df0111c573f18f88df0c41d76",
  "evidence/SR-ETP-fourth-coherence-v1.json": "ab70000ab4a307c24b22e3e7640efd7e284d56bef8727e6a983b255c64a199b5",
  "apoly/stanley_three_block_shuffle_associator.py": "bf37f787c12f171b8df847d3a7f195a6a1bd6171c7f669738cd77157e647cd6a",
  "evidence/Stanley-three-block-shuffle-associator-v1.json": "2827c01d043bb7021bcddd93443edabd0510b9be700aadd301262eabce101726",
  "apoly/theory148_atlas.py": "8c14495d22e603dcfc696022cd29bd1228f0c51167def0c9d38562753dc19e39",
  "apoly/theory148_fermat_generator.py": "5fd24a21bb30b4e3050329366002ebff59e18fa205e6c268d9805c3945a19b4d",
  "theory148-Fermat-proof-generator-theorem.md": "bb16ebd33891f6b4ec391c96034d551a10a621c9c19991f3aef04dcec33871aa",
  "theory148-Fermat-proof-generator-panel.json": "b9e7c142747a26b608eb10b1ef976c3bfe416b0975f1ca9338e0ded4fee966a9"
}
LINK = "evidence/Direct-sum-subword-link-v1.json"
PIPE = "evidence/Pipe-multicluster-metric-groupoid-v1.json"
CHART = "evidence/Pipe-multicluster-transition-atlas-v1.json"
STANLEY = "evidence/Stanley-three-block-shuffle-associator-v1.json"
SR = "evidence/SR-ETP-fourth-coherence-v1.json"
FERMAT = "theory148-Fermat-proof-generator-panel.json"


def word_product(n, word):
    p = list(range(1, n + 1))
    for i in word:
        require(type(i) is int and 1 <= i < n, "generator outside type-A carrier")
        p[i-1], p[i] = p[i], p[i-1]
    return tuple(p)


def length(p):
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))


def staircase(n):
    return tuple(i for width in range(n-1, 0, -1) for i in range(1, width+1))


def facets(word, target):
    n, ell = len(target), length(target)
    return tuple(sorted(tuple(i for i in range(len(word)) if i not in chosen)
                        for chosen in combinations(range(len(word)), ell)
                        if word_product(n, tuple(word[i] for i in chosen)) == tuple(target)))


def all_faces(facets_):
    return {x for f in facets_ for r in range(len(f)+1) for x in combinations(f, r)}


def minimal_nonfaces(facets_, n):
    fs = all_faces(facets_)
    return {x for r in range(1, n+1) for x in combinations(range(n), r)
            if x not in fs and all(x[:j]+x[j+1:] in fs for j in range(r))}


def koszul_d(chain, generators):
    out = defaultdict(int)
    for (exponent, wedge), coefficient in chain.items():
        for pos, i in enumerate(wedge):
            exp = tuple(a+b for a,b in zip(exponent, generators[i]))
            out[exp, wedge[:pos]+wedge[pos+1:]] += coefficient * (-1)**pos
    return {k:v for k,v in out.items() if v}


@lru_cache(None)
def reduced_words(p):
    if p == tuple(range(1, len(p)+1)):
        return ((),)
    out = []
    for i in range(1, len(p)):
        if p[i-1] > p[i]:
            parent = list(p)
            parent[i-1], parent[i] = parent[i], parent[i-1]
            out.extend(w+(i,) for w in reduced_words(tuple(parent)))
    return tuple(sorted(out))


def shuffle(a,b):
    for slots in combinations(range(len(a)+len(b)),len(a)):
        selected = set(slots)
        ai=bi=0
        word=[]
        for i in range(len(a)+len(b)):
            if i in selected:
                word.append(a[ai]);ai+=1
            else:
                word.append(b[bi]);bi+=1
        yield tuple(word)


def binary_shuffles(a,b):
    return tuple(w for left in a for right in b for w in shuffle(left,right))


def bfs(edges, start):
    found={start:0};queue=deque([start])
    while queue:
        a=queue.popleft()
        for b in edges[a]:
            if b not in found:
                found[b]=found[a]+1;queue.append(b)
    return found


class IncidenceKernels:
    def __init__(self, root=ROOT):
        self.sources=SnapshotSources(root)
        for path,sha in PINS.items():
            self.sources.raw(path,sha)
        self.sr_carriers=None
        self.chart_cache={}
        self.carrier_cache={}
        self.stanley_cache={}
        self.sr_cache={}
        self.link_pair_cache={}
        self.link_embeddings=None

    def data(self,path):
        return self.sources.data(path,PINS[path])

    def sr_inputs(self):
        if self.sr_carriers is None:
            cs=self.data("evidence/subword-Stanley-Reisner-Hochster-v1.json")["complexes"][:8]
            for c in cs:
                found=facets(staircase(4),tuple(c["subword_target"]))
                require(found==tuple(sorted(tuple(x) for x in c["facets"])),
                        "SR factor facets do not match native reduced-subword definition")
                require(minimal_nonfaces(found,6)=={tuple(x) for x in c["minimal_nonfaces"]},
                        "SR minimal nonfaces fail exact reconstruction")
            self.sr_carriers=cs
        return self.sr_carriers

    def indexed(self,payload,path,field):
        witness=payload.get("witness")
        require(isinstance(witness,dict) and set(witness)=={"index"},
                "not an indexed native witness")
        i=witness["index"]
        rows=self.data(path)[field]
        require(type(i) is int and 0<=i<len(rows),"witness index outside source")
        return i,rows[i]

    def link(self,p):
        require(p.get("role")=="subword-link" and p.get("works")==[2081],
                "link receipt is not an instantiated comparison")
        i,r=self.indexed(p,LINK,"link_comparisons")
        d=self.data(LINK);cs=self.sr_inputs();li,ri=r["pair"]
        require(0<=li<8 and 0<=ri<8,"factor outside reviewed SR carrier")
        q4,q8=staircase(4),staircase(8)
        require(d["triangular_words"]=={"Q4":list(q4),"Q8":list(q8)},"triangular words changed")
        if self.link_embeddings is None:
            le=tuple(tuple(x) for x in d["left_block_embeddings"])
            expected=tuple(x for x in combinations(range(28),6) if tuple(q8[j] for j in x)==q4)
            require(le==expected,"left embedding inventory changed")
            self.link_embeddings=le
        le=self.link_embeddings
        right=tuple(d["right_block_embedding"])
        require(tuple(q8[j] for j in right)==tuple(x+4 for x in q4),
                "right block is not shifted Q4")
        left=le[r["embedding"]]
        require(set(left).isdisjoint(right),"parabolic blocks overlap")
        selected=tuple(sorted(left+right))
        require(list(selected)==r["selected_positions"] and r["unused_face_size"]==16,
                "selected positions or unused face mismatch")
        pair=(li,ri)
        if pair not in self.link_pair_cache:
            u,v=cs[li],cs[ri]
            block=tuple(u["w"])+tuple(4+x for x in v["w"])
            opposite=tuple(9-block[7-j] for j in range(8))
            target=tuple(v["subword_target"])+tuple(4+x for x in u["subword_target"])
            require(opposite==target,"required opposite-chamber block reversal fails")
            # Exact selected-local reconstruction, shared under the proved
            # order-preserving embedding / commuting-alphabet isomorphism.
            localword=q4+tuple(x+4 for x in q4)
            found=facets(localword,target)
            joined=tuple(sorted(tuple(sorted(tuple(a)+tuple(6+x for x in b)))
                                for a in v["facets"] for b in u["facets"]))
            require(found==joined and bool(found),"native local link/join mismatch")
            fullleft=tuple(x for x in q8 if x<4)
            fullright=tuple(x-4 for x in q8 if x>4)
            ambient=len(facets(fullleft,tuple(v["subword_target"])))*len(facets(fullright,tuple(u["subword_target"])))
            self.link_pair_cache[pair]=(found,len(joined),ambient)
        found,count,ambient=self.link_pair_cache[pair]
        require(r["link_facets"]==r["expected_join_facets"]==count and r["exact"] is True,
                "source link summary disagrees with exact local reconstruction")
        return "parabolic-subword-link",{
            "pair":list(pair),"embedding":r["embedding"],"witness_index":i,
            "factor_facets_and_minimal_nonfaces_reconstructed":True,
            "local_link_equals_join":True,"embedding_preserves_order_and_disjoint_alphabets":True,
            "link_facets":count,"unused_face_size":16,"ambient_facets":ambient,
            "star_is_whole_ambient":count==ambient},True,[
            "Link/star theorem on this addressed finite carrier, not blanket ambient equality.",
            "Position-embedding applicability checked per record; local pair mathematics shared."]

    def carrier(self,n,level):
        key=(n,level)
        if key not in self.carrier_cache:
            require(n in (3,4) and level in (1,2,3),"outside bounded pipe carrier")
            word=tuple(range(1,n))*level+staircase(n)
            fs=facets(word,tuple(range(n,0,-1)));size=level*(n-1)
            adj={i:set() for i in range(len(fs))}
            for i,f in enumerate(fs):
                for j in range(i):
                    if len(set(f)&set(fs[j]))==size-1:
                        adj[i].add(j);adj[j].add(i)
            self.carrier_cache[key]=(fs,adj)
        return self.carrier_cache[key]

    def chart(self,identifier):
        if identifier not in self.chart_cache:
            c=next(x for x in self.data(CHART)["charts"] if x["id"]==identifier)
            source=next(x for x in self.data("evidence/pipe-subword-complement-map-v1.json")["classes"]
                        if x["n"]==c["n"] and x["subword_target"]==c["target"])
            n,k=c["n"],c["level"];prefix=k*(n-1)
            fs,adj=self.carrier(n,k)
            omitted=tuple(i for i in range(prefix) if i not in c["kept_prefix"])
            require(list(omitted)==c["omitted_prefix"],"prefix complement mismatch")
            require(tuple(source["triangular_word"])==staircase(n),"pipe sorting word changed")
            images=tuple(tuple(sorted(omitted+tuple(prefix+i for i in x["facet"])))
                         for x in source["maps"])
            require(images==tuple(tuple(x) for x in c["images"]),"chart map does not bind source occurrences")
            require(len(images)==c["witness_count"]==len(set(images)),"chart image is not injective")
            require(tuple(sorted(images))==tuple(f for f in fs if tuple(i for i in f if i<prefix)==omitted),
                    "chart is not the exact prefix stratum")
            edges={tuple(sorted(x)) for x in source["pipe_edges"]}
            induced={(j,i) for i in range(len(images)) for j in range(i)
                     if len(set(images[i])&set(images[j]))==prefix-1}
            require(edges==induced=={tuple(sorted(x)) for x in c["pipe_edges"]},
                    "pipe graph not preserved/reflected by chart")
            self.chart_cache[identifier]=(c,images,edges,fs,adj)
        return self.chart_cache[identifier]

    def pipe(self,p):
        role=p.get("role",p.get("name"))
        if role in ("cluster-transition","canonical-multicluster-transition"):
            i,r=self.indexed(p,CHART,"canonical_transitions")
            sid,tid=r["source_chart"],r["target_chart"]
        elif role=="cluster-groupoid":
            i,r=self.indexed(p,PIPE,"ordered_transitions")
            sid,tid=r["source"],r["target"]
        elif role=="cluster-metric":
            i,r=self.indexed(p,PIPE,"metric_panels")
            c,images,edges,fs,adj=self.chart(r["chart"])
            require((r["n"],r["level"])==(c["n"],c["level"]),"metric carrier mismatch")
            a,b=r["left"],r["right"]
            require(type(a) is int and type(b) is int and 0<=b<a<len(images),"metric endpoints invalid")
            padj={j:set() for j in range(len(images))}
            for s,t in edges:padj[s].add(t);padj[t].add(s)
            pd=bfs(padj,a)[b];ad=bfs(adj,fs.index(images[a]))[fs.index(images[b])]
            require(pd==ad==r["pipe_distance"]==r["ambient_distance"] and r["distortion"]==0,
                    "fresh BFS contradicts pipe metric claim")
            return "bounded-pipe-graph-isometry",{"witness_index":i,"chart":c["id"],"left":a,"right":b,
                "pipe_distance":pd,"ambient_distance":ad,"fresh_independent_BFS":True},True,[
                    "Finite type A2/A3, prefix levels 1–3, graph metric only.",
                    "No Euclidean isometry or ambient chart automorphism inferred."]
        else:
            raise ValueError("pipe evidence does not bind a reviewed transition/metric role")
        a,ai,ae,_,_=self.chart(sid);b,bi,be,_,_=self.chart(tid)
        require((a["n"],a["target"])==(b["n"],b["target"]),"different pipe classes")
        require(len(ai)==len(bi) and ae==be,"different source witness inventories/graphs")
        expected=[[j,list(ai[j]),list(bi[j])] for j in range(len(ai))]
        require(r["witness_map"]==expected,"recorded transition differs from actual address map")
        ab=dict(zip(ai,bi));ba=dict(zip(bi,ai))
        require(all(ba[ab[x]]==x for x in ai),"inverse fails")
        tested=0
        for middle in self.data(CHART)["charts"]:
            if (middle["n"],middle["target"])!=(a["n"],a["target"]):continue
            _,mi,_,_,_=self.chart(middle["id"])
            am=dict(zip(ai,mi));mb=dict(zip(mi,bi))
            require(all(mb[am[x]]==ab[x] for x in ai),"composed cocycle fails")
            tested+=1
        return "addressed-pipe-transition-groupoid",{"witness_index":i,"source":sid,"target":tid,
            "witnesses":len(ai),"fresh_inverse":True,"independently_composed_middle_charts":tested},True,[
                "Strict groupoid of addressed spans over one pipe fibre.",
                "No ambient automorphism; metric claims require their separate BFS kernel."]

    def stanley(self,p):
        if p.get("role")=="stanley-hostile":
            from schubert_bott_common import schubert_polynomial, pmul
            d=self.data(STANLEY)
            identifier=p.get("witness")
            require(identifier in d["ordinary_failure_ids"],"hostile panel not in source failure inventory")
            panel=next(x for x in d["panels"] if x["id"]==identifier)
            u,v,w=(tuple(panel[x]) for x in ("u","v","w"))
            a,b,c=map(len,(u,v,w));total=a+b+c
            target=u+tuple(a+x for x in v)+tuple(a+b+x for x in w)
            def embed(poly,offset):
                return {tuple([0]*offset)+m+tuple([0]*(total-offset-len(m))):v for m,v in poly.items()}
            actual=schubert_polynomial(target)
            expected=pmul(pmul(embed(schubert_polynomial(u),0),embed(schubert_polynomial(v),a)),
                          embed(schubert_polynomial(w),a+b))
            # Independently check the BGG result by the bounded compatible-
            # sequence definition, not merely the archived false flag.
            compatible=defaultdict(int)
            for word in reduced_words(target):
                for seq in product(*(range(1,x+1) for x in word)):
                    if any(seq[j]>seq[j+1] or (word[j]<word[j+1] and seq[j]>=seq[j+1])
                           for j in range(len(word)-1)):continue
                    exponent=tuple(seq.count(i) for i in range(1,total+1))
                    compatible[exponent]+=1
            require(dict(compatible)==actual,"BGG and compatible-sequence polynomials disagree")
            diffs=sorted(m for m in set(actual)|set(expected) if actual.get(m,0)!=expected.get(m,0))
            require(diffs and panel["ordinary_Schubert_product"] is False,"ordinary product hostile fails")
            monomial=diffs[0]
            return "ordinary-schubert-product-counterexample",{
                "panel":identifier,"blocks":[list(u),list(v),list(w)],"monomial":list(monomial),
                "actual_coefficient":actual.get(monomial,0),"product_coefficient":expected.get(monomial,0),
                "BGG_matches_independent_compatible_sequence_expansion":True},True,[
                    "Counterexample to the specified shifted ordinary Schubert direct-sum product.",
                    "Stable Stanley product and its addressed associator are not refuted."]
        require(p.get("role",p.get("name")) in ("stanley-associator","three-block-shuffle-associator"),
                "Stanley hostile/receipt/pentagon requires separate review")
        i,c=self.indexed(p,STANLEY,"associator_cells")
        d=self.data(STANLEY);panel=next(x for x in d["panels"] if x["id"]==c["panel"])
        if panel["id"] not in self.stanley_cache:
            u,v,w=(tuple(panel[x]) for x in ("u","v","w"))
            a,b,csize=map(len,(u,v,w))
            require(panel["sizes"]==[a,b,csize],"block sizes mismatch")
            uw=reduced_words(u);vw=tuple(tuple(a+x for x in z) for z in reduced_words(v))
            ww=tuple(tuple(a+b+x for x in z) for z in reduced_words(w))
            left=Counter(binary_shuffles(binary_shuffles(uw,vw),ww))
            right=Counter(binary_shuffles(uw,binary_shuffles(vw,ww)))
            target=u+tuple(a+x for x in v)+tuple(a+b+x for x in w)
            native=Counter(reduced_words(target))
            require(left==right==native,"native addressed shuffle/reduced-word fibres differ")
            self.stanley_cache[panel["id"]]=(left,right,native)
        left,right,native=self.stanley_cache[panel["id"]]
        word=tuple(c["final_word"])
        require(word in native and c["left_address"]==["(uv)w",list(word)] and
                c["right_address"]==["u(vw)",list(word)],"associator endpoint addresses mismatch")
        return "addressed-stanley-shuffle",{"witness_index":i,"panel":panel["id"],
            "word":list(word),"left_multiplicity":left[word],"right_multiplicity":right[word],
            "native_reduced_word":True,"ordinary_product_source_flag":panel["ordinary_Schubert_product"]},True,[
                "Stable type-A addressed reduced-word associator only.",
                "Ordinary Schubert multiplication and arbitrary categorical associativity are separate targets."]

    def sr(self,p):
        role=p.get("role",p.get("name"))
        four=role in ("sr-degree-four","mixed-degree-four-Koszul-cell")
        require(four or role in ("sr-three-block","three-block-Koszul-associator"),
                "SR grammar/receipt requires separately instantiated inputs")
        field="two_block_degree_four_panels" if four else "three_block_panels"
        index,r=self.indexed(p,SR,field);key=(field,index)
        if key not in self.sr_cache:
            cs=self.sr_inputs()
            ids=r["pair"] if four else r["triple"];total=6*len(ids)
            blocks=[tuple(tuple(int(offset<=j<offset+6 and j-offset in nf) for j in range(total))
                          for nf in cs[k]["minimal_nonfaces"]) for k,offset in zip(ids,range(0,total,6))]
            gs=tuple(g for block in blocks for g in block);counts=list(map(len,blocks))
            if four:
                split=counts[0]
                wedges=[w for w in combinations(range(len(gs)),4) if 0<sum(j<split for j in w)<4]
                require(len(wedges)==r["degree_four_cells"]==len(r["cells"]),"degree-four inventory mismatch")
                for wedge,cell in zip(wedges,r["cells"]):
                    boundary=koszul_d({((0,)*total,wedge):1},gs)
                    kinds=["mixed" if 0<sum(j<split for j in face)<3 else "pure" for _,face in boundary]
                    require(cell["wedge"]==list(wedge) and cell["boundary_types"]==kinds,
                            "signed wedge/boundary-type record mismatch")
                    require(cell["bidegree"]==[sum(j<split for j in wedge),sum(j>=split for j in wedge)],
                            "bidegree mismatch")
                    require(len(boundary)==cell["boundary_term_count"]==4 and not koszul_d(boundary,gs),
                            "signed degree-four boundary fails")
                require(counts==[r["left_generators"],r["right_generators"]],"generator counts differ")
            else:
                wedges=[(a,counts[0]+b,counts[0]+counts[1]+c)
                        for a,b,c in product(*(range(x) for x in counts))]
                require(counts==r["generator_counts"] and len(wedges)==r["tricolour_degree_three_cells"],
                        "tricolour inventory mismatch")
                require(r["parenthesized_generator_lists_equal"] is True,"source list-associator mismatch")
                for wedge in wedges:
                    require(not koszul_d(koszul_d({((0,)*total,wedge):1},gs),gs),"signed tricolour d² fails")
            require(r["all_second_boundaries_zero"] is True,"source aggregate disagrees")
            self.sr_cache[key]={"witness_index":index,"source_panel":field,"factor_ids":ids,
                "generator_counts":counts,"actual_cell_count":len(wedges),"d_squared_zero":True,
                "nonvacuous":bool(wedges),"generator_list_associativity":not four}
        return "signed-disjoint-sr-koszul",self.sr_cache[key],True,[
            "Relative signed Koszul/SR carrier, not absolute geometric cell dimension.",
            "Zero-cell panels validate a vacuous differential claim and list associativity, not a nonzero filler.",
            "No Hochster product or ambient direct-sum identification inferred."]

    def fermat(self,p):
        match=re.fullmatch(r"T148-FERMAT-(\d+)-(\d+)-(\d+)",p["id"])
        require(match is not None,"not a Fermat compiler route")
        orbit,shift,matching=map(int,match.groups());d=self.data(FERMAT)
        require(0<=orbit<len(d["routes"]) and 0<=shift<6 and 0<=matching<15,"Fermat index out of bounds")
        r=d["routes"][orbit];a=r["representative"];M=d["matchings"][matching]
        require(len(a)==6 and all(type(x) is int and 1<=x<=6 for x in a),"wrong character carrier")
        images={tuple(u*x%7 for x in a) for u in range(1,7)}
        require(len(images)==6 and tuple(a)==min(images) and all(sum(x)==21 for x in images),
                "character fails rational Hodge/Galois orbit predicates")
        applicable=[j for j,pairs in enumerate(d["matchings"]) if
                    sorted(x for pair in pairs for x in pair)==list(range(6)) and
                    all(a[x]+a[y]==7 for x,y in pairs)]
        require(applicable==r["matching_routes"] and matching in applicable and r["chosen"]==min(applicable),
                "retained matching inventory mismatch")
        require(p["route"]==[f"GaloisOrbit{orbit}",f"Shift{shift}",f"Matching{matching}","RamanujanKernel","RootPlaneMacro"]
                and p["compressed_choice"]==(matching==r["chosen"]),"route fields differ from source compiler")
        return "fermat7-compiler-applicability",{"orbit":orbit,"shift":shift,"matching":matching,
            "representative":a,"Galois_orbit_size":6,"all_Galois_sums":21,
            "matching_pairs":M,"compressed_choice":p["compressed_choice"]},False,[
                "Exact route applicability in fixed smooth degree-seven Fermat rational sector.",
                "Geometric root-plane/intersection and Gram/Fourier theorem is source-scoped, not freshly proved here.",
                "No integral saturation, deformation or general Hodge conclusion."]

    def adjudicate(self,row):
        out={"record_id":row["record_id"],"collection":row["collection"],"payload_sha256":row["payload_sha256"],
             "record_role_verified":False,"mathematical_claim_verified":False,"automatic_promotions":0,
             "authority":"manual shared source-kernel argument plus exact per-instance applicability"}
        p=row["payload"];ev=p.get("evidence")
        if ev not in (LINK,PIPE,CHART,STANLEY,SR,FERMAT):
            out["disposition"]="outside-reviewed-native-kernels"
            return out
        try:
            p,ref=self.sources.selected_occurrence(row)
            if p["id"] in ("P941","RW3-RECEIPT-00013"):
                kernel,witness,math,debt=self.wrapper(p)
            else:
                method={LINK:self.link,PIPE:self.pipe,CHART:self.pipe,STANLEY:self.stanley,SR:self.sr,FERMAT:self.fermat}[ev]
                kernel,witness,math,debt=method(p)
            out.update(kernel_id=kernel,record_role_verified=True,mathematical_claim_verified=math,
                       mathematical_claim_scope="exact bounded witness described in retained_claim only" if math else
                            "compiler applicability only; source geometric theorem not re-proved",
                       source_ref=ref,retained_claim=witness,retained_debt=debt,
                       disposition="supported-native-witness" if math else "supported-compiler-applicability",
                       support_sources=[self.sources.ref(ev)])
            if kernel=="signed-disjoint-sr-koszul" and not witness["nonvacuous"]:
                out["disposition"]="supported-vacuous-koszul-instance"
            if kernel in ("archival-link-receipt","guarded-sr-kernel-declaration"):
                out["disposition"]="supported-source-role-only"
                out["mathematical_claim_scope"]="declaration/provenance only, no instantiated mathematical output"
        except (ValueError,KeyError,IndexError,StopIteration,TypeError) as error:
            out.update(disposition="requires-separate-native-review",reason=str(error))
        return out

    def wrapper(self,p):
        grammar=self.data("evidence/Residual-relift-second-jet-promoted-grammar-v1.json")["productions"]
        if p["id"]=="RW3-RECEIPT-00013":
            expected={"evidence":LINK,"id":"RW3-RECEIPT-00013","role":"receipt",
                      "status":"proof-backed-native-finite","witness":"P942","works":[2081]}
            require(p==expected,"archival receipt differs from reviewed native projection")
            rule=next(x for x in grammar if x["id"]=="P942")
            require(rule["name"]=="IdentifyDirectSumSubwordLink" and rule["work"]==2081
                    and rule["evidence"]==LINK,"receipt does not bind the declared grammar rule")
            return "archival-link-receipt",{"production":"P942","work":2081,
                "claim":"archival reference to the link/star source theorem"},False,[
                    "Receipt has no selected factor pair or embedding and is not itself an instantiated link map.",
                    "Use parabolic-subword-link only after exact native input and witness binding."]
        rule=next(x for x in grammar if x["id"]=="P941")
        require(p==rule and p["work"]==2080 and p["name"]=="LiftSRETPToFourthCoherence"
                and p["input_sorts"]==["SRETPExternalProduct","StanleyThreeBlockShuffleAssociator"]
                and p["arity"]==2 and p["output_sort"]=="SRETPFourthCoherence",
                "SR declaration does not bind the reviewed two-input schema")
        return "guarded-sr-kernel-declaration",{"production":"P941","work":2080,
            "input_sorts":p["input_sorts"],"output_sort":p["output_sort"],
            "claim":"declares the signed external-product coherence mechanism"},False,[
                "Needs actual disjoint-variable generator lists, ring, wedge signs and occurrence/target binding.",
                "Pure-factor faces remain load-bearing; sort-name presence does not instantiate the differential.",
                "No absolute geometric dimension or ambient direct-sum identification follows."]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    selected=ROOT/"adjudication/theory257/selected-records-v1.jsonl.gz"
    rows=[json.loads(line) for line in gzip.open(selected,"rt")]
    kernel=IncidenceKernels()
    out=[kernel.adjudicate(r) for r in rows if r["payload"].get("evidence") in (LINK,PIPE,CHART,STANLEY,SR,FERMAT)]
    require(all(kernel.sources.verify_unchanged().values()),"source changed during audit")
    dest=ROOT/args.output
    require(dest.parent.resolve()==(ROOT/"adjudication/theory257").resolve(),"output outside own campaign directory")
    require(not dest.exists(),"append-only output already exists")
    dest.write_text(json.dumps({"schema":"theory257-native-incidence-kernels/v1","automatic_promotions":0,
        "checker_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_pins":kernel.sources.pins,"records":out,
        "counts":dict(Counter(x["disposition"] for x in out)),
        "kernel_counts":dict(Counter(x.get("kernel_id","unsupported") for x in out))},
        sort_keys=True,indent=2)+"\n")
    print(json.dumps({"records":len(out),"counts":dict(Counter(x["disposition"] for x in out)),
                      "kernel_counts":dict(Counter(x.get("kernel_id","unsupported") for x in out)),
                      "unsupported":{x["record_id"]:x.get("reason") for x in out if not x["record_role_verified"]}},
                     sort_keys=True))


if __name__=="__main__":
    main()
