"""Bounded local skeptical halo; no backend, source, native or publication calls."""
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "campaign-code/theory368/postchange"
BLIND = ROOT / "campaign-code/theory368/blind"


def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    return {"path": path, "bytes": len(raw), "sha256": digest_bytes(raw)}


def load(path):
    return json.loads((ROOT / path).read_text())


def save(name, obj):
    p = OUT / name
    assert name.startswith("late-halo-") and not p.exists()
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    return pin(str(p.relative_to(ROOT)))


def spans(raw):
    """Locate original JSON byte spans without normalizing their contents."""
    text = raw.decode("utf-8")
    decoder = json.JSONDecoder()
    found = {}

    def ws(i):
        while i < len(text) and text[i].isspace():
            i += 1
        return i

    def walk(i, pointer):
        i = ws(i)
        start = i
        if text[i] == "{":
            i = ws(i + 1)
            while text[i] != "}":
                key, i = decoder.raw_decode(text, i)
                i = ws(i)
                assert text[i] == ":"
                escaped = key.replace("~", "~0").replace("/", "~1")
                i = ws(walk(i + 1, pointer + "/" + escaped))
                if text[i] == ",":
                    i = ws(i + 1)
                else:
                    assert text[i] == "}"
            i += 1
        elif text[i] == "[":
            i = ws(i + 1)
            index = 0
            while text[i] != "]":
                i = ws(walk(i, pointer + "/" + str(index)))
                index += 1
                if text[i] == ",":
                    i = ws(i + 1)
                else:
                    assert text[i] == "]"
            i += 1
        else:
            _, i = decoder.raw_decode(text, i)
        found[pointer] = (len(text[:start].encode("utf-8")), len(text[:i].encode("utf-8")))
        return i

    end = ws(walk(0, ""))
    assert end == len(text)
    return found


packet_path = "campaign-code/theory368/blind/packet-v1.json"
descriptor_path = "campaign-code/theory368/postchange/root-late-discovery-backlog-descriptor-v2.json"
admission_path = "campaign-code/theory368/postchange/root-late-discovery-question-admission-v2.json"
blind_raw = (ROOT / packet_path).read_bytes()
blind = json.loads(blind_raw)
blind_spans = spans(blind_raw)
freeze = load("campaign-code/theory368/blind/freeze-v1.json")
descriptor = load(descriptor_path)
admission = load(admission_path)
assert admission["descriptor"] == pin(descriptor_path)
assert len(descriptor["questions"]) == 3
assert sum(len(q["parent_bindings"]) for q in descriptor["questions"]) == 16
for q in descriptor["questions"]:
    assert q["status"] == "pending" and q["new_native_ports"] == 0
    assert not q["semantic_executable"] and not q["source_theorem_imported"]
    assert not q["broader_parent_closed"] and not q["full_parent_closed"]

checked_pins = []
for frozen_pin in freeze["files"]:
    actual = pin(frozen_pin["path"])
    assert actual == frozen_pin
    checked_pins.append(actual)

def labels(n):
    return [tuple(0 if j < cut else 1 for j in range(n + 1)) for cut in range(n + 2)]

label_degrees = {str(n): [list(x) for x in labels(n)] for n in range(3)}
label_faces = []
label_degeneracies = []
for n in range(3):
    assert len(labels(n)) == n + 2
    for word in labels(n):
        assert all(word[i] <= word[i + 1] for i in range(n))
        if n:
            for i in range(n + 1):
                face = word[:i] + word[i + 1:]
                assert face in labels(n - 1)
                label_faces.append({"degree": n, "label": list(word), "face": i, "output": list(face)})
        if n < 2:
            for i in range(n + 1):
                degenerate = word[:i + 1] + word[i:]
                assert degenerate in labels(n + 1)
                label_degeneracies.append({"degree": n, "label": list(word), "degeneracy": i, "output": list(degenerate)})
surjective_zero = [x for x in labels(0) if set(x) == {0, 1}]
assert surjective_zero == []
assert (0, 1)[1:] == (1,) and (0, 1)[:1] == (0,)
label_receipt = save("late-halo-cylinder-label-control-v1.json", {
    "schema": "Theory368LateHaloFiniteLabelControl-v1",
    "authority": "advisory exact finite combinatorial control, independently reconstructed locally",
    "automatic_promotions": 0,
    "input_trigger": "The pending endpoint-relative resolution probe names monotone-surjection cylinder labels; endpoint constants must also be retained.",
    "receiver": "Only interval label sets Hom_Delta([n],[1]); no resolving objects or matching lifts supplied.",
    "degrees": label_degrees,
    "faces": label_faces,
    "degeneracies_within_degrees0_to2": label_degeneracies,
    "hostile": {"surjective_only_degree0": [], "surjective_degree1_label": [0, 1], "d0": [1], "d1": [0], "surjective_only_faces_closed": False},
    "written_argument": "Every monotone binary word is determined by its unique cut, giving n+2 labels. Deletion and repetition preserve monotonicity and endpoint constants. Surjective-only words remove both constants and are not closed under faces; in degree0 that family is empty.",
    "conclusion": "Retain all monotone interval maps, including both endpoint constants, alongside any separate surjection addressing of nondegenerate free generators.",
    "non_claims": ["actual cylinder generator/face/degeneracy maps", "a simplicial resolution", "matching-map lifts", "a continuous infinite-family comparison", "condensed/solid or integral native realization"],
    "sample_family": "one completed-Heisenberg companion family; not new independent ML examples"
})

matrix = {
    "classical-hodge": [
        "Nielsen provides a scalar unitary and changed complex/line marking; no rational Chow carrier, cycle-class arrow or filtered square is supplied. The pending line-square candidate has central degree2, unlike the primitive degree1 unitary.",
        "The actual ruled surface offers a local cotangent/jet receiver; the finite weight5 quotient is neither a rational cycle family nor a same-X filtered-period comparison.",
        "The characteristic-zero Lie augmentation obstruction supplies neither projective-cycle operands nor coefficient-correct Hodge comparison. No Hodge trigger follows from completion terminology."
    ],
    "categorical-kahler": [
        "Full-tensor pullback and explicit J' charts change a local geometric input. They do not identify the old fixed-J carrier, eliminate the nontrivial2-torsion line difference, or construct a morphism in the named categorical conjecture receiver.",
        "The nonlinear third-jet hostile sharpens finite-response guards. A rank2 top quotient and finite kernel do not supply the full off-diagonal response, natural nonlinear moment identity or original376 adapter; genuine S chart transitions remain pending.",
        "The class3 no-section example separates a target augmentation section from endpoint-relative comparisons of based-free resolutions. No native categorical arrow, coherence family or full nonlinear moment correspondence follows."
    ],
    "discrete-lie": [
        "The actual integral Heisenberg automorphism preserves a primitive central group parameter and changes marking. No action-compatible chain/cochain map in the registered building/lattice receiver, measurable boundary map or rigidity hypotheses are provided.",
        "Ordinary holomorphic jet-coordinate transitions are not building incidence/action data. The finite nonlinear hostile does not produce a global building or rigidity receiver.",
        "The free class3 extension is over Q and the completed receiver is prounipotent. A Lie no-section hostile is not a native equivariant chain obstruction for the named lattice/building, and cannot certify asphericity or globalize an apartment."
    ],
    "condensed-perfectoid": [
        "A scalar Borel-functional-calculus conjugacy on compact N has a specified Hilbert domain, not a solid/condensed coefficient transport or tensor/limit exchange arrow.",
        "Finite holomorphic jet spaces and projective-fibre bundle restrictions do not supply a solid finite-free comparison, completed tensor, tower or effective-descent certificate.",
        "The completed comparison lead changes an endpoint/section guard in a prounipotent receiver; no named solid ring, functors, completed tensor, perfectoid tower or continuous infinite-family exchange is supplied. Finite faces/degeneracies cannot discharge infinite-limit descent."
    ]
}
next_tests = {
    "classical-hodge": "After the actual marked algebraic/analytic carrier and line bridge are supplied, construct a named rational Chow cycle and executable cycle-class/filtered-period square on that same X. Separately certify full target span and any effectivity claim.",
    "categorical-kahler": "First build full/lower/top nonlinear transitions on the named S and both fibre charts; then supply the actual categorical receiver functors/arrows and check their full response/naturality squares. Keep J versus J', flat-line choice and all derivatives explicit.",
    "discrete-lie": "Build an actual marked integral Nielsen chain/cochain comparison on named N, with incidence, augmentation, action and connection half-period checked. Treat this as a local precursor; a standing-client trigger additionally needs a type-correct adapter to the registered lattice/building receiver.",
    "condensed-perfectoid": "Build degrees0..2 of one named prounipotent resolution and its endpoint-fixed cylinder with all monotone interval labels, actual faces/degeneracies and matching lifts. A standing trigger additionally needs a named solid/condensed coefficient adapter and continuous whole-tower comparison."
}

clients = []
hard_count = 0
for i, c in enumerate(blind["clients"]):
    cid = c["client_id"]
    spec_path = "campaign-code/theory368/blind/frozen/benchmark-clients/" + cid + "-v31.json"
    spec = load(spec_path)
    assert pin(spec_path)["sha256"] == c["baseline_raw_sha256"]
    assert c["residual_before"] == c["residual_after"] == spec["normalized_residuals"]
    before_span = blind_spans[f"/clients/{i}/residual_before"]
    after_span = blind_spans[f"/clients/{i}/residual_after"]
    before = blind_raw[slice(*before_span)]
    after = blind_raw[slice(*after_span)]
    assert before == after
    raw_path = OUT / ("late-halo-" + cid + "-original-hard-residual-v1.json")
    assert not raw_path.exists()
    raw_path.write_bytes(before)
    assert json.loads(raw_path.read_bytes()) == c["residual_before"]
    hard_count += len(c["hard_obligations"])
    clients.append({
        "client_id": cid, "spec_version": 31, "baseline": pin(spec_path),
        "actual_blind_receipt": {"manifest": pin(packet_path), "json_pointer": f"/clients/{i}"},
        "status": "unchanged-open-hard-gates; guarded watched-input change only",
        "hard_gates": c["hard_obligations"], "guards": c["guards"],
        "residual_before": pin(str(raw_path.relative_to(ROOT))),
        "residual_after": pin(str(raw_path.relative_to(ROOT))),
        "original_residual_byte_slices": {"source": pin(packet_path), "before_pointer": f"/clients/{i}/residual_before", "before_byte_range_half_open": list(before_span), "after_pointer": f"/clients/{i}/residual_after", "after_byte_range_half_open": list(after_span), "literal_bytes_identical": True},
        "conditioned_directions": [{"question_id": q["id"], "typed_mismatch": matrix[cid][j], "hard_gate_discharged": False} for j, q in enumerate(descriptor["questions"])],
        "deep_attack_trigger": {"fired": False, "reason": "No supplied output matches a registered native hard type, no native residual shrinks, and the local hostiles do not prove an obstruction in this client's registered receiver.", "reopen_on": c["deep_trigger"]["reopen_on"]},
        "new_native_discharges": 0, "hard_residuals_unchanged": len(c["hard_obligations"]),
        "bounded_conclusion": "No hard discharge in the frozen v31 plus three late guarded-question slice; this is not an exhaustive atlas or corpus no-path conclusion.",
        "successor_next_actual_test": next_tests[cid]
    })
assert hard_count == 15

question_reviews = []
for i, q in enumerate(descriptor["questions"]):
    question_reviews.append({
        "question_id": q["id"], "status": "pending", "authority": q["authority_class"],
        "source_question": {"manifest": pin(descriptor_path), "json_pointer": f"/questions/{i}"},
        "changed_watched_input": q["bounded_local_result"], "falsifier": q["falsifier"],
        "guards": q["guards"], "successor_next_actual_test": q["next_actual_probe"],
        "broader_parent_closed": False, "hard_gate_discharges": 0,
        "original_parent_bindings": [{"commitment_id": b["commitment_id"], "original_question": b["original_question"], "original_completion_test": b["original_completion_test"], "original_parent": b["original_parent"], "parent_closed": False} for b in q["parent_bindings"]],
        "additional_label_guard": label_receipt if i == 2 else None,
        "source_theorem_imported": False, "native_ports_added": 0
    })

advisory = save("late-halo-final-advisory-v1.json", {
    "schema": "Theory368FreshLateConditionedHaloAdvisory-v1", "campaign": "Theory368",
    "role": "fresh bounded skeptical reviewer", "automatic_promotions": 0,
    "authority": "advisory receiver-type and guard analysis; independent exact finite cylinder-label control; root alone adjudicates",
    "opening_commit": freeze["opening_commit"], "blind_freeze": pin("campaign-code/theory368/blind/freeze-v1.json"),
    "blind_version_pins": pin("campaign-code/theory368/blind/pins-v1.json"),
    "late_descriptor": pin(descriptor_path), "root_question_admission": pin(admission_path),
    "local_written_provenance": [pin("campaign-code/theory368/postchange/orthogonal-parent-feedback-proof-v1.md"), pin("campaign-code/theory368/postchange/current-watch-draft-nielsen-shear-proof-v1.md")],
    "bounds": {"clients": 4, "registered_hard_gates": 15, "late_directions": 3, "parent_bindings": 16, "deep_attacks": 0, "source_calls": 0, "index_calls": 0, "native_calls": 0, "external_calls": 0, "mirror_writes": 0, "global_writes": 0, "authoritative_mutations": 0, "old_mathematical_control_replays": 0, "new_control": "finite degree0..2 interval-label combinatorics only"},
    "clients": clients, "questions": question_reviews,
    "cross_client_synthesis": "Full native receiver maps and their retained guards are the shared debt. The three local receiver types differ; completion, geometric marking and jet top-symbol language do not license their anti-unification into one benchmark adapter.",
    "hard_targets_unchanged": 15, "new_native_discharges": 0,
    "same_family_boundary": descriptor["same_family_boundary"],
    "publication_or_closure_claimed": False, "successor_freeze_claimed": False,
    "root_adjudication_required": True
})
validation = save("late-halo-validation-v1.json", {
    "schema": "Theory368LateHaloLocalValidation-v1", "automatic_promotions": 0,
    "authority": "artifact integrity and bounded exact finite label control; not formal or analytic theorem validation",
    "advisory": advisory, "label_control": label_receipt,
    "frozen_pin_checks": checked_pins,
    "root_descriptor_binding_checked": True,
    "all_four_actual_blind_receipts_read": True,
    "original_residual_ast_bytes_preserved": True,
    "hard_gate_count": hard_count, "hard_gates_unchanged": 15,
    "all16_original_parent_completion_tests_retained": True,
    "deep_attacks": 0, "forbidden_calls_or_global_writes": 0,
    "new_control_result": "Surjective-only interval labels fail degree0 existence and degree1 face closure; all monotone interval labels preserve both endpoints.",
    "not_certified": ["actual resolving-object matching maps", "infinite-dimensional analytic comparison", "any standing native hard discharge", "publication", "successor conservation or campaign closure"]
})
print(json.dumps({"advisory": advisory, "validation": validation, "hard_targets_unchanged": 15, "new_native_discharges": 0}, indent=2))
