"""Repaired opt-in role gate; frozen v1 experiments remain byte-for-byte intact.

This validates manual attestation addresses, never their mathematical truth.
Use this source_role for subsequent reviews. Driver ranking itself is unchanged.
"""
from collections.abc import Mapping
import re
from theory284_search import Driver, provenance, request, counts, gamma_shift_ratio
from theory284_search import source_role as frozen_source_role


def source_role(record, role, question, review=None):
    if review is None:
        return frozen_source_role(record, role, question, None)
    out = frozen_source_role(record, role, question, None)
    pointer = record.pointer
    if not isinstance(pointer, Mapping) or not isinstance(review, Mapping):
        return {**out, 'disposition': 'rejected-malformed-review-binding'}
    for key in ('payload_digest', 'source_digest'):
        value = pointer.get(key)
        if not isinstance(value, str) or re.fullmatch(r'[0-9a-f]{64}', value) is None:
            return {**out, 'disposition': 'rejected-missing-or-malformed-source-pin'}
        if review.get(key) != value:
            return {**out, 'disposition': 'rejected-review-binding-mismatch'}
    return frozen_source_role(record, role, question, review)
