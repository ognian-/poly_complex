"""Adjudicate the bounded configured runtime receipts."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
RUNS = HERE / "configured-runs-v1"


def read(p):
    return json.loads((ROOT / p).read_bytes())


def pin(p):
    p = ROOT / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b),
                sha256=hashlib.sha256(b).hexdigest())


def result(name):
    return read(RUNS / (name+".stdout.json"))


def row(v, m):
    return [sum(v[i]*m[i][j] for i in range(len(v))) for j in range(len(m[0]))]


def main():
    config = pin("theory441-search-current-v1.json")
    manual = pin("theory441-search-manual-v1.md")
    baseline = pin("theory439-search-current-v2.json")
    cfg = read(config["path"])
    static = read(HERE / "configured-static-v1.json")
    assert static["configuration"] == config and static["manual"] == manual
    assert all(pin(r["path"]) == r for r in static["alias_inputs"])
    for r in read(static["installation"]["path"])["outputs"]:
        assert pin(r["path"]) == r
    new = read("atlas-deltas/theory441/reviewed-records-v1.json")["records"]
    qdoc = read("campaign-code/theory441/root/receiver-qualifications-v2.json")
    info = result("reviewed-info")
    assert info["records"] == 4385
    assert len(info["ids"]) == len(set(info["ids"])) == 4385
    assert info["manifest"] == cfg["reviewed_frontier"]["manifest"]
    batch = result("batch-get")
    assert batch["configuration"] == config
    assert set(batch["new_records"]) == {r["id"] for r in new}
    for r in new:
        found = batch["new_records"][r["id"]]
        assert found["found"] and found["record"] == r
        assert found["library_records"] == 4385 and found["native_checker_calls"] == 0
    for q in qdoc["qualifications"]:
        found = batch["qualified_records"][q["record_id"]]
        assert found["found"] and found["library_records"] == 4385
        record = found["record"]
        assert record["current_receiver_qualification"] == q
        assert record["statement"] == q["current_statement"]
        assert record["guards"] == q["current_guards"]
        assert record["remaining_operand"] == q["current_remaining_operand"]
        assert record["next_exact_test"] == q["current_next_exact_test"]
        assert record["actual_receiver"] == q["current_actual_receiver"]
        assert "historical_statement" in record and "historical_guards" in record
    queried = result("reviewed-query")
    assert queried["library_records"] == 4385
    assert {r["id"] for r in new} <= {x["id"] for x in queried["matches"]}
    selected = read("campaign-code/theory441/root/selected-services-v1.json")["services"]
    registered = {r["id"]:r for r in read(cfg["checked_source_services"]["manifest"]["path"])["services"]}
    discovery = result("service-list")
    assert discovery["configuration"]["sha256"] == config["sha256"]
    assert {r["id"] for r in discovery["matches"]} == {r["id"] for r in selected}
    assert len(registered) == 447
    for selected_row in selected:
        sid = selected_row["id"]
        r = registered[sid]
        assert r == selected_row
        for dep in [r["implementation"], *r["evidence"], *r["dependencies"]]:
            assert pin(dep["path"]) == dep
        for suffix in ["positive", "changed", "hostile"]:
            label = ("k3" if "k3-" in sid else "octic") + "-" + suffix
            out = result(label)
            assert out["configuration"]["sha256"] == config["sha256"]
            assert out["service"] == sid and out["automatic_promotions"] == 0
            assert out["native_source_port"] is False and out["atlas_mutated"] is False
            assert out["geometry_or_unsupplied_receiver_inferred"] is False
            assert out["admitted_service_context"]["guards"] == r["guards"]
            assert out["admitted_service_context"]["evidence"] == r["evidence"]
            assert out["admitted_service_context"]["registry"] == cfg["checked_source_services"]["manifest"]
            assert out["admitted_service_context"]["admission"] == cfg["checked_source_services"]["admission"]
            expected_hash = hashlib.sha256(json.dumps(r, ensure_ascii=False, sort_keys=True,
                                                      separators=(",", ":"), allow_nan=False).encode()).hexdigest()
            assert out["admitted_service_context"]["service_record_sha256"] == expected_hash
            assert out["status"] == ("guard-rejected" if suffix == "hostile" else "checked")
            assert out["child_returncode"] == (2 if suffix == "hostile" else 0)
    for label in ["k3-positive", "k3-changed"]:
        out = result(label)["output"]
        a = Fraction(out["request"]["a"])
        p = out["result"]["polarization"]
        assert Fraction(p["parameter_a"]) == a
        assert Fraction(p["elliptic_cubic_discriminant"]) == -6912*a*a/(a*a-1)**4
        assert out["certifies_isogeny_or_Hom_guard"] is False
        assert out["certifies_analytic_quartic_or_algebraic_coordinate_map"] is False
    runtime = read("campaign-code/theory441/octic/runtime-data-v1.json")
    for label in ["octic-positive", "octic-changed"]:
        out = result(label)["output"]
        a = next(x for x in runtime["cases"] if x["partition"] == out["partition"] and
                 x["include_h_squared"] == out["include_h_squared"])
        coefficients = out["orbit_cycle_coefficients_for_multiple"]
        if out["include_h_squared"]:
            coefficients += [out["hyperplane_square_coefficient_for_multiple"]]
        assert row(coefficients, a["generators"]) == [
            out["least_positive_multiplier_in_displayed_image"]*x for x in out["target_fixed_coordinates"]]
        assert out["full_Chow_descent_determined"] is False
        assert out["mixed_Aoki_saturation_determined"] is False
    transport = read(RUNS / "transport-duplicate.stderr.txt")
    assert transport["status"] == "rejected" and "Duplicate input key" in transport["reason"]
    provenance = []
    for label in ["combined-info", "combined-query", "combined-reviewed-query"]:
        out = result(label)
        assert out["configuration"] == out["reviewed_configuration"] == config
        assert out["inherited_configuration"] == baseline
        assert out["review_mode"] == "root-admitted" and out["root_admission_pending"] is False
        assert out["new_filesystem_view_created"] is False
        assert out["native_contracts_unchanged"] is True and out["automatic_promotions"] == 0
        r = out["result"]["reviewed_frontier"]
        assert r.get("records", r.get("library_records")) == 4385
        if label == "combined-info":
            native = out["result"]["native_principal_product_extension"]
            assert native["current_entrypoint_rule_union"] == 436
            assert native["current_entrypoint_interface_union"] == 443
        if label == "combined-reviewed-query":
            assert out["inherited_execution"] is None
            assert {x["id"] for x in new} <= {x["id"] for x in r["matches"]}
        else:
            inherited = out["inherited_execution"]
            assert inherited["returncode"] == 0
            assert inherited["current_native_admission_checked_before_and_after"] is True
        provenance.append(dict(command=label, reviewed_configuration=config,
                               inherited_configuration=baseline,
                               inherited_execution_present=out["inherited_execution"] is not None))
    # Two initial CLI commands were executed directly through the tool rather
    # than the later common runner. Their exit-zero outcomes were observed.
    first = [
        ("reviewed-info", ["python3","apoly/reviewed_frontier_qualified_435.py","--config",config["path"],"info"]),
        ("service-list", ["python3","apoly/checked_source_service_context_429.py","--config",config["path"],"list","--query","Theory441"])]
    commands = []
    for label, argv in first:
        commands.append(dict(label=label, argv=argv, exit_code=0,
                             exit_provenance="Observed direct tool completion",
                             stdout=pin(RUNS/(label+".stdout.json")),
                             stderr=pin(RUNS/(label+".stderr.txt"))))
    for p in sorted(RUNS.glob("*.command.json")):
        r = read(p)
        assert r["exit_code"] == r["expected_exit"]
        assert r["configuration"] == config and r["manual"] == manual
        assert r["configuration_unchanged"] and r["manual_unchanged"]
        commands.append(r)
    assert len(commands) == 13
    report = dict(
        schema="Theory441ConfiguredPublicRuntimeReview-v1",
        status="PASS-ACTUAL-CONFIGURED-V1",
        automatic_promotions=0, configuration=config, manual=manual,
        boundary="Independent runtime integration review; K3 implementation was authored by this reviewer and has separate independent mathematical review. No mathematical claim is promoted by runtime agreement.",
        reviewed_records=4385, new_records=[r["id"] for r in new],
        current_qualification_gets=[q["record_id"] for q in qdoc["qualifications"]],
        separately_callable_services=447, inherited_services_exactly_preserved=445,
        native_rule_union=436, native_interface_union=443, new_native_rules=0,
        commands=commands, configured_batch_get_output=pin(RUNS/"batch-get.stdout.json"),
        configured_batch_get_scope="Five new and five qualified records retrieved through one actual owner.get instance, with its normal before/after verification; same method used by documented get CLI.",
        cross_configuration_provenance=provenance,
        supplied_input_checks="Both services: positive, changed-valid, strict boolean hostile. One duplicate-key transport rejection. Actual K3 parameter discriminants and octic emitted coefficients recomputed from supplied outputs.",
        complete_fixture_suites_not_replayed=True,
        static_review=pin(HERE/"configured-static-v1.json"),
        prebinding_review=pin(HERE/"prebinding-review-v1.json"),
        publication_stage=static["stage"], publication_installation=static["installation"],
        aliases_unchanged=True, new_filesystem_view_created=False,
        repo_parent_writes="No directory or file created under the repository parent; documented route reused the existing verified439 sibling.",
        configured_v2_execution="Pending; this receipt binds v1 only.",
        findings=[], limitations=["Finite services retain geometry/source boundaries.",
                                   "No complete novelty certification, native constructor or broad-parent closure follows."])
    target = HERE / "configured-public-review-v1.json"
    target.write_text(json.dumps(report, indent=2)+"\n")
    manifest = dict(schema="Theory441ConfiguredRuntimeReviewManifest-v1", automatic_promotions=0,
                    files=[pin(p) for p in sorted(HERE.rglob("*")) if p.is_file() and
                           p.name != "configured-manifest-v1.json" and "__pycache__" not in p.parts])
    (HERE/"configured-manifest-v1.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(json.dumps(dict(review=pin(target), commands=len(commands), status=report["status"])))


if __name__ == "__main__":
    main()
