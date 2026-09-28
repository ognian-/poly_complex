"""Main-authored adjudication of every frozen contact, not automatic relevance."""
import json
from functools import lru_cache
from theory257_adjudication import ROOT, install, json_data, file_sha

JUDGMENTS={
't304-coord-discriminant-exponents':('direct inherited input','Smith exponents motivate the full quadratic form; alone they do not classify isotropy.'),
'P6200':('bounded method contact','Smith index-two recipe needs the actual integral Gram and even quadratic form; no automatic curve realization.'),
't132-work-4078':('useful separator','Rational Witt equality forgets integral lattice scale. Retain the actual lattice and discriminant pairing.'),
'coord-t241-integral':('changed receiver','Rank49 older lattice is not the actual rank175 surface lattice. Old determinant cannot be substituted.'),
'T244-RESIDUAL-03':('open obligation contact','Index-2^90 Chow overlattice near/global saturation is a different comparison, not a certificate for current N.'),
'coord-t233-db':('nonresponsive','Elliptic discriminant/torsion DB product is not this discriminant quadratic module.'),
't300-coord-response-residue':('direct inherited mechanism','Addressed pole/residue geometry is an input target for noisy reconstruction, not a sample-error producer.'),
'T283-ROUTE-native':('different pole receiver','Gamma pole-strip separation has analytic contour debt and cannot certify matrix-response spectral roots.'),
't283-native':('duplicate different receiver','Same gamma pole-strip mechanism, not a second independent useful contact.'),
'RWT-EML-OVERLAP-0014':('nonresponsive guarded history','Historical sampled jet overlap, with corrected sign warning, is not a rational response enclosure.'),
'RWT-EML-OVERLAP-0016':('duplicate nonresponsive history','Another point of the same EML overlap sample; neither independent evidence nor a noisy spectral adapter.'),
'P26148':('different pole receiver','Finite gamma-lattice collision walls may inspire separation tests, but do not produce sampled matrix poles.'),
'kcn-Jordan-curvature':('observer analogy only','Noncommutative two-by-two curvature is not the actual injected prefix receiver or inverse construction.'),
'T303-ROUTE-solid':('direct inherited input','Actual prefix coefficient localization supports the new native inverse proof; solid realization remains unpaid.'),
't303-solid':('duplicate direct input','Same native coefficient-curvature argument, not an independent proof origin.'),
't209-e-work-20641':('changed receiver','Jones nontransversal rank ideals differ from e-adic native coefficient localization.'),
't209-work-20641':('duplicate changed receiver','Same Jones rank-ideal claim; no map to the curved coefficient algebra is declared.'),
'T224-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD':('nonresponsive obligation','Same-object filtered-period comparison is a broad Hodge debt, not a coefficient inverse.'),
't143-object-Hodge-cone':('observer analogy only','Homology/spectral/cone naming supplies no actual chain or pulled-back metric.'),
'RPD-R-metric':('useful residual contract','Metric fold defect must retain the pulled-back Gram; zero does not follow from homology equivalence.'),
'P12907':('changed receiver','KMS-state quotient pullback is not a chain Laplacian metric transport without an actual comparison.'),
'Rrjaccel':('changed derivative order','Nonlinear Hessian acceleration residual is not this linear chain refinement; useful guard against conflation.'),
'RPD-W2518':('useful historical mechanism','Metric residuals compose by pullback, not scalar addition; consistent with E^t G E and residual pencil retention.'),
'P44919':('direct inherited input','Existing CE triple constructor checks full ambiguity; ordered integral cup comparison is the new missing producer.'),
'P44929':('direct inherited contract','Nonzero representative must survive the full indeterminacy; ordered bar periods provide the new check.'),
'nfmH05':('unbound higher comparison','Multiplihedron cup comparison is a higher-path record, not a CE-to-Heisenberg nerve binding.'),
'P19887':('changed coefficients and group','Finite Jacobi semidirect group differs from the torsion-free integral Heisenberg circle lattice.'),
'T192-ROUTE-WORK-15787':('useful law recovery','Exact same coordinate Heisenberg law; does not itself supply the integral Massey cochain or period comparison.'),
't192-e-work-15787':('duplicate law recovery','Same group-law evidence, not an independent example.'),
'P6206':('family contact','Fermat family schema requires actual equations/flatness/current coefficients before any Chow use.'),
't131-work-3991':('useful coefficient separator','Cyclotomic Fourier plane sums are actual Chow classes; equal homology does not imply rational equivalence.'),
'P44931':('direct source contract','Good integral Prym family, actual Fourier correspondences, support and Todd/inertia are all required; not octic transport.'),
'T163-RES-RESULT-023':('useful multiplicity warning','Normalized measures erase absolute cycle multiplicity; current four components retain each multiplicity one.'),
'coord-t239-blowup-chow-hodge':('changed receiver','Bl_P1(P3) Tate Chow dimensions do not identify a Prym or current sixfold family.'),
'coord-t233-building-spectrum':('nonresponsive','Building spectral multiplicities are unrelated to native algebraic cycle multiplicities.')}

@lru_cache(None)
def source(path):
    text=(ROOT/path).read_text()
    return [json.loads(line) for line in text.splitlines()] if path.endswith('.jsonl') else json.loads(text)

def resolve(p):
    address=p['source'];path=address['path']
    assert file_sha(ROOT/path)==address['sha256']
    data=source(path)
    if 'line' in address:data=data[address['line']-1]
    ptr=address.get('json_pointer')
    if ptr:
        for part in ptr.strip('/').split('/'):
            part=part.replace('~1','/').replace('~0','~')
            data=data[int(part)] if isinstance(data,list) else data[part]
    if isinstance(data,dict) and data.get('id')==p['id']:return data
    rows=data if isinstance(data,list) else [r for key in ('nodes','edges','higher_cells','proof_routes','residual_signatures') for r in data.get(key,[])]
    matches=[r.get('payload',r) for r in rows if r.get('payload',r).get('id')==p['id']]
    assert len(matches)==1,(path,p['id'])
    return matches[0]

def build():
    raw=json.loads((ROOT/'theory305-source-probes.json').read_text());rows=[]
    for query in raw['queries']:
        for arm in ('metadata','reviewed_roles'):
            for p in query['result'][arm]['portfolio']:
                record=resolve(p);status,reason=JUDGMENTS[p['id']]
                rows.append({'question':query['question']['id'],'arm':arm,'record_id':p['id'],
                    'source':p['source'],'literal_source_record':record,'disposition':status,
                    'main_reason':reason,'record_to_port_binding':False,'automatic_promotions':0})
    assert len(rows)==36 and {r['record_id'] for r in rows}==set(JUDGMENTS)
    install('theory305-search-reviewed.json',json_data({'schema':'Theory305ContactAdjudication-v1',
        'probe':{'path':'theory305-source-probes.json','sha256':file_sha(ROOT/'theory305-source-probes.json')},
        'source_occurrences':rows,'unique_records':len(JUDGMENTS),
        'autonomous_new_constructions':0,'source_record_bindings':0,'automatic_promotions':0,
        'interpretation':'manual receiver-local triage; useful inherited mechanisms and explicit wrong-receiver exclusions, not ranking gain'}))

if __name__=='__main__':build()
