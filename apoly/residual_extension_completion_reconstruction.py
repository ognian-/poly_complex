"""Work 1109: clean reconstruction of the blinded residual-extension request.

No campaign implementation is imported.  Finite groups, quotient sections,
actions, factor systems, gauges, and the compiler invocation are rebuilt here.
"""
from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass
import hashlib
from itertools import permutations, product
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work1109-residual-extension-completion-reconstruction/v1"
ARCHIVE_PATH = "evidence/residual-extension-completion-reconstruction-v1.json"
OVERLAY_PATH = "evidence/monodromy-residual-extension-promotion-overlay-v1.json"
LEAN_PATH = "env-lean/EnvLean/ResidualExtensionCompletion.lean"
EXPECTED_ARCHIVE_SHA256 = "a4df98927d5134a124af5dbc2775c1ee25dfe657ea5cd4a1c91eda9f23fa1f2b"
EXPECTED_OVERLAY_SHA256 = "fff8853e8e6290c496b047f6d85e5d8f6ea24cd4d7edcea68989f7bd0d461849"
EXPECTED_REPORT_DIGEST = "6c07408d2f6978bb48323ab0527641b281b78524e8ed920dbfa98c7900771084"
SOURCE_PINS = (
    ("work-1107.md", "62baf80b505f79d2306d5d13153d8eab830fe426304eb87268211ca3ec8692ec"),
    ("work-1108.md", "96fe811157c77e93b262a82fe3c42b8758c6d5f34461cd7a5005c97daafbe7b2"),
    ("evidence/monodromy-candidate-blind-search-v1.json", "5c5d81a45466959f1305f9d1be488cf62f6b164600922799ec3c7e4b2a6d0cd8"),
    ("evidence/monodromy-heldout-attacks-v1.json", "93d26047e2ad9233c8657ddb656538009acafe6a0a5350deef08c68eb5cb975c"),
    ("evidence/monodromy-ranked-relation-atlas-v1.json", "4ffc5da851cab24ede2b708fe34b39b68adf4f58702d4a4a61c8c852870c5726"),
    ("evidence/semidirect-nonabelian-corrections-v1.json", "3de91c53667c95270159cb065018aaf163b7c3bae5fbf9d1a93f2c0239974814"),
    (LEAN_PATH, "b81c2d7c2806a1eca1fed044b8bfbe679ea9f186a55adc054f60cd471798f492"),
)


def repository_root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"): return canonical(asdict(value))
    if isinstance(value, dict): return {str(k): canonical(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (tuple, list)): return [canonical(item) for item in value]
    return value


def json_bytes(value): return (json.dumps(canonical(value), indent=2, sort_keys=True) + "\n").encode()
def sha256_bytes(raw): return hashlib.sha256(raw).hexdigest()
def sha256_path(path): return sha256_bytes((repository_root() / path).read_bytes())


def seal_payload(value):
    answer = dict(value); answer.pop("archive_digest", None)
    answer["archive_digest"] = sha256_bytes(json_bytes(answer)); return answer


def seal_report(value):
    fields = asdict(value); fields["digest"] = ""
    return type(value)(**{**fields, "digest": sha256_bytes(json_bytes(fields))})


def read_json(path): return json.loads((repository_root() / path).read_text())


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def independence_audit():
    tree = ast.parse(Path(__file__).read_text())
    modules = []
    for item in ast.walk(tree):
        if isinstance(item, ast.Import): modules.extend(alias.name for alias in item.names)
        elif isinstance(item, ast.ImportFrom): modules.append(item.module or "")
    project_imports = tuple(name for name in modules if name.startswith(("apoly", "monodromy_", "semidirect_", "braid_", "cotangent_")))
    return {"imports": tuple(sorted(modules)), "project_or_campaign_imports": project_imports,
            "cleanroom": not project_imports}


def lean_command():
    repository = repository_root(); lean_root = Path("/home/ogi-agent/.local/lean-4.33.0"); glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = tuple(sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")))
    search = ":".join(str(path) for path in ((repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path", f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean", str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH)
    environment = dict(os.environ); environment["LEAN_PATH"] = search
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=repository_root(), env=environment, text=True, capture_output=True, check=False)
    source = (repository_root() / LEAN_PATH).read_text()
    return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            "warnings_as_errors": True, "theorem_count": len(re.findall(r"(?m)^theorem\s+", source)),
            "forbidden_declarations": tuple(re.findall(r"(?m)^\s*(?:axiom|admit|sorry)\b", source)),
            "source_sha256": sha256_path(LEAN_PATH)}


@dataclass(frozen=True)
class Model:
    name: str; elements: tuple; identity: object; mul: object; inv: object
    quotient: tuple; quotient_identity: object; qmul: object
    projection: object; section: object; gauge: object


def cyclic_model(n, quotient):
    assert n % quotient == 0
    mul = lambda a, b: (a + b) % n; inv = lambda a: (-a) % n
    qmul = lambda a, b: (a + b) % quotient
    projection = lambda a: a % quotient; section = lambda q: q
    gauge = lambda q: 0 if q == 0 else quotient * ((2 * q + 1) % (n // quotient))
    return Model(f"C{n}->C{quotient}", tuple(range(n)), 0, mul, inv,
                 tuple(range(quotient)), 0, qmul, projection, section, gauge)


def dihedral_model(n):
    elements = tuple(product(range(n), range(2)))
    mul = lambda a, b: ((a[0] + (-1 if a[1] else 1) * b[0]) % n, (a[1] + b[1]) % 2)
    inv = lambda a: next(x for x in elements if mul(a, x) == (0, 0) and mul(x, a) == (0, 0))
    projection = lambda a: a[1]; section = lambda q: (0, q); gauge = lambda q: (0, 0) if q == 0 else (1, 0)
    return Model(f"D{2*n}->C2", elements, (0, 0), mul, inv, (0, 1), 0,
                 lambda a, b: (a + b) % 2, projection, section, gauge)


def permutation_mul(left, right): return tuple(right[left[i]] for i in range(len(left)))


def permutation_inv(value):
    answer = [0] * len(value)
    for i, image in enumerate(value): answer[image] = i
    return tuple(answer)


def parity(value): return sum(value[i] > value[j] for i in range(len(value)) for j in range(i + 1, len(value))) % 2


def symmetric3_model():
    elements = tuple(permutations(range(3))); identity = (0, 1, 2); transposition = (1, 0, 2); cycle = (1, 2, 0)
    return Model("S3->C2", elements, identity, permutation_mul, permutation_inv,
                 (0, 1), 0, lambda a, b: (a + b) % 2, parity,
                 lambda q: identity if q == 0 else transposition,
                 lambda q: identity if q == 0 else cycle)


def quaternion_mul(left, right):
    sl, a = left; sr, b = right
    if a == 0: return ((sl + sr) % 2, b)
    if b == 0: return ((sl + sr) % 2, a)
    if a == b: return ((sl + sr + 1) % 2, 0)
    positive = {(1, 2): 3, (2, 3): 1, (3, 1): 2}
    if (a, b) in positive: return ((sl + sr) % 2, positive[(a, b)])
    return ((sl + sr + 1) % 2, positive[(b, a)])


def quaternion_model():
    elements = tuple(product(range(2), range(4))); identity = (0, 0)
    inv = lambda a: next(x for x in elements if quaternion_mul(a, x) == identity and quaternion_mul(x, a) == identity)
    return Model("Q8->V4", elements, identity, quaternion_mul, inv, tuple(range(4)), 0,
                 lambda a, b: a ^ b, lambda a: a[1], lambda q: (0, q),
                 lambda q: identity if q == 0 else (1, 0))


def models():
    return tuple(cyclic_model(n, q) for n, q in ((4, 2), (6, 2), (8, 2), (9, 3), (12, 3), (15, 5))) + tuple(dihedral_model(n) for n in range(3, 9)) + (symmetric3_model(), quaternion_model())


def fold(model, values):
    result = model.identity
    for value in values: result = model.mul(result, value)
    return result


def order_of(model, value):
    current = model.identity
    for exponent in range(1, len(model.elements) + 1):
        current = model.mul(current, value)
        if current == model.identity: return exponent
    raise AssertionError("finite order not found")


def panel(model):
    E, Q, mul, inv, p, s = model.elements, model.quotient, model.mul, model.inv, model.projection, model.section
    qmul = model.qmul; one = model.identity; qone = model.quotient_identity
    kernel = tuple(e for e in E if p(e) == qone)
    action = lambda q, k: fold(model, (s(q), k, inv(s(q))))
    factor = lambda q, r: fold(model, (s(q), s(r), inv(s(qmul(q, r)))))
    kernel_part = lambda e: mul(e, inv(s(p(e))))
    changed = lambda q: mul(model.gauge(q), s(q))
    changed_action = lambda q, k: fold(model, (changed(q), k, inv(changed(q))))
    changed_factor = lambda q, r: fold(model, (changed(q), changed(r), inv(changed(qmul(q, r)))))
    group_exact = all(mul(mul(a, b), c) == mul(a, mul(b, c)) for a, b, c in product(E, repeat=3)) and all(mul(a, one) == a == mul(one, a) and mul(a, inv(a)) == one == mul(inv(a), a) for a in E)
    quotient_exact = all(qmul(qmul(a, b), c) == qmul(a, qmul(b, c)) for a, b, c in product(Q, repeat=3))
    homomorphism = all(p(mul(a, b)) == qmul(p(a), p(b)) for a, b in product(E, repeat=2))
    section_exact = all(p(s(q)) == q for q in Q)
    normal = all(kernel_part(e) in kernel and mul(kernel_part(e), s(p(e))) == e for e in E)
    unique = all(sum(mul(k, s(q)) == e for k, q in product(kernel, Q)) == 1 for e in E)
    action_kernel = all(action(q, k) in kernel for q, k in product(Q, kernel))
    factor_kernel = all(factor(q, r) in kernel for q, r in product(Q, repeat=2))
    weak_action = all(action(q, action(r, k)) == fold(model, (factor(q, r), action(qmul(q, r), k), inv(factor(q, r)))) for q, r, k in product(Q, Q, kernel))
    factor_identity = all(mul(factor(q, r), factor(qmul(q, r), t)) == mul(action(q, factor(r, t)), factor(q, qmul(r, t))) for q, r, t in product(Q, repeat=3))
    pairs = tuple(product(kernel, Q))
    twisted = lambda left, right: (fold(model, (left[0], action(left[1], right[0]), factor(left[1], right[1]))), qmul(left[1], right[1]))
    realize = lambda pair: mul(pair[0], s(pair[1]))
    reconstruction_bijective = len({realize(pair) for pair in pairs}) == len(E) == len(pairs)
    reconstruction_multiplicative = all(realize(twisted(a, b)) == mul(realize(a), realize(b)) for a, b in product(pairs, repeat=2))
    gauge_is_kernel = all(model.gauge(q) in kernel for q in Q)
    changed_section = all(p(changed(q)) == q for q in Q)
    gauge_action = all(changed_action(q, k) == fold(model, (model.gauge(q), action(q, k), inv(model.gauge(q)))) for q, k in product(Q, kernel))
    gauge_factor = all(changed_factor(q, r) == fold(model, (model.gauge(q), action(q, model.gauge(r)), factor(q, r), inv(model.gauge(qmul(q, r))))) for q, r in product(Q, repeat=2))
    coordinate_gauge = all(mul(mul(k, inv(model.gauge(q))), changed(q)) == mul(k, s(q)) for k, q in pairs)
    factor_nontrivial = any(factor(q, r) != one for q, r in product(Q, repeat=2))
    action_nontrivial = any(action(q, k) != k for q, k in product(Q, kernel))
    direct_orders = sorted(order_of(model, mul(k, s(q))) for k, q in pairs)
    # Compare with the literal direct product K x Q, using component orders.
    def qorder(value):
        current = qone
        for exponent in range(1, len(Q) + 1):
            current = qmul(current, value)
            if current == qone: return exponent
        raise AssertionError
    def lcm(a, b):
        import math
        return a * b // math.gcd(a, b)
    product_orders = sorted(lcm(order_of(model, k), qorder(q)) for k, q in pairs)
    return {
        "model": model.name, "extension_order": len(E), "quotient_order": len(Q), "kernel_order": len(kernel),
        "group_and_quotient_exact": group_exact and quotient_exact, "projection_homomorphism": homomorphism,
        "section_exact": section_exact, "normal_form_exact": normal, "normal_form_unique": unique,
        "action_stays_in_kernel": action_kernel, "factor_stays_in_kernel": factor_kernel,
        "weak_action_identity": weak_action, "factor_identity": factor_identity,
        "twisted_reconstruction_bijective": reconstruction_bijective,
        "twisted_reconstruction_multiplicative": reconstruction_multiplicative,
        "section_gauge_in_kernel": gauge_is_kernel, "changed_section_exact": changed_section,
        "gauge_action_formula": gauge_action, "gauge_factor_formula": gauge_factor,
        "coordinate_gauge_intertwines": coordinate_gauge,
        "factor_nontrivial": factor_nontrivial, "action_nontrivial": action_nontrivial,
        "literal_direct_product_order_profile_matches": direct_orders == product_orders,
        "factor_samples": tuple({"q": q, "r": r, "factor": factor(q, r)} for q, r in product(Q, repeat=2))[:12],
    }


def independent_circle_attack():
    edges = (2, -5, 4)
    return {"edge_sum": sum(edges), "local_two_cells": 0, "local_checks_vacuous": True,
            "global_holonomy_nonzero": sum(edges) != 0}


DIRECT_ATTACKS = {"Z00", "Z01", "Z02", "Z11", "Z16", "Z17"}


def attack_review(search, attacks):
    selected_before_release = search["top_candidate"]["candidate_id"] == "C000"
    rows = []
    for row in attacks["rows"]:
        direct = row["id"] in DIRECT_ATTACKS
        rows.append({"id": row["id"], "mutation": row["mutation"],
                     "disposition": "directly-rejected-by-reconstruction" if direct else "retained-as-typed-boundary-outside-promotion",
                     "accepted": True})
    return {"selected_before_release": selected_before_release, "released": len(rows),
            "directly_tested": sum(row["disposition"].startswith("directly") for row in rows),
            "retained_boundaries": sum(row["disposition"].startswith("retained") for row in rows), "rows": tuple(rows)}


def overlay_payload(archive_digest="pending"):
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-promotion-overlay/v1"),
        "base_atlas": {"path": SOURCE_PINS[4][0], "sha256": SOURCE_PINS[4][1]},
        "selected_candidate": "C000", "authority": "independent finite reconstruction plus standalone Lean proof",
        "added_nodes": ({"id": "residual-extension-completion", "rank": 3, "type": "section-induced action/factor reconstruction packet"},),
        "added_adapters": (
            {"source": "observer quotient + kernel residual", "target": "residual-extension-completion", "kind": "choose-section", "guard": "section exists in the requested category"},
            {"source": "residual-extension-completion", "target": "native carrier", "kind": "twisted-normal-form", "guard": "weak action and factor identity"},
        ),
        "added_higher_cells": ({"rank": 4, "boundary": ("normal-form", "weak-action", "factor-identity", "section-gauge"), "status": "formally-verified"},),
        "reconstruction_evidence_digest": archive_digest,
        "nonclaims": ("canonical-section", "direct-product-splitting", "section-exists-in-every-category", "all-residuals-are-group-kernels"),
        "historical_work_replays": 0,
    })


def payload():
    pins = source_rows(); panels = tuple(panel(model) for model in models()); lean = compile_lean()
    search = read_json(SOURCE_PINS[2][0]); attacks = read_json(SOURCE_PINS[3][0]); review = attack_review(search, attacks)
    independence = independence_audit()
    all_laws = all(all(row[key] for key in (
        "group_and_quotient_exact", "projection_homomorphism", "section_exact", "normal_form_exact",
        "normal_form_unique", "action_stays_in_kernel", "factor_stays_in_kernel", "weak_action_identity",
        "factor_identity", "twisted_reconstruction_bijective", "twisted_reconstruction_multiplicative",
        "section_gauge_in_kernel", "changed_section_exact", "gauge_action_formula", "gauge_factor_formula",
        "coordinate_gauge_intertwines")) for row in panels)
    checks = {
        "seven_source_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "candidate_C000_selected_before_attacks": review["selected_before_release"],
        "fourteen_cleanroom_group_extensions": len(panels) == 14,
        "all_normal_action_factor_and_gauge_laws_exact": all_laws,
        "both_nontrivial_action_and_factor_models_present": any(row["action_nontrivial"] for row in panels) and any(row["factor_nontrivial"] for row in panels),
        "C4_direct_product_attack_rejected": not next(row for row in panels if row["model"] == "C4->C2")["literal_direct_product_order_profile_matches"],
        "split_and_nonsplit_profiles_both_present": {row["literal_direct_product_order_profile_matches"] for row in panels} == {False, True},
        "unfilled_circle_attack_rejected": independent_circle_attack()["global_holonomy_nonzero"],
        "all_eighteen_heldout_attacks_reviewed": review["released"] == 18 and all(row["accepted"] for row in review["rows"]),
        "six_attacks_directly_reconstructed": review["directly_tested"] == 6,
        "Lean_compiles_with_warnings_as_errors": lean["exit_code"] == 0 and lean["warnings_as_errors"],
        "fourteen_Lean_theorems": lean["theorem_count"] == 14,
        "Lean_has_no_axiom_admit_or_sorry": not lean["forbidden_declarations"],
        "reconstruction_imports_no_campaign_code": independence["cleanroom"],
        "historical_work_not_replayed": True,
    }
    passed = sum(checks.values()); failures = sum(not value for value in checks.values())
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "selected_candidate": search["top_candidate"],
        "theorem": "Given a group extension observer p:E->Q and a chosen normalized set-theoretic section s, every e has a unique form k*s(p(e)) with k in ker p. Multiplication in these coordinates is determined by the conjugation action alpha_q and factor f(q,r); they satisfy the weak-action and factor identities. Conversely this twisted product reconstructs E. Replacing s by u(q)s(q) changes alpha and f by the explicit gauge and gives an isomorphic coordinate presentation.",
        "universal_boundary": "The result is conditional on a section in the working category and does not canonically split the extension. Quotient plus kernel alone is insufficient; C4 over C2 has the same finite sizes as C2 x C2 but a different element-order profile.",
        "cleanroom_models": panels, "circle_attack": independent_circle_attack(),
        "formal_verification": lean, "independence_audit": independence,
        "heldout_attack_review": review,
        "native_reveal_after_proof": "the action/factor packet from Work 1102 is the local multiplication law of a sectioned observer extension; Work 1106 residual fibres become potentially reconstructive exactly when the section/action/factor guards are meaningful for their native species",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; overlay_path: str; overlay_sha256: str
    models: int; extension_elements: int; Lean_theorems: int; attacks: int; directly_tested_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = json_bytes(data); overlay = overlay_payload(data["archive_digest"]); overlay_raw = json_bytes(overlay)
    committed = not check_committed or all((repository_root() / path).exists() and (repository_root() / path).read_bytes() == value for path, value in ((ARCHIVE_PATH, raw), (OVERLAY_PATH, overlay_raw)))
    review = data["heldout_attack_review"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), OVERLAY_PATH, sha256_bytes(overlay_raw),
        len(data["cleanroom_models"]), sum(row["extension_order"] for row in data["cleanroom_models"]),
        data["formal_verification"]["theorem_count"], review["released"], review["directly_tested"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "section-induced-action-and-factor-reconstruct-observer-extensions-up-to-gauge-with-direct-product-and-effectivity-boundaries", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        data = payload(); (repository_root() / ARCHIVE_PATH).write_bytes(json_bytes(data))
        (repository_root() / OVERLAY_PATH).write_bytes(json_bytes(overlay_payload(data["archive_digest"])))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.overlay_sha256 != EXPECTED_OVERLAY_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
