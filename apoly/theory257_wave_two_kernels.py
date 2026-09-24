"""Native disjoint SR witnesses and corrected-scope EML route review."""
import argparse,gzip,hashlib,json,math
from collections import Counter
from itertools import combinations,product
from pathlib import Path
from theory257_role_kernels import SnapshotSources,require
from theory257_incidence_kernels import IncidenceKernels,minimal_nonfaces,all_faces,koszul_d

ROOT=Path(__file__).resolve().parents[1]
SR='evidence/SR-ETP-external-product-v1.json'
PINS={
 'apoly/nonlinear_eml_local_system.py':'4165fccf781cc56208b37f316f9f6241486fa0361eeb854926da45b7e6fcc934',
 'apoly/nonlinear_eml_response_descent.py':'469605f4f950a2143bc6aec4cee8e3cc2028d8f79e57cd6a3a7a30323ac1a112',
 'apoly/nonlinear_eml_higher_jet_tower.py':'5952623ccf910a3a18b9ec65718683d55222cab496b5c5119185452c328984c5',
 'apoly/sr_etp_external_product.py':'b591a342d1807890f3634130162f83484769a699a7ab80fc2a381bedd6038bd7',
 'apoly/retrospective_wave_two_promoted_atlas.py':'b060ac4ca7bae60eed376912a71f4cb4762f4bcde59aa98d72fcf4b5d94e282a'}

class WaveTwoKernels:
    def __init__(self,root=ROOT):
        self.native=IncidenceKernels(root);self.sources=self.native.sources
        for p,s in PINS.items():self.sources.raw(p,s)
        self.cache={}
    def matches(self,row):
        p=row['payload']
        return row['collection']=='proof_routes' and p.get('role') in ('sr-etp-pair','sr-koszul-triple','eml-response') or row['collection']=='higher_cells' and p.get('evidence')==SR
    def sr_panel(self,pair):
        key=tuple(pair)
        if key in self.cache:return self.cache[key]
        li,ri=pair;cs=self.native.sr_inputs();require(0<=li<8 and 0<=ri<8,'SR carrier outside eight-factor census')
        l,r=cs[li],cs[ri];lf=[tuple(x) for x in l['facets']];rf=[tuple(6+x for x in f) for f in r['facets']]
        joined=[tuple(sorted(a+b)) for a in lf for b in rf]
        ln={tuple(x) for x in l['minimal_nonfaces']};rn={tuple(6+x for x in f) for f in r['minimal_nonfaces']}
        require(minimal_nonfaces(joined,12)==ln|rn,'join minimal nonfaces do not split')
        lp=Counter(map(len,all_faces(lf)));rp=Counter(map(len,all_faces(rf)));jp=Counter(map(len,all_faces(joined)));conv=Counter()
        for a,ca in lp.items():
            for b,cb in rp.items():conv[a+b]+=ca*cb
        require(conv==jp,'face product mismatch')
        ordered=sorted(ln|rn);gs=[tuple(int(v in nf) for v in range(12)) for nf in ordered];lc=len(ln)
        require(all(set(nf)<=set(range(6)) for nf in ordered[:lc]) and all(set(nf)<=set(range(6,12)) for nf in ordered[lc:]),'native ordered factor split differs')
        pairs=list(product(range(lc),range(lc,len(gs))))
        triples=[w for w in combinations(range(len(gs)),3) if any(i<lc for i in w) and any(i>=lc for i in w)]
        source=self.sources.data(SR)['rows'][8*li+ri]
        require(source['pair']==pair and source['mixed_ETP_S_pair_cells']==len(pairs) and source['mixed_Koszul_degree_three_cells']==len(triples),'native source enumeration differs')
        self.cache[key]=(gs,pairs,triples,source);return self.cache[key]
    def sr(self,p):
        if p.get('role') in ('sr-etp-pair','sr-koszul-triple'):
            pair=p['witness']['pair'];index=p['witness']['index'];role=p['role'];gs,pairs,triples,source=self.sr_panel(pair)
            require(p['works']==[2058] and type(index) is int,'SR route work/index guard differs')
            cells=pairs if role=='sr-etp-pair' else triples;require(0<=index<len(cells),'SR local cell index absent');wedges=[cells[index]]
            # Global route ID enumerates each pair's cells in native product order.
            field='mixed_ETP_S_pair_cells' if role=='sr-etp-pair' else 'mixed_Koszul_degree_three_cells'
            offset=sum(r[field] for r in self.sources.data(SR)['rows'][:8*pair[0]+pair[1]])
            require(p['id']==f'RWT-{role.upper()}-{offset+index+1:04d}','SR global route index not bound to local wedge')
        else:
            import re
            m=re.fullmatch(r'mixed-(pair|triple)-\((\d+), (\d+)\)',p['name']);require(m is not None,'SR higher not a mixed-cell family')
            pair=[int(m[2]),int(m[3])];gs,pairs,triples,source=self.sr_panel(pair);wedges=pairs if m[1]=='pair' else triples
            require(p['multiplicity']==len(wedges) and len(wedges)>0,'SR family multiplicity not actual wedge count')
        boundaries=[]
        for w in wedges:
            first=koszul_d({((0,)*12,tuple(w)):1},gs);require(not koszul_d(first,gs),'native signed d² does not vanish')
            boundaries.append({'wedge':list(w),'boundary_terms':len(first)})
        return 'disjoint-sr-mixed-koszul-witness',True,{'factor_pair':pair,'native_enumeration':source,'checked_wedges':boundaries,
            'operative_claim':'disjoint addressed SR join has the union of factor nonfaces, multiplying face polynomial, and signed mixed Koszul d²=0'},[
            'Only the external product on disjoint variables, not an identification with a direct-sum subword complex.',
            'Monomial cross-S-pair scope; no ordinary Schubert product, Hochster multiplication or arbitrary geometric coherence.'],[self.sources.ref(SR,json_pointer=f'/rows/{8*pair[0]+pair[1]}')]
    def eml(self,p):
        panels=[{'point':[x,y],'sheet':n,'steps':[t,u]} for x,y in ((.2,1.25),(.2,1.5),(.5,1.25),(.5,1.5)) for n in range(-2,3) for t in (-1,0,1) for u in (-1,0,1)]
        i=int(p['id'].rsplit('-',1)[1])-1;require(0<=i<len(panels),'EML source panel absent')
        require(p=={'id':p['id'],'role':'eml-response','status':'jet-action-cocycle','works':[2060],'witness':panels[i]},'EML route projection mismatch')
        from nonlinear_eml_higher_jet_tower import macro_series,vector
        x,y=panels[i]['point'];n=panels[i]['sheet'];t,u=panels[i]['steps']
        jets=[macro_series(x,y,s,2) for s in (n,n+t,n+t+u)]
        a,b,c=[vector(j,2) for j,A in jets];err=max(abs(((bb-aa)+(cc-bb))-(cc-aa)) for aa,bb,cc in zip(a,b,c))
        require(err<2e-11,'corrected finite cocycle fails')
        A=jets[0][1];gap=2/(y*y*A*A);require(abs(gap)>0,'Hessian correction unexpectedly zero')
        actual_dyy=2*jets[0][0].get((0,2),0j);derived_dyy=-1/(y*y*A)+1/(y*y*A*A)
        require(abs(actual_dyy-derived_dyy)<2e-11,'existing Taylor successor differs from independent derivative')
        correction='evidence/nonlinear-EML-higher-jet-tower-v1.json';native=self.sources.data(correction)
        require('superseded' in native['correction'] and '+1/(y^2*A^2)' in native['correction'].replace(' ',''),'existing correction not explicitly recorded')
        return 'eml-historical-jet-correction-boundary',False,{'native_panel':panels[i],
            'operative_scope':'order0/1 transition cocycles retain their native meaning; old order2 arrays telescope but their dyy is not the macro Hessian',
            'reviewed_claim_rejection':'uncorrected dyy interpreted as an actual second derivative',
            'correct_formula':'dyy=-1/(y^2*A)+1/(y^2*A^2)',
            'source_formula':'dyy=-1/(y^2*A)-1/(y^2*A^2)',
            'exact_correction_difference':'2/(y^2*A^2)',
            'correction_difference_at_panel':[gap.real,gap.imag],
            'corrected_evaluator_cocycle_max_error':err,'existing_native_correction':native['correction'],
            'mechanism':'telescoping coboundary; it holds for any assigned tuple and therefore cannot validate derivative semantics'},[
            'Use the already corrected higher-jet source for actual two-jets; no duplicate evaluator is introduced.',
            'Principal/right-half-plane local logarithm only; no global scalar branch or arbitrary network effectivity.',
            'This recovers an existing historical correction, not a first discovery or a random error-rate estimate.'],[
            self.sources.ref('apoly/nonlinear_eml_local_system.py',line=35),
            self.sources.ref('apoly/nonlinear_eml_response_descent.py',line=26),
            self.sources.ref('apoly/nonlinear_eml_higher_jet_tower.py',line=240),self.sources.ref(correction)]
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(self.matches(row),'outside reviewed wave2 kernel');p,ref=self.sources.selected_occurrence(row)
            k,math_,claim,debt,refs=self.eml(p) if p.get('role')=='eml-response' else self.sr(p)
            out.update(record_role_verified=True,mathematical_claim_verified=math_,kernel_id=k,source_ref=ref,retained_claim=claim,retained_debt=debt,
                       disposition='supported-native-kernel' if math_ else 'supported-history-with-existing-mathematical-correction',support_sources=refs+[self.sources.ref(x) for x in PINS])
        except (ValueError,KeyError,IndexError,TypeError) as e:out.update(disposition='requires-separate-native-review',reason=str(e))
        return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);args=ap.parse_args();k=WaveTwoKernels()
    rows=[json.loads(x) for x in gzip.open(ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')];out=[k.adjudicate(r) for r in rows if k.matches(r)]
    require(all(k.sources.verify_unchanged().values()),'source changed');dest=ROOT/args.output;require(not dest.exists() and dest.parent.resolve()==ROOT/'adjudication/theory257','invalid output')
    report={'schema':'theory257-wave-two-review/v1','records':out,'source_pins':k.sources.pins,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'counts':dict(Counter(r['disposition'] for r in out)),'automatic_promotions':0};dest.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps({'counts':report['counts'],'unsupported':{r['record_id']:r.get('reason') for r in out if not r['record_role_verified']}}))
if __name__=='__main__':main()
