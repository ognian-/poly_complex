"""Strict advisory extensions; inherited native receivers remain unchanged.

An extension digest is the sole activation.  Source cards and written grammar
recipes are retrieval objects, never inferred native inputs or promotions.
"""
from copy import deepcopy
from hashlib import sha256
import json

from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory267_retrieval import DeterministicTextIndex


def verify_extension(path, expected, backend_path):
    verify_manifest(path, expected)
    manifest = json.loads((ROOT / path).read_text())
    if (type(manifest.get('automatic_promotions')) is not int
            or manifest['automatic_promotions'] != 0
            or type(manifest.get('new_native_rules')) is not int
            or manifest['new_native_rules'] != 0):
        raise ValueError('strict advisory zero-promotion extension required')
    for ref in manifest['parent_manifests']:
        if file_sha(ROOT / ref['path']) != ref['sha256']:
            raise ValueError('changed inherited dependency manifest: ' + ref['path'])
    reviewed = manifest['reviewed_unactivated_backend']
    source = (ROOT / backend_path).read_text()
    active = "EXTENSION_SHA='" + expected + "'"
    if source.count(active) != 1 or reviewed['path'] != backend_path:
        raise ValueError('sole declared backend activation required')
    normalized = source.replace(active, "EXTENSION_SHA='PENDING'", 1).encode()
    if sha256(normalized).hexdigest() != reviewed['sha256']:
        raise ValueError('backend changed beyond reviewed digest activation')


def extension_pins(path, backend_path):
    manifest = json.loads((ROOT / path).read_text())
    result = {r['path']: r['sha256']
              for r in manifest['pins'] + manifest['parent_manifests']}
    for name in (path, backend_path):
        result[name] = file_sha(ROOT / name)
    return result


def question_context(path, question):
    inventory = json.loads((ROOT / path).read_text())
    if type(inventory.get('automatic_promotions')) is not int or inventory['automatic_promotions'] != 0:
        raise ValueError('zero-promotion question context required')
    return dict(
        authority='root-reviewed exact full-question context; advisory, no inferred input',
        automatic_promotions=0,
        query_variant='exact original registered question context',
        rows=[r for r in inventory['rows'] if r['question'] == question])


class ExternalSourceCards:
    """A separate selected-primary-source branch, outside mirrored corpora."""

    def __init__(self, path):
        self.path = path
        self.inventory = json.loads((ROOT / path).read_text())
        if (type(self.inventory.get('automatic_promotions')) is not int
                or self.inventory['automatic_promotions'] != 0
                or self.inventory.get('activation_review_pending') is not False):
            raise ValueError('zero-promotion external source inventory required')
        rows = self.inventory['cards']
        for row in rows:
            if (row.get('input_sort') != 'SourceCard'
                    or row.get('executable') is not False
                    or type(row.get('automatic_promotions')) is not int
                    or row.get('automatic_promotions') != 0):
                raise ValueError('external source card is advisory only')
        self.index = DeterministicTextIndex(rows, concepts=True)

    def query(self, question, limit):
        found = self.index.search(question, limit)
        # An explicit version identifier is an address, not a semantic match.
        addressed = [deepcopy(r) for r in self.inventory['cards']
                     if r['paper_id'].casefold() in question.casefold()]
        if addressed:
            found = dict(found, portfolio=addressed[:limit], abstained=False,
                         before_cap=len(addressed), lost_to_cap=max(0, len(addressed)-limit),
                         matching='explicit versioned source identifier')
        found.update(
            inventory={'path': self.path, 'sha256': file_sha(ROOT / self.path)},
            authority='selected versioned primary-source research recipes; receiver applicability requires local adjudication',
            branch='reviewed external source; independent of September and October mirrors',
            automatic_promotions=0, native_input_inferred=False,
            mirrored_corpus_counts_changed=False)
        return found
