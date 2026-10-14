"""Execute digest-pinned Theory403 publication logic in the Theory404 namespace.

Campaign names/numbers alone are transposed; declared targeted patches handle
new historical context accumulation and exact independent-review routing.
There is no search for latest inputs and no mathematical authority inference.
"""
from pathlib import Path
from hashlib import sha256
import io as _io,json,re,tokenize
ROOT=Path(__file__).resolve().parents[3]
SOURCES={'publication-prep/campaign_context_v1.py': {'path': 'campaign-code/theory403/publication-prep/campaign_context_v1.py', 'bytes': 8813, 'sha256': '4304d20492d343237873431bf15162da17ee1ae4bb22c3d7fc21d71c82728576'}, 'publication-prep/compact_questions_v1.py': {'path': 'campaign-code/theory403/publication-prep/compact_questions_v1.py', 'bytes': 6321, 'sha256': '2bb5e59878f31f3a105a264c84611793f6b4fb5fc9e00c700996b44a894f6fc4'}, 'publication-prep/preflight_v1.py': {'path': 'campaign-code/theory403/publication-prep/preflight_v1.py', 'bytes': 16531, 'sha256': 'ebaadede8063796a9048ce5ef3db7b705995584990cdb41bbe10c27143a6b740'}, 'publication-prep/publication_io_v1.py': {'path': 'campaign-code/theory403/publication-prep/publication_io_v1.py', 'bytes': 6222, 'sha256': 'ee2e8b8e7853ea70dcf9383343f4caad93465db524d73934ce31142b92056f60'}, 'publication-prep/native_admission_v1.py': {'path': 'campaign-code/theory403/publication-prep/native_admission_v1.py', 'bytes': 1041, 'sha256': '73a3885287c3691df473871b9c9ff1a82fc67b84561e262ed5888d212c8c035f'}, 'publication-prep/root_contract_v1.py': {'path': 'campaign-code/theory403/publication-prep/root_contract_v1.py', 'bytes': 1458, 'sha256': 'bfeba9aec79ff7f218505fc821a9b2ca0bb43175941e921021b7071e29380659'}, 'publication-prep/finalize_continuity_v1.py': {'path': 'campaign-code/theory403/publication-prep/finalize_continuity_v1.py', 'bytes': 21107, 'sha256': '8f776a8b7e6b3ac489dfde4823a52327ee059ce71dd7d95ffee112b8646d45c2'}, 'publication-prep/publication_evidence_v1.py': {'path': 'campaign-code/theory403/publication-prep/publication_evidence_v1.py', 'bytes': 15246, 'sha256': 'e07335e9e86d59e3700acd506ea5d0bce173dc999e7a8924adb95fa7cd86b10f'}, 'publication-prep/source_context_manifest_v1.py': {'path': 'campaign-code/theory403/publication-prep/source_context_manifest_v1.py', 'bytes': 1256, 'sha256': '0235ef2d33c7b2e1e8fd07521aec0ca57c1435ef2c16eb45c511046a6c96d068'}, 'publication-prep/input_versions_v1.py': {'path': 'campaign-code/theory403/publication-prep/input_versions_v1.py', 'bytes': 4280, 'sha256': '088ed26d11cb42b3e0f269f0c9992ab1ffdef592d43c11c6a9726d52609f508d'}, 'publication-prep/publish_scoped_math_v1.py': {'path': 'campaign-code/theory403/publication-prep/publish_scoped_math_v1.py', 'bytes': 24019, 'sha256': 'd7ed2453a95262111a2fbb82315b95f615fef15c654f469a85eaf0a660928219'}, 'publication-prep/assemble_records_v1.py': {'path': 'campaign-code/theory403/publication-prep/assemble_records_v1.py', 'bytes': 8772, 'sha256': '96cf8059e6f43762582eb1ce29fc2fbc044cd9194c774cebb1cf616016ef8104'}, 'publication-prep/optional_search_admission_v1.py': {'path': 'campaign-code/theory403/publication-prep/optional_search_admission_v1.py', 'bytes': 6557, 'sha256': 'bfdeaaedbeb167a1a406fc3b18124348a16bd1cc8eb7b4a4b5ed627778aa8ac8'}, 'publication-prep/run_publication_v1.py': {'path': 'campaign-code/theory403/publication-prep/run_publication_v1.py', 'bytes': 4336, 'sha256': 'c293fe2d68bac3f2c745fd7924094a87d7a2b1ace4f233bfa07a843bfafaa170'}, 'publication-engineering/assemble_authorized_inputs_v1.py': {'path': 'campaign-code/theory403/publication-engineering/assemble_authorized_inputs_v1.py', 'bytes': 35876, 'sha256': 'd43a83db1c13273c2075fff25c5384253ddee5d6ba30e3d81a6e6b1cc4290df4'}, 'publication-engineering/finish_campaign_v1.py': {'path': 'campaign-code/theory403/publication-engineering/finish_campaign_v1.py', 'bytes': 49811, 'sha256': '1ff4f732feb530245787592e735268840f8bebc9448f12bb9720e936a2438aa6'}, 'publication-engineering/closure_receipt_views_v1.py': {'path': 'campaign-code/theory403/publication-engineering/closure_receipt_views_v1.py', 'bytes': 3696, 'sha256': '69e0e80a0be4e4b14fed30212c14248ae75afc8d5783bdc424868974ea709333'}, 'publication-engineering/whole_binding_closure_v1.py': {'path': 'campaign-code/theory403/publication-engineering/whole_binding_closure_v1.py', 'bytes': 12260, 'sha256': 'e144bc454a1d85bbbcfb058cbdd2fa6eca20f57d9bcdc0e489928343b2598b50'}, 'publication-engineering/derive_context_counts_v1.py': {'path': 'campaign-code/theory403/publication-engineering/derive_context_counts_v1.py', 'bytes': 2534, 'sha256': '8a2706e084afb04a8c6358b09fc66cc62eee964d1afba2653d45631d42a8fdde'}, 'publication-engineering/memoized_commitment_check_v1.py': {'path': 'campaign-code/theory403/publication-engineering/memoized_commitment_check_v1.py', 'bytes': 7909, 'sha256': '02f85823e6b933793680185099d6c7f2207dea22c9091f324194d5a84479ed4a'}, 'publication-engineering/review_count_view_v1.py': {'path': 'campaign-code/theory403/publication-engineering/review_count_view_v1.py', 'bytes': 4835, 'sha256': 'ead7c03c2c36b01371c1f49a57b938cfa8ecbb699c1924dc3d7120caa701fbee'}, 'publication-engineering/prepare_support_advisory_v1.py': {'path': 'campaign-code/theory403/publication-engineering/prepare_support_advisory_v1.py', 'bytes': 7790, 'sha256': 'e8e9802e56fda60a7d208590911c2acc9d1b2de13f70df51bb4deac990804289'}}
CONTEXT={'path': 'campaign-code/theory404/publication-prep/context_extensions_v1.py', 'bytes': 3883, 'sha256': '191b1d461e0ee63a27c1d47ca4c031dc770bf0b931ce0f22fd6763f632b6760b'}

def _need(ok,message):
    if not ok:raise ValueError(message)

def _raw(ref):
    path=ROOT/ref['path'];raw=path.read_bytes()
    _need(path.resolve()==path and not path.is_symlink(),'Inherited implementation path escapes its exact namespace')
    _need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed inherited implementation: '+ref['path'])
    return raw

def _advance(text):
    # Only campaign identifiers and whole decimal campaign literals change.
    # Digests and all unrelated data remain byte-for-byte source values.
    mapping={'402':'403','403':'404','404':'405'}
    text=re.sub(r'(?i)(theory|(?<![A-Za-z0-9])t)(402|403|404)(?![0-9])',lambda m:m[1]+mapping[m[2]],text)
    return re.sub(r'(?<![A-Za-z0-9_])(402|403|404)(?![A-Za-z0-9_])',lambda m:mapping[m[1]],text)

def source_for(relative):
    raw=_raw(SOURCES[relative]);tokens=[]
    for token in tokenize.generate_tokens(_io.StringIO(raw.decode()).readline):
        value=token.string
        if token.type==tokenize.NUMBER and value in ('402','403','404'):
            value=str(int(value)+1)
        elif token.type in (tokenize.STRING,tokenize.NAME,tokenize.COMMENT):
            value=_advance(value)
        tokens.append(token._replace(string=value))
    text=tokenize.untokenize(tokens)
    if relative=='publication-prep/compact_questions_v1.py':
        text=text[:text.index('def current_contexts(')]+_raw(CONTEXT).decode()
    if relative in ('publication-prep/preflight_v1.py','publication-engineering/prepare_support_advisory_v1.py'):
        text=text.replace("D+'execution-scope-v2.json'","D+'execution-scope-v1.json'")
    if relative=='publication-engineering/prepare_support_advisory_v1.py':
        text=text.replace("D+'continuity-opening/source-obligations-v1.json'","D+'opening-continuity/source-obligations-v1.json'")
    if relative=='publication-engineering/finish_campaign_v1.py':
        text=text.replace("LOCAL_REVIEW='campaign-code/theory404/review-publication/local-binding-review-v2.json'","LOCAL_REVIEW='campaign-code/theory404/review-publication/local-binding-review-v1.json'")
        old="review_path=LOCAL_REVIEW if not local.get('independent_review')else local['independent_review']['path']"
        _need(text.count(old)==1,'Expected independent-review role routing site differs')
        text=text.replace(old,"review_path=independent_review_path(contract) if not local.get('independent_review')else local['independent_review']['path']")
        location=text.index('def validate():')
        helper=r"""def independent_review_path(contract):
 decisions_ref=contract['root_publication_decisions'];checked_pin_tree(decisions_ref);decisions=read(decisions_ref['path'])
 ref=decisions['local_binding_independent_review']
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact independent binding-review pin required')
 need(re.fullmatch(r'campaign-code/theory404/review-(?:publication|continuity)/[a-z0-9-]+-v[1-9][0-9]*\.json',ref['path'])is not None,'Wrong independent binding-review role')
 need(pin(ref['path'])==ref,'Adopted independent binding review changed')
 return ref['path']

"""
        text=text[:location]+helper+text[location:]

    compile(text,str(ROOT/'campaign-code/theory404'/relative),'exec')
    return text

def execute(relative,namespace):
    _need(relative in SOURCES,'Unknown inherited implementation role')
    expected=ROOT/'campaign-code/theory404'/relative
    _need(Path(namespace['__file__']).resolve()==expected,'Wrapper role/path mismatch')
    exec(compile(source_for(relative),str(expected),'exec'),namespace)

def dependencies():
    return [*SOURCES.values(),CONTEXT]
