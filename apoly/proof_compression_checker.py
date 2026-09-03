"""Small source-isolated checker for transparent proof-macro certificates.

The checker certifies only lossless abbreviation: the macro expands to the
declared token word with exactly the declared typed boundary and guards.  It
does not certify a semantic rewrite between different words.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json


CHECKER_ID = "Coh_poly/external-transparent-macro-checker/v1"


def _digest(value):
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")).hexdigest()


@dataclass(frozen=True, slots=True)
class MacroClaim:
    identifier: str
    source_sort: str
    target_sort: str
    guards: tuple[str, ...]
    expansion: tuple[str, ...]
    expansion_digest: str


@dataclass(frozen=True, slots=True)
class MacroCertificate:
    checker: str
    claim_digest: str
    reference_digest: str
    success: bool
    reason: str
    certificate_digest: str


def verify_macro(claim: MacroClaim, reference: MacroClaim):
    tests = (
        claim.identifier == reference.identifier,
        claim.source_sort == reference.source_sort,
        claim.target_sort == reference.target_sort,
        claim.guards == reference.guards,
        claim.expansion == reference.expansion,
        claim.expansion_digest == _digest(claim.expansion),
        reference.expansion_digest == _digest(reference.expansion),
    )
    success = all(tests)
    unsigned = {
        "checker": CHECKER_ID,
        "claim_digest": _digest(claim),
        "reference_digest": _digest(reference),
        "success": success,
        "reason": "exact-transparent-expansion" if success else "claim-reference-mismatch",
    }
    return MacroCertificate(**unsigned, certificate_digest=_digest(unsigned))


def verify_certificate(certificate: MacroCertificate):
    unsigned = asdict(certificate)
    supplied = unsigned.pop("certificate_digest")
    return supplied == _digest(unsigned) and certificate.checker == CHECKER_ID
