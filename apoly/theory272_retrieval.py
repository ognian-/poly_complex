"""Pinned source-reading extension and same-result aliases, never bindings.

The library is a frozen overlay on the unchanged 63-card Theory271 library.
All construction functions return data; the CLI prints JSON and writes no files.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

from theory257_adjudication import ROOT, file_sha
from theory267_retrieval import DeterministicTextIndex
from theory269_retrieval import digest, source_payload
from theory271_retrieval import LIBRARY as PARENT_LIBRARY

LIBRARY = "theory272-reading-library-v1.json"
POLARITIES = {None, "supplied-witness", "condition", "separator", "missing-witness"}
EMPTY_READING_SCOPES = {"equivariant-building-overlap", "native-kahler-response"}

# Each paragraph was manually read before this declaration; aliases are not transports.
ADDITIONS = [
    ("deck", "higher-chow-localization", "separator", "deck-fixed-weighted-boundary", "theory271-hodge.md",
     "Actual deck action fixes the unsigned boundary on the intermediate weighted receiver, so its odd boundary is zero there. Keep toric quotient repairs and endpoint strata; no surface multiplicities enumerated."),
    ("support", "higher-chow-localization", "supplied-witness", "repair-locus-support-image", "theory271-hodge.md",
     "The same nonzero resolved octic boundary lies in the inclusion image of the endpoint and toric-repair support. Eight endpoints and32 quotient sections are centers, not a surface representative, multiplicity list, or independent-cycle count."),
    ("quotient", "higher-chow-localization", "condition", "global-odd-support-quotient", "theory271-corpus-review.md",
     "Actual supported Chow image is C0(E)/(C0(E) intersect im d), retaining relations through all central components. A global residue detects the named boundary; no enumerated local representative or motivic total cocycle follows."),
    ("solid", "solid-module-comparison", "supplied-witness", "fixed-BE-all-solid-exchange", "theory271-solid-all-object.md",
     "Fixed B=Z[t,(1+t)^-1], E=Rlim iota(B/t^n): all small native solid products and all actual countable outer towers exchange with E tensor. Uniform compact depth<=2 plus independent AB6; O=0. Completion defect D can remain nonzero; no Gamma conservativity or perfectoid realization."),
    ("cells", "solid-module-comparison", "condition", "convergent-cell-alternate-route", "theory271-solid.md",
     "Retained alternate proof: uniformly lower-escaping cells before and after tensor give convergent product exchange; finite partial-product projection towers realize product defects. Historical nonzero fixed-receiver O frontier is closed by the later all-object theorem, not reopened by growing displayed depth."),
    ("AC", "ordinary-AC-ordered-relators", "separator", "signed-target-cost-obstruction", "theory271-ac.md",
     "Of64 signed row/generator transformations, eight fix the exact ordered target and only identity/unsigned swap preserve the fourteen native edges. Six signs turn one atom into a minimal two-atom repair; arbitrary cost-inflating path macros remain a different question."),
    ("mellin", "mellin-residue-contour", "condition", "triple-gamma-branch-boundary", "theory271-mellin.md",
     "Gamma(s)^3 Gamma(a-s),1<Re a<2: normalized upward contours exist on |Im L|<2pi. At Im L=+/-2pi left contour is absolutely convergent and right ordinary integral diverges. Parameter a derivatives retain log growth; arbitrary logarithm derivatives and Abel regularization need new guards."),
    ("formal", "additive-exact-support", "condition", "formal-exact-support-detector", "theory271-lean.md",
     "Six Lean additive-group kernels transport two-action fixedness, exact support lifts and detector guards under supplied homomorphisms and exactness. They do not construct Chow groups, native categorical Kahler responses, AB6, or analytic contour convergence."),
    ("reading", "source-proposal-search", "condition", "reading-portfolio-authority", "theory271-search.md",
     "Pinned reviewed reading families preserve cross-receiver surprises and unknown audits, but source cards are not native bindings. Curated coverage and lexical retrieval retain misses; alias/source review is needed before deduplicating result families."),
    ("corpus", "weakly-special-square-complex", "condition", "map-labelled-deck-quotient", "theory271-corpus-2026.md",
     "Weakly special square-complex deck quotients retain compatible elevations, map labels and stabilizers. Same image can hide different product-base groups. This combinatorial intersection complex is not intersection cohomology, building descent, or Chow geometry; an actual receiver adapter remains missing."),
    ("policy", "trajectory-policy", "missing-witness", "whole-lineage-learning-readiness", "theory271-policy.md",
     "Canonical mechanism trajectories retain failed shortcuts and alternate proofs; repeated receipts are not independent samples. Temporal and whole-lineage holdouts are missing, so learned ranking/training readiness stays closed; no automatic theorem promotion."),
    ("halo", "solid-module-comparison", "missing-witness", "fixed-exchange-versus-native-realization", "theory271-conditioned-halo.md",
     "Fixed-B/E TensorLimitExchange is discharged for arbitrary countable solid towers. Persistent completion defect and transport to the specified perfectoid tower/site with effective descent remain open. No new outer-defect search in unchanged hypotheses; Kahler and discrete-Lie native inputs remain unsupplied."),
]

WORK_ALIASES = {
    "deck": [(38862, "actual deck action on the reciprocal graph")],
    "support": [(38864, "smaller endpoint and toric-repair support")],
    "quotient": [(38865, "global residue and inclusion quotient")],
    "solid": [(38869, "uniform depth-two compact presentation"), (38870, "independent-index AB6 exchange")],
    "cells": [(38867, "convergent cellular route"), (38868, "projection-tower route")],
    "AC": [(38873, "signed target stabilizer classification"), (38874, "minimal paid repair")],
    "mellin": [(38877, "complex sector and failed right boundary")],
    "formal": [(38878, "general exact-support Lean kernel")],
    "reading": [(38880, "reading contracts and guarded surprises")],
    "corpus": [(38884, "map-labelled combinatorial receiver correction")],
    "policy": [(38885, "canonical trajectories and readiness")],
    "halo": [(38886, "scoped exchange and realization debt")],
}


def validate_request(question, scope, limit, polarity, scopes):
    if type(question) is not str or not question.strip():
        raise ValueError("nonempty reading question required")
    if type(limit) is not int or not 1 <= limit <= 16:
        raise ValueError("literal bounded review limit required")
    if polarity not in POLARITIES:
        raise ValueError("unknown reading polarity")
    if scope not in scopes:
        raise ValueError("unknown reviewed reading scope")


def checked_path(path):
    if type(path) is not str or not path:
        raise ValueError("repository path string required")
    local = Path(path)
    actual = (ROOT / local).resolve()
    if local.is_absolute() or not actual.is_relative_to(ROOT.resolve()) or not actual.is_file():
        raise ValueError("source must be an existing repository file")
    return actual


def reference(path, record_id=None):
    raw = checked_path(path).read_bytes()
    ref = {"path": path, "sha256": hashlib.sha256(raw).hexdigest()}
    if record_id is not None:
        hits = [(n + 1, json.loads(line)["payload"]) for n, line in enumerate(raw.splitlines())
                if json.loads(line)["payload"].get("id") == record_id]
        if len(hits) != 1:
            raise ValueError("record must resolve uniquely: " + record_id)
        line, payload = hits[0]
        ref.update(line=line, json_pointer="/payload", record_id=record_id)
    else:
        payload = json.loads(raw)
    return ref, digest(payload)


def passage(path):
    raw = checked_path(path).read_bytes()
    return {"path": path, "sha256": hashlib.sha256(raw).hexdigest(),
            "start_line": 1, "end_line": len(raw.splitlines()),
            "passage_sha256": hashlib.sha256(raw).hexdigest(), "whole_file_manually_read": True}


def build_library():
    cards, aliases = [], []
    for slug, scope, polarity, family, path, note in ADDITIONS:
        rid = "t271-" + slug
        src, payload_sha = reference("atlas-deltas/theory271/atlas/nodes.jsonl", rid)
        cards.append({"id": rid, "receiver_scopes": [scope], "polarities": [polarity],
                      "family": family, "text": note, "source": src,
                      "source_payload_sha256": payload_sha,
                      "additional_source": {"path": path, "sha256": file_sha(ROOT / path)},
                      "extra_passages": [passage(path)],
                      "retained_debt": "reading source only; native objects, maps and all receiver guards remain separate inputs",
                      "executable": False, "automatic_promotions": 0})
        route = "T271-ROUTE-" + slug
        ref, sha = reference("atlas-deltas/theory271/atlas/proof_routes.jsonl", route)
        aliases.append({"id": route, "canonical_id": rid, "source": ref,
                        "source_payload_sha256": sha, "claim_subset": "same full argument and retained alternate paths",
                        "kind": "proof-route", "claim_evidence": {"path": path, "sha256": file_sha(ROOT / path)}})
        for number, claim in WORK_ALIASES[slug]:
            ref, sha = reference(f"evidence/Theory271-work-{number}-v1.json")
            aliases.append({"id": f"work-{number}", "canonical_id": rid, "source": ref,
                            "source_payload_sha256": sha, "claim_subset": claim, "kind": "work-recovery-address",
                            "claim_evidence": {"path": path, "sha256": file_sha(ROOT / path)},
                            "additional_source": {"path": f"work-{number}.md", "sha256": file_sha(ROOT / f"work-{number}.md")}})
    coords = json.loads((ROOT / "theory271-coordinate-delta.json").read_text())["records"]
    for cid, canonical_id, claim in [
        ("coord-t271-solid", "t271-solid", "uniform compact envelope depth upper bound2, not minimality or the whole exchange proof"),
        ("coord-t271-AC", "t271-AC", "64 natural transformations,8 target-fixed,2 native-edge-preserving,6 excluded signed"),
        ("coord-t271-support", "t271-support", "16 lines,8 endpoints,32 quotient sections: centers, not surface coefficients"),
    ]:
        n = next(i for i, c in enumerate(coords) if c["id"] == cid)
        record = coords[n]
        ref = {"path": "theory271-coordinate-delta.jsonl", "sha256": file_sha(ROOT / "theory271-coordinate-delta.jsonl"),
               "line": n + 1, "record_id": cid}
        aliases.append({"id": cid, "canonical_id": canonical_id, "source": ref,
                        "source_payload_sha256": digest(record), "claim_subset": claim, "kind": "typed-coordinate-subclaim",
                        "claim_evidence": record["provenance"]["argument"]})
    return {
        "schema": "Theory272ReadingLibraryOverlay-v1", "automatic_promotions": 0,
        "parent": {"path": PARENT_LIBRARY, "sha256": file_sha(ROOT / PARENT_LIBRARY), "cards": 63},
        "cards": cards, "aliases": aliases, "merged_card_count": 75,
        "empty_reading_scopes": sorted(EMPTY_READING_SCOPES),
        "scope_labels_are_types": False, "aliases_are_transports": False,
        "alias_policy": "reading-family dedup only; claim_subset preserves narrower coordinates/work addresses; no equality of objects or proofs",
        "exposure": "six independent questions known during curation; no new experiment results yet; not a blind holdout",
        "current_scoped_obligations": [{
            "reading_scope": "solid-module-comparison",
            "fixed_receiver": "B=Z[t,(1+t)^-1],E=Rlim iota(B/t^n), native solid tensors and products",
            "closed": "all small solid product exchange and all actual countable outer tower exchange; O=0",
            "open": "completion defect/native detection; specified perfectoid realization, effective descent and ComparisonNerve",
            "historical_alternate_proofs_preserved": True,
            "evidence": [passage("theory271-solid-all-object.md"), passage("theory271-conditioned-halo.md")],
        }],
    }


class ReceiverPortfolio:
    def __init__(self, library=LIBRARY):
        packet = json.loads(checked_path(library).read_text())
        if packet.get("automatic_promotions") != 0 or packet.get("aliases_are_transports") is not False:
            raise ValueError("unsafe library boundary")
        parent = packet["parent"]
        if file_sha(checked_path(parent["path"])) != parent["sha256"]:
            raise ValueError("changed parent reading library")
        old = json.loads(checked_path(parent["path"]).read_text())["cards"]
        if len(old) != parent["cards"]:
            raise ValueError("parent cardinality changed")
        self.packet = packet
        self.cards, self.aliases, self.pins = {}, {}, {library: file_sha(checked_path(library)), parent["path"]: parent["sha256"]}
        cache = {}
        for card in old + packet["cards"]:
            if card["executable"] is not False or card["automatic_promotions"] != 0 or card["id"] in self.cards:
                raise ValueError("unsafe or duplicate reading card")
            self._check_record(card, cache)
            self.cards[card["id"]] = deepcopy(card)
        if len(self.cards) != packet["merged_card_count"]:
            raise ValueError("merged cardinality changed")
        for alias in packet["aliases"]:
            aid, cid = alias["id"], alias["canonical_id"]
            if aid in self.cards or aid in self.aliases or cid not in self.cards or not alias.get("claim_subset"):
                raise ValueError("invalid same-result alias")
            self._check_record(alias, cache)
            evidence = alias["claim_evidence"]
            self._check_ref(evidence)
            if evidence != self.cards[cid]["additional_source"]:
                raise ValueError("alias claim evidence differs from canonical source")
            payload = source_payload(alias["source"], cache)
            attached = payload.get("evidence") or payload.get("source") or payload.get("provenance", {}).get("argument")
            if attached != evidence:
                raise ValueError("alias payload does not point to the reviewed claim")
            self.aliases[aid] = deepcopy(alias)
        for obligation in packet["current_scoped_obligations"]:
            for p in obligation["evidence"]:
                self._check_passage(p)
        self.scopes = {s for c in self.cards.values() for s in c["receiver_scopes"]} | set(packet["empty_reading_scopes"])
        self.index = DeterministicTextIndex(list(self.cards.values()), concepts=True)

    def _check_ref(self, ref):
        actual = checked_path(ref["path"])
        if file_sha(actual) != ref["sha256"]:
            raise ValueError("changed reading source: " + ref["path"])
        if ref["path"] in self.pins and self.pins[ref["path"]] != ref["sha256"]:
            raise ValueError("conflicting reading source pin")
        self.pins[ref["path"]] = ref["sha256"]

    def _check_passage(self, p):
        self._check_ref(p)
        raw = checked_path(p["path"]).read_bytes().splitlines(keepends=True)
        a, b = p["start_line"], p["end_line"]
        if type(a) is not int or type(b) is not int or not 1 <= a <= b <= len(raw):
            raise ValueError("invalid passage bounds")
        if hashlib.sha256(b"".join(raw[a - 1:b])).hexdigest() != p["passage_sha256"]:
            raise ValueError("changed reviewed passage")

    def _check_record(self, record, cache):
        self._check_ref(record["source"])
        if digest(source_payload(record["source"], cache)) != record["source_payload_sha256"]:
            raise ValueError("changed reading payload")
        if record.get("additional_source"):
            self._check_ref(record["additional_source"])
        for p in record.get("extra_passages", []):
            self._check_passage(p)

    def verify(self):
        for path, expected in self.pins.items():
            if file_sha(checked_path(path)) != expected:
                raise ValueError("reading source changed since construction: " + path)

    def select(self, question, scope, pool, limit=8, polarity=None):
        validate_request(question, scope, limit, polarity, self.scopes)
        self.verify()
        if len(pool) > 128 or len({r["id"] for r in pool}) != len(pool):
            raise ValueError("shared global pool must have at most128 distinct records")
        ranked = self.index.search(question, 64)["portfolio"]
        seen = {r["id"] for r in ranked}
        matched_aliases = {}
        for raw in pool:
            rid = raw["id"]
            cid = self.aliases[rid]["canonical_id"] if rid in self.aliases else rid
            if rid in self.aliases:
                # Global metadata carries a file-level reference; reviewed-role
                # rows may also carry the exact line/pointer. Both must match
                # every field they actually supply in the pinned alias address.
                supplied = raw.get("source", {})
                expected = self.aliases[rid]["source"]
                if not supplied or any(expected.get(k) != v for k, v in supplied.items()):
                    raise ValueError("global alias source address changed")
                matched_aliases.setdefault(cid, []).append(deepcopy(self.aliases[rid]))
            if cid in self.cards and cid not in seen:
                ranked.append(self.cards[cid]); seen.add(cid)
        selected, families, used = [], set(), set()
        main_cap = max(1, limit - 2)

        def add(card, channel):
            item = {**deepcopy(card), "channel": channel, "instance_supplied": False,
                    "matched_aliases": matched_aliases.get(card["id"], [])}
            if channel == "cross-receiver-surprise":
                item["transfer_debt"] = "supply an actual receiver adapter; family aliases do not supply one"
            selected.append(item); used.add(card["id"]); families.add(card["family"])

        for c in sorted(ranked, key=lambda r: polarity is not None and polarity not in r["polarities"]):
            if len(selected) >= main_cap:
                break
            if scope not in c["receiver_scopes"] or c["family"] in families:
                continue
            add(c, "same-scope-source" if polarity is None or polarity in c["polarities"] else "polarity-debt")
        if len(selected) < limit:
            for c in ranked:
                if c["id"] not in used and c["family"] not in families and c["receiver_scopes"] and scope not in c["receiver_scopes"]:
                    add(c, "cross-receiver-surprise"); break
        if len(selected) < limit:
            for r in pool:
                if r["id"] not in self.cards and r["id"] not in self.aliases:
                    selected.append({**deepcopy(r), "channel": "unknown-source-review", "receiver_scopes": [],
                                     "polarities": ["unknown"], "family": None, "instance_supplied": False,
                                     "executable": False, "automatic_promotions": 0,
                                     "retained_debt": "unreviewed meaning is not incompatibility; unmapped duplicates may remain"})
                    break
        result = {"schema": "Theory272ReceiverPortfolio-v1", "question": question, "reading_scope": scope,
                  "requested_polarity": polarity, "portfolio": selected,
                  "selection_trace": [{"id": c["id"], "channel": c["channel"], "family": c["family"]} for c in selected],
                  "review_cap": limit, "unused_slots": limit - len(selected), "library_cards": len(self.cards),
                  "reviewed_aliases": len(self.aliases), "scope_labels_are_types": False, "aliases_are_transports": False,
                  "bindings_verified": 0, "automatic_promotions": 0, "no_path_claim": False,
                  "same_scope_library_cards": sum(scope in c["receiver_scopes"] for c in self.cards.values()),
                  "current_scoped_obligations": [deepcopy(o) for o in self.packet["current_scoped_obligations"] if o["reading_scope"] == scope],
                  "cross_receiver_and_unknown_slots_reserved": limit >= 3,
                  "source_contract_pins": dict(self.pins),
                  "authority": "guarded reading proposals only; no native inputs supplied or checked"}
        result["selected_source_pins"] = validate_selected_sources(result)
        result["selected_sources_checked_at_issuance"] = True
        return result


def validate_selected_sources(result):
    """Current-file validation includes the unknown audit channel."""
    pins = {}
    for card in result["portfolio"]:
        if not isinstance(card.get("source"), dict):
            raise ValueError("selected card requires its literal source")
        refs = [card["source"], card.get("additional_source")]
        refs += card.get("extra_passages", [])
        for alias in card.get("matched_aliases", []):
            refs += [alias["source"], alias.get("additional_source"), alias["claim_evidence"]]
        for ref in refs:
            if ref is None:
                continue
            path, expected = ref["path"], ref["sha256"]
            if file_sha(checked_path(path)) != expected or (path in pins and pins[path] != expected):
                raise ValueError("selected source digest changed or conflicts: " + path)
            pins[path] = expected
    return pins


def shared_global_pool(source, question):
    """One existing metadata/role index pair, searched once per question."""
    if type(question) is not str or not question.strip():
        raise ValueError("nonempty reading question required")
    a = source.metadata.search(question, 64)["portfolio"]
    b = source.reviewed.search(question, 64)["portfolio"]
    seen, pool = set(), []
    for pair in zip(a, b):
        for row in pair:
            if row["id"] not in seen:
                pool.append(row); seen.add(row["id"])
    for row in a + b:
        if row["id"] not in seen:
            pool.append(row); seen.add(row["id"])
    return pool, {"metadata": len(a), "reviewed_roles": len(b), "distinct_pool": len(pool)}


if __name__ == "__main__":
    print(json.dumps(build_library(), indent=2, sort_keys=True))
