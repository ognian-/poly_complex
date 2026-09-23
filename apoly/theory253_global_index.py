"""Digest-pinned whole-atlas mechanism discovery surface.

This is a *metadata* index.  Every atlas record, grammar production and typed
coordinate is addressable, but only separately reviewed contracts can be
offered as guarded construction actions.  A matching type name never proves a
map or licenses an unreviewed production for execution.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
from typing import Any

from federated_atlas import canonical, sha_file
from mechanism_discovery import validate_library
from persistent_federated_atlas import PersistentFederatedAtlas


def _semantic_digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def sort_tokens(name: str) -> frozenset[str]:
    """Tokens for *questions* about possible aliases, never type coercions."""
    words = re.findall(r"[A-Z]+(?=[A-Z][a-z]|\b)|[A-Z]?[a-z]+|\d+", name)
    return frozenset(word.lower() for word in words if len(word) > 2)


@dataclass(frozen=True)
class IndexedHandle:
    collection: str
    record_id: str
    source: str
    source_sha256: str
    ordinal: int


def grammar_chain(root: Path, latest: str) -> tuple[list[dict], dict[str, IndexedHandle]]:
    """Read the 144-ish grammar segments once, validating every link and row.

    Earlier recursive reconstruction rehashes all preceding rows at every
    manifest.  The latest semantic digest and every file-link digest suffice
    for a single-pass derived index; canonical sources are not rewritten.
    """
    path = root / latest
    backward = []
    seen = set()
    while True:
        relative = str(path.relative_to(root))
        if relative in seen:
            raise ValueError("grammar manifest cycle")
        seen.add(relative)
        data = json.loads(path.read_bytes())
        backward.append((relative, data))
        if "parent_manifest" not in data:
            break
        parent = root / data["parent_manifest"]
        if sha_file(parent) != data["parent_manifest_sha256"]:
            raise ValueError("grammar parent manifest mismatch")
        path = parent
    chain = list(reversed(backward))
    root_data = chain[0][1]
    base_path = root / root_data["parent"]
    base = json.loads(base_path.read_bytes())
    if _semantic_digest(base) != root_data["parent_digest"]:
        raise ValueError("grammar base semantic mismatch")
    rows = list(base["productions"])
    handles = {}
    base_sha = sha_file(base_path)
    for ordinal, row in enumerate(rows):
        handles[row["id"]] = IndexedHandle("grammar", row["id"], root_data["parent"],
                                            base_sha, ordinal)
    for _, data in chain:
        if len(rows) != data["parent_length"]:
            raise ValueError("grammar parent length mismatch")
        delta_path = root / data["delta_path"]
        delta_sha = sha_file(delta_path)
        if delta_sha != data["delta_sha256"]:
            raise ValueError("grammar delta mismatch")
        count = 0
        for line in delta_path.read_bytes().splitlines():
            item = json.loads(line)
            if item["ordinal"] != len(rows):
                raise ValueError("grammar ordinal mismatch")
            row = item["payload"]
            if row["id"] in handles:
                raise ValueError("duplicate grammar ID")
            handles[row["id"]] = IndexedHandle("grammar", row["id"], data["delta_path"],
                                                delta_sha, len(rows))
            rows.append(row)
            count += 1
        if count != data["delta_length"] or len(rows) != data["target_length"]:
            raise ValueError("grammar segment length mismatch")
    if _semantic_digest(rows) != chain[-1][1]["target_digest"]:
        raise ValueError("grammar target semantic mismatch")
    return rows, handles


def coordinate_chain(root: Path, latest: str) -> tuple[list[dict], dict[str, IndexedHandle]]:
    """Read the append-only typed-coordinate chain with exact segment hashes."""
    latest_path = root / latest
    backward = []
    seen = set()
    path = latest_path
    while True:
        relative = str(path.relative_to(root))
        if relative in seen:
            raise ValueError("coordinate metadata cycle")
        seen.add(relative)
        data = json.loads(path.read_bytes())
        backward.append((relative, data))
        if not data.get("parent_delta"):
            break
        path = root / data["parent_delta"].replace(".jsonl", ".json")
    chain = list(reversed(backward))
    rows, handles = [], {}
    # The first coordinate registry predates explicit parent_delta links.  It
    # consists of a 25-object base and the consecutive Theory196--202 deltas;
    # later manifests point to the Theory202 checkpoint.  Validate and index
    # those sources instead of silently starting at ordinal 171.
    if chain[0][1].get("parent_count", 0):
        base_meta = json.loads((root / "theory196-coordinate-registry.json").read_bytes())
        base_source = base_meta["jsonl"]
        base_path = root / base_source
        base_sha = sha_file(base_path)
        if base_sha != base_meta["jsonl_sha256"]:
            raise ValueError("coordinate base source mismatch")
        base_rows = [json.loads(line) for line in base_path.read_bytes().splitlines()]
        if len(base_rows) != base_meta["count"]:
            raise ValueError("coordinate base count mismatch")
        for row in base_rows:
            handles[row["id"]] = IndexedHandle("coordinate", row["id"], base_source,
                                                base_sha, len(rows))
            rows.append(row)
        first_number = int(Path(chain[0][0]).stem.split("-")[0].removeprefix("theory"))
        legacy = []
        for number in range(196, first_number):
            relative = f"theory{number}-coordinate-delta.json"
            legacy.append((relative, json.loads((root / relative).read_bytes())))
        chain = legacy + chain
    for relative, data in chain:
        segment = data["jsonl"]
        segment_path = root / segment
        segment_sha = sha_file(segment_path)
        if segment_sha != data["jsonl_sha256"]:
            raise ValueError(f"coordinate segment mismatch {relative}")
        if data.get("parent_count", len(rows)) != len(rows):
            raise ValueError("coordinate parent count mismatch")
        new = [json.loads(line) for line in segment_path.read_bytes().splitlines()]
        if len(new) != data.get("new_count", data.get("count")):
            raise ValueError("coordinate segment count mismatch")
        for row in new:
            if row["id"] in handles:
                raise ValueError("duplicate coordinate ID")
            handles[row["id"]] = IndexedHandle("coordinate", row["id"], segment,
                                                segment_sha, len(rows))
            rows.append(row)
        if data.get("target_count", len(rows)) != len(rows):
            raise ValueError("coordinate target count mismatch")
    return rows, handles


class GlobalMechanismIndex:
    """One searchable surface for atlas, grammar and coordinate addresses."""

    def __init__(self, root: Path, *, atlas_manifest: str,
                 grammar_manifest: str, coordinate_meta: str,
                 reviewed_library: str, cache_dir: Path | None = None):
        self.root = Path(root)
        self.atlas = PersistentFederatedAtlas(self.root, atlas_manifest, cache_dir)
        self.grammar, self.grammar_handles = grammar_chain(self.root, grammar_manifest)
        self.coordinates, self.coordinate_handles = coordinate_chain(self.root, coordinate_meta)
        library = json.loads((self.root / reviewed_library).read_text())
        self.contracts = library["contracts"]
        self.contract_audit = validate_library(self.contracts, self.root)
        self.library_source = reviewed_library
        self.library_sha256 = sha_file(self.root / reviewed_library)
        self.grammar_sha256 = sha_file(self.root / grammar_manifest)
        self.coordinate_sha256 = sha_file(self.root / coordinate_meta)
        self.by_input = defaultdict(list)
        self.by_output = defaultdict(list)
        self.by_family = defaultdict(list)
        self.by_coordinate_type = defaultdict(list)
        self.sort_frequency = Counter()
        self.all_sorts = set()
        for row in self.grammar:
            inputs = row.get("input_sorts", ())
            if isinstance(inputs, str):
                inputs = (inputs,)
            for sort in inputs:
                self.by_input[str(sort)].append(row)
            if row.get("output_sort"):
                self.by_output[str(row["output_sort"])].append(row)
            if row.get("family"):
                self.by_family[str(row["family"])].append(row)
            self.all_sorts.update(map(str, inputs))
            if row.get("output_sort"):
                self.all_sorts.add(str(row["output_sort"]))
        for sort in self.all_sorts:
            self.sort_frequency.update(sort_tokens(sort))
        for row in self.coordinates:
            self.by_coordinate_type[str(row.get("coordinate_type", "unspecified"))].append(row)
        self.reviewed_families = {row["family"] for row in self.contracts}
        self.contracts_by_family = defaultdict(list)
        for contract in self.contracts:
            self.contracts_by_family[contract["family"]].append(contract)
        self.indexed_total = sum(self.atlas.counts.values()) + len(self.grammar) + len(self.coordinates)

    def coverage(self) -> dict:
        sql = self.atlas.connection
        untyped = sql.execute(
            "SELECT COUNT(*) FROM records WHERE carrier='unspecified' AND receiver='unspecified'"
        ).fetchone()[0]
        grammar_untyped = sum(not row.get("input_sorts") or not row.get("output_sort")
                              for row in self.grammar)
        return {
            "atlas_collections": self.atlas.counts,
            "grammar_productions": len(self.grammar),
            "typed_coordinates": len(self.coordinates),
            "all_records_discoverable": self.indexed_total,
            "atlas_carrier_and_receiver_missing": untyped,
            "grammar_port_debt": grammar_untyped,
            "reviewed_contracts": len(self.contracts),
            "reviewed_families": len(self.reviewed_families),
            "automatically_executable_records": 0,
            "payloads_copied_from_atlas": 0,
            "pins": {"atlas_manifest_sha256": self.atlas.root_digest,
                     "grammar_manifest_sha256": self.grammar_sha256,
                     "coordinate_meta_sha256": self.coordinate_sha256,
                     "reviewed_library_sha256": self.library_sha256},
            "authority": "global metadata visibility; reviewed contracts and exact probes required",
        }

    def handle(self, record_id: str):
        if record_id in self.grammar_handles:
            return self.grammar_handles[record_id]
        if record_id in self.coordinate_handles:
            return self.coordinate_handles[record_id]
        return self.atlas.handle(record_id)

    def load(self, handle):
        if not isinstance(handle, IndexedHandle):
            return self.atlas.load(handle)
        if sha_file(self.root / handle.source) != handle.source_sha256:
            raise ValueError("stale auxiliary source")
        if handle.collection == "grammar":
            row = self.grammar[handle.ordinal]
        elif handle.collection == "coordinate":
            row = self.coordinates[handle.ordinal]
        else:
            raise ValueError("unknown auxiliary collection")
        if row["id"] != handle.record_id:
            raise ValueError("auxiliary record address mismatch")
        return row

    def retrieve(self, *, source_sort: str, target_sort: str,
                 limit: int = 12) -> dict:
        """No channel IDs are required; untyped records never wildcard-match."""
        if limit < 1 or not source_sort or not target_sort:
            raise ValueError("explicit source/target sorts and positive cap required")
        direct = [row for row in self.by_input[source_sort]
                  if row.get("output_sort") == target_sort]
        forward = self.by_input[source_sort]
        backward = self.by_output[target_sort]
        mid_forward = {row.get("output_sort") for row in forward if row.get("output_sort")}
        mid_backward = {sort for row in backward for sort in row.get("input_sorts", ())}
        mids = sorted(mid_forward & mid_backward)
        grammar_hits = direct + [row for row in forward if row.get("output_sort") in mids]
        grammar_hits += [row for row in backward if any(sort in mids for sort in row.get("input_sorts", ()))]
        seen, unique = set(), []
        for row in grammar_hits:
            if row["id"] not in seen:
                seen.add(row["id"])
                unique.append(row)
        # Atlas metadata is searched globally, not through preselected IDs.
        # Exact fields and exact feature tokens are used; broad guard prose is
        # deliberately excluded from ranking because it caused Theory252's
        # Hodge-for-graph false positive.
        sql = self.atlas.connection
        atlas_ids = set(self.atlas.by_feature(source_sort)) | set(self.atlas.by_feature(target_sort))
        for sort in (source_sort, target_sort):
            atlas_ids.update(row[0] for row in sql.execute(
                "SELECT id FROM records WHERE carrier=? OR receiver=? OR name=?", (sort, sort, sort)))
        coordinate_hits = [row for row in self.coordinates if
                           row.get("coordinate_type") in (source_sort, target_sort) or
                           row.get("observer") in (source_sort, target_sort)]
        def alias_questions(requested: str) -> list[dict]:
            target_tokens = sort_tokens(requested)
            rows = []
            for sort in self.all_sorts - {requested}:
                common = target_tokens & sort_tokens(sort)
                if not common:
                    continue
                # Rare shared mechanism words beat generic packet/finite.
                score = sum(1 / max(1, self.sort_frequency[token]) for token in common)
                rows.append((score, len(common), sort, sorted(common)))
            rows.sort(key=lambda x: (-x[0], -x[1], x[2]))
            return [{"requested": requested, "candidate_sort": sort,
                     "shared_tokens": words, "type_debt": "prove or reject typed alias/adapter"}
                    for _, _, sort, words in rows[:limit]]
        selected = unique[:limit]
        return {
            "source_sort": source_sort, "target_sort": target_sort,
            "grammar_hits": [{"id": row["id"], "family": row.get("family"),
                              "input_sorts": row.get("input_sorts", []),
                              "output_sort": row.get("output_sort"),
                              "capability": row.get("capability", "unreviewed"),
                              "reviewed_family": row.get("family") in self.reviewed_families,
                              "source": self.grammar_handles[row["id"]].source}
                             for row in selected],
            "intermediate_sorts": mids[:limit],
            "atlas_exact_metadata_ids": sorted(atlas_ids)[:limit],
            "coordinate_ids": [row["id"] for row in coordinate_hits[:limit]],
            "type_alias_questions": {"source": alias_questions(source_sort),
                                     "target": alias_questions(target_sort)},
            "funnel": {"all_indexed": self.indexed_total,
                       "grammar_direct": len(direct),
                       "grammar_two_hop_intermediates": len(mids),
                       "grammar_typed_before_cap": len(unique),
                       "atlas_exact_metadata_before_cap": len(atlas_ids),
                       "coordinate_exact_before_cap": len(coordinate_hits),
                       "grammar_lost_to_cap": max(0, len(unique) - limit),
                       "atlas_lost_to_cap": max(0, len(atlas_ids) - limit),
                       "coordinate_lost_to_cap": max(0, len(coordinate_hits) - limit),
                       "semantic_payloads_hydrated": 0},
            "authority": "retrieval-only; no grammar production executed or map inferred",
            "automatic_promotions": 0,
        }

    def reviewed_operations(self) -> list[dict]:
        """Stable bindings between reviewed actions and indexed productions.

        Most productions here construct a research question, not a map.  The
        contract's checked-instance capability is still scoped to its named
        finite checker and supplied typed state.
        """
        rows = []
        for contract in self.contracts:
            for production in self.by_family[contract["family"]]:
                rows.append({
                    "operation_id": f"{contract['id']}@{production['id']}",
                    "contract_id": contract["id"],
                    "production_id": production["id"],
                    "family": contract["family"],
                    "capability": contract["capability"],
                    "input_sorts": production.get("input_sorts", []),
                    "output_sort": production.get("output_sort"),
                    "move": contract["move"],
                    "source_anchor": contract["source"],
                    "grammar_source": self.grammar_handles[production["id"]].source,
                    "required_guards": contract["required_guards"],
                    "cheapest_test": contract["cheapest_test"],
                    "authority": "reviewed constructor action; target remains proposal-only",
                })
        return sorted(rows, key=lambda x: x["operation_id"])

    def bidirectional_questions(self, *, source_sort: str, target_sort: str,
                                limit: int = 8, alias_budget: int = 2) -> dict:
        """Meet forward offers and backward demands in at most two productions.

        Unlike a theorem search, this records every unprovided input and any
        sort-alias debt.  A changed receiver creates an explicit comparison
        obligation; no alias is silently coerced.
        """
        if not source_sort or not target_sort or limit < 1 or alias_budget < 0:
            raise ValueError("invalid typed question or budget")
        source_aliases = self._alias_sorts(source_sort, alias_budget)
        target_aliases = self._alias_sorts(target_sort, alias_budget)
        sources = [source_sort] + source_aliases
        targets = [target_sort] + target_aliases
        cards = {}

        def add(path: list[dict], source_used: str, target_used: str, middle: str | None):
            ids = [row["id"] for row in path]
            missing = []
            # A two-hop intermediate is available only *after* its first
            # producer has received every input.  Preloading `middle` here
            # would hide a circular first-step demand such as
            # Response + BoundaryInclusion -> Response.
            known = {source_used}
            for row in path:
                missing.extend(str(sort) for sort in row.get("input_sorts", ())
                               if sort not in known)
                if row.get("output_sort"):
                    known.add(str(row["output_sort"]))
            family_ids = sorted({contract["id"] for row in path
                                 for contract in self.contracts_by_family.get(row.get("family"), ())})
            alias_debt = []
            if source_used != source_sort:
                alias_debt.append(f"source:{source_sort}->{source_used}")
            if target_used != target_sort:
                alias_debt.append(f"target:{target_used}->{target_sort}")
            key = tuple(ids), source_used, target_used
            cards[key] = {
                "id": _semantic_digest(key)[:24], "production_path": ids,
                "families": [row.get("family", row["id"]) for row in path],
                "source_sort": source_sort, "target_sort": target_sort,
                "intermediate_sort": middle,
                "missing_input_sorts": sorted(set(missing)),
                "type_alias_debt": alias_debt,
                "comparison_obligation": (
                    "prove source/target alias on the same carrier and coefficient"
                    if alias_debt else "check all produced intermediate and native-realization maps"
                ),
                "reviewed_contract_ids": family_ids,
                "guard_debt": sorted({str(g) for row in path for g in row.get("guards", ())}),
                "source_addresses": [self.grammar_handles[row["id"]].source for row in path],
                "authority": "proposal-only; unreviewed steps are not executable",
            }

        for target_used in targets:
            for last in self.by_output[target_used]:
                inputs = list(map(str, last.get("input_sorts", ())))
                for source_used in sources:
                    if source_used in inputs:
                        add([last], source_used, target_used, None)
                    for middle in inputs:
                        # Last must have an actual earlier typed producer;
                        # merely mentioning an input is not a path.
                        if middle == source_used:
                            continue
                        for first in self.by_output[middle]:
                            if source_used in first.get("input_sorts", ()):
                                add([first, last], source_used, target_used, middle)
        ordered = sorted(cards.values(), key=lambda row: (
            len(row["type_alias_debt"]), len(row["missing_input_sorts"]),
            -len(row["reviewed_contract_ids"]), len(row["production_path"]),
            row["production_path"], row["id"]))
        return {
            "source_sort": source_sort, "target_sort": target_sort,
            "source_aliases_considered": source_aliases,
            "target_aliases_considered": target_aliases,
            "cards": ordered[:limit],
            "funnel": {"all_indexed": self.indexed_total,
                       "typed_paths_before_cap": len(ordered),
                       "lost_to_cap": max(0, len(ordered)-limit),
                       "reviewed_family_paths": sum(bool(x["reviewed_contract_ids"]) for x in ordered),
                       "alias_debt_paths": sum(bool(x["type_alias_debt"]) for x in ordered),
                       "unreviewed_only_paths": sum(not x["reviewed_contract_ids"] for x in ordered)},
            "automatic_promotions": 0,
            "authority": "guarded bidirectional questions, not certified maps",
        }

    def _alias_sorts(self, requested: str, budget: int) -> list[str]:
        if budget == 0:
            return []
        tokens = sort_tokens(requested)
        rows = []
        for sort in self.all_sorts - {requested}:
            common = tokens & sort_tokens(sort)
            if common:
                score = sum(1 / max(1, self.sort_frequency[token]) for token in common)
                rows.append((score, len(common), sort))
        rows.sort(key=lambda x: (-x[0], -x[1], x[2]))
        return [row[2] for row in rows[:budget]]
