"""Shared canonicalization helpers for the Works 877--896 campaign."""
from __future__ import annotations

from dataclasses import asdict, is_dataclass
import hashlib
import json
from pathlib import Path


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    raw = json.dumps(canonical(value), sort_keys=True,
                     separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def seal_payload(payload: dict, key: str = "archive_digest") -> dict:
    sealed = dict(payload)
    sealed[key] = digest({**sealed, key: ""})
    return sealed


def payload_bytes(payload: dict) -> bytes:
    return (json.dumps(canonical(payload), indent=2, sort_keys=True) + "\n").encode()


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_path(path: str) -> str:
    return sha256_bytes((root() / path).read_bytes())


def seal_report(report: dict) -> dict:
    sealed = dict(report)
    sealed["digest"] = digest({**sealed, "digest": ""})
    return sealed


def internal_digest_exact(payload: dict) -> bool:
    for key in ("archive_digest", "corpus_digest", "attack_digest"):
        if key in payload:
            return payload[key] == digest({**payload, key: ""})
    return False
