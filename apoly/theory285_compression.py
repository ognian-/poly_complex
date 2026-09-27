"""Opt-in, lossless, guarded dictionary costs and a frozen reading-card pilot.

No source-to-native casts, theorem admission, production search changes or ML.
Literal reading-summary compression is not proof compression. Supplied typed
traces are supported, but their guards must already be verified externally.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

from theory275_search_matched import ordered_matching

ROOT = Path(__file__).resolve().parents[1]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def file_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def tokens(text):
    # Whitespace itself is retained: expansion reproduces the original string.
    return tuple(re.findall(r"\s+|[^\s]+", text))


def word_counts(text):
    return Counter(re.findall(r"[a-z0-9]+", text.lower()))


@dataclass(frozen=True)
class Trace:
    id: str
    family: str
    body: tuple[str, ...]
    context: tuple[tuple[str, str], ...]
    guards_verified: bool = True


@dataclass(frozen=True)
class Macro:
    id: str
    body: tuple[str, ...]
    context: tuple[tuple[str, str], ...]

    @property
    def definition_cost(self):
        # One definition tag, full primitive body, and each bound guard field.
        return 1 + len(self.body) + len(self.context)


def guard_ok(trace, macro):
    return (trace.guards_verified and trace.context == macro.context
            and bool(trace.context)
            and all(value and value not in {"unknown", "?"} for _, value in trace.context))


def dedup_families(traces):
    """Aliases have no extra weight; conflicting same-family padding is refused.

    This conservative API requires callers to preserve genuinely different
    proof routes separately, not falsely declare one an alias of another.
    """
    chosen = {}
    for trace in sorted(traces, key=lambda t: t.id):
        prior = chosen.get(trace.family)
        if prior and (prior.body, prior.context, prior.guards_verified) != (
                trace.body, trace.context, trace.guards_verified):
            raise ValueError("conflicting family representative: " + trace.family)
        chosen.setdefault(trace.family, trace)
    return tuple(chosen.values())


def encode(trace, dictionary):
    """Exact shortest parsing for a fixed finite dictionary, order preserved."""
    by_id = {macro.id: macro for macro in dictionary}
    if len(by_id) != len(dictionary):
        raise ValueError("duplicate macro id")
    n = len(trace.body)
    best = [None] * (n + 1)
    best[n] = (0, ())
    for i in range(n - 1, -1, -1):
        cost, tail = best[i + 1]
        options = [(1 + cost, (("atom", trace.body[i]),) + tail)]
        for macro in dictionary:
            width = len(macro.body)
            if not width:
                raise ValueError("empty macro")
            if guard_ok(trace, macro) and trace.body[i:i + width] == macro.body:
                cost, tail = best[i + width]
                options.append((1 + cost, (("macro", macro.id),) + tail))
        best[i] = min(options)
    return best[0]


def expand(encoded, dictionary, trace):
    by_id = {macro.id: macro for macro in dictionary}
    if len(by_id) != len(dictionary):
        raise ValueError("duplicate macro id")
    result = []
    for kind, value in encoded:
        if kind == "atom":
            result.append(value)
        elif kind == "macro":
            if value not in by_id or not guard_ok(trace, by_id[value]):
                raise ValueError("unknown macro or changed guarded binding")
            result.extend(by_id[value].body)
        else:
            raise ValueError("unknown encoding tag")
    return tuple(result)


def description_length(traces, dictionary):
    rows = dedup_families(traces)
    payload = sum(encode(trace, dictionary)[0] for trace in rows)
    definitions = sum(macro.definition_cost for macro in dictionary)
    return {"payload": payload, "definitions_and_guards": definitions,
            "total": payload + definitions, "effective_families": len(rows)}


def marginal_gain(traces, dictionary, candidate):
    if any(candidate.id == macro.id for macro in dictionary):
        raise ValueError("candidate is already defined")
    return (description_length(traces, dictionary)["total"]
            - description_length(traces, (*dictionary, candidate))["total"])


def candidates(traces, min_length=2, max_length=8, min_families=2):
    support = defaultdict(set)
    for trace in dedup_families(traces):
        if not trace.guards_verified:
            continue
        for size in range(min_length, max_length + 1):
            for start in range(len(trace.body) - size + 1):
                body = trace.body[start:start + size]
                # Whitespace-only definitions are padding, not an operation.
                if not any(token.strip() for token in body):
                    continue
                support[(trace.context, body)].add(trace.family)
    out = []
    for (context, body), families in sorted(support.items()):
        macro = Macro("m-" + digest([context, body])[:20], body, context)
        if len(families) >= min_families and all(
                value and value not in {"unknown", "?"} for _, value in context):
            out.append(macro)
    return out


def learn_dictionary(traces, cap=8):
    """Greedy net marginal admission, not claimed globally optimal or submodular."""
    dictionary, events = [], []
    pool = candidates(traces)
    while pool and len(dictionary) < cap:
        ranked = sorted(((-marginal_gain(traces, dictionary, macro), macro.id, macro)
                         for macro in pool), key=lambda row: row[:2])
        neg_gain, _, winner = ranked[0]
        if neg_gain >= 0:
            break
        events.append({"macro": winner.id, "net_gain": -neg_gain,
                       "definition_cost": winner.definition_cost})
        dictionary.append(winner)
        pool = [macro for macro in pool if macro.id != winner.id]
    for trace in traces:
        _, encoded = encode(trace, dictionary)
        if expand(encoded, dictionary, trace) != trace.body:
            raise AssertionError("lossless expansion failed")
    return dictionary, events


def dag_metrics(graph, roots):
    """Count occurrence-tree expansion separately from shared DAG storage."""
    active, seen = set(), set()

    @lru_cache(None)
    def visit(node):
        if node in active:
            raise ValueError("cyclic expansion")
        if node not in graph:
            raise ValueError("missing expansion")
        active.add(node)
        seen.add(node)
        children = graph[node]
        values = [visit(child) for child in children]
        active.remove(node)
        return ((sum(size for size, _ in values), 1 + max(depth for _, depth in values))
                if values else (1, 0))

    values = [visit(root) for root in roots]
    return {"expanded_primitive_occurrences": sum(size for size, _ in values),
            "max_depth": max((depth for _, depth in values), default=0),
            "shared_dag_nodes": len(seen),
            "shared_dag_ordered_edges": sum(len(graph[node]) for node in seen)}


def power_macro_example(j):
    if type(j) is not int or j < 1:
        raise ValueError("positive integer exponent required")
    graph = {"a0": [], "b0": []}
    for k in range(1, j + 1):
        graph[f"a{k}"] = [f"a{k-1}", f"a{k-1}"]
        graph[f"b{k}"] = [f"b{k-1}", f"b{k-1}"]
    return {"j": j, "macro_count_per_length_at_most": 2,
            "proper_wrapped_length": 2, **dag_metrics(graph, [f"a{j}", f"b{j}"]),
            "alternating_word": "ab" * j,
            "alternating_augmented_length": 2 * j,
            "scope": "exact finite instance; all-j argument in written proof"}


def load_pool(freeze):
    for path, expected in freeze["pins"].items():
        if file_sha(ROOT / path) != expected:
            raise ValueError("changed frozen dependency " + path)
    library = json.loads((ROOT / "theory273-reading-library-v1.json").read_text())
    cards = {card["id"]: dict(card) for card in library["cards"]}
    source = (ROOT / "theory284-search-corpus.md").read_text()
    # Literal pre-existing source-scoped review; no answer-shaped new text.
    text = source.split("The source's input is", 1)[1].split("## Proposed portable", 1)[0]
    cards["hodge-defect-harmonic-coproduct-research-recipe"] = {
        "id": "hodge-defect-harmonic-coproduct-research-recipe",
        "family": "markarian-completed-harmonic-coproduct",
        "receiver_scopes": ["completed-hodge-tate-transport-algebra"],
        "text": "The source's input is" + text,
        "source": {"path": "theory284-search-corpus.md",
                   "sha256": file_sha(ROOT / "theory284-search-corpus.md")},
        "source_payload_sha256": digest("The source's input is" + text),
        "executable": False, "reserved_orthogonal_source": True}
    return [cards[cid] for cid in freeze["pool"]]


def run(freeze_path):
    freeze = json.loads(Path(freeze_path).read_text())
    cards = load_pool(freeze)
    traces = [Trace(c["id"], c["family"], tokens(c["text"]),
                    (("mode", "literal-reading-summary"),
                     ("scope", "|".join(c["receiver_scopes"])))) for c in cards]
    dictionary, events = learn_dictionary(traces, freeze["budgets_per_arm"]["dictionary_cap"])
    gains = {}
    for trace in traces:
        # Card-local payload savings after the dictionary paid globally.
        # Definition cost is never concealed in overall net accounting.
        gains[trace.id] = len(trace.body) - encode(trace, dictionary)[0]
    arms = []
    for arm in freeze["arms"]:
        questions = []
        for question in freeze["questions"]:
            pools, detail = [], []
            for role in question["roles"]:
                ranked = []
                for card in cards:
                    counts = word_counts(card["text"])
                    overlap = set(role["positive_tokens"]) & set(counts)
                    if not overlap:
                        continue
                    unique, freq = len(overlap), sum(counts[word] for word in overlap)
                    key = ((-freq, card["id"]) if arm == "frequency" else
                           (-unique, -gains[card["id"]], card["id"]) if arm == "marginal-compression" else
                           (-unique, card["id"]))
                    ranked.append((key, card["id"]))
                ranked.sort()
                pools.append([cid for _, cid in ranked])
                detail.append({"role": role["name"], "ranking": [cid for _, cid in ranked]})
            selected = ordered_matching(pools)
            questions.append({"question": question["id"], "receiver": question["receiver"],
                              "roles": detail, "selection": selected,
                              "role_review_slots": len(selected), "finite_probe_slots": 1})
        arms.append({"arm": arm, "questions": questions,
                     "native_bindings": 0, "automatic_promotions": 0})
    return {"schema": "Theory285CompressionSelection-v1",
            "question_freeze_sha256": file_sha(freeze_path),
            "code_sha256": file_sha(__file__),
            "measurement": "literal reading-summary tokens, not mathematical proof length",
            "pool_count": len(cards), "effective_family_count": len(dedup_families(traces)),
            "before": description_length(traces, []), "after": description_length(traces, dictionary),
            "dictionary": [{"id": m.id, "body": list(m.body), "context": list(m.context),
                            "definition_cost": m.definition_cost} for m in dictionary],
            "dictionary_events": events, "payload_savings_by_card": gains,
            "lossless_expansion_checked": True, "arms": arms,
            "family_aliases_excluded": True, "no_mathematical_outcomes_in_ranking": True,
            "historical_synthetic_calibration": [power_macro_example(j) for j in (1, 4, 12)],
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", default=str(ROOT / "theory285-compression-freeze.json"))
    args = parser.parse_args()
    print(json.dumps(run(args.freeze), indent=2, sort_keys=True))
