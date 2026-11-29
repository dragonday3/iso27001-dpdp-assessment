"""Checks for the computed values and the validator. Run: py -3.10 -m pytest build -q"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402
import validate  # noqa: E402

BASE = core.enrich(core.load())


FIELDS = ["applicable", "justification", "current_state", "basis", "gap", "evidence_expected", "maturity", "owner",
          "target", "target_reason"]


def fresh():
    """Copy of the repo data with every control and clause unassessed, so tests don't depend on the scores."""
    d = copy.deepcopy(BASE)
    for item in d["controls"] + d["clauses"]:
        for f in FIELDS:
            item.pop(f, None)
    d["roadmap"] = []          # roadmap items point at gaps, which no longer exist once scores are blanked
    return core.enrich(d)


def errors(d, skeleton=True):
    # README check is exercised separately; refresh it in-memory by comparing against itself
    return [e for e in validate.validate(core.enrich(d), skeleton) if not e.startswith("README.md")]


def control(d, cid):
    return next(c for c in d["controls"] if c["id"] == cid)


def assess(c, maturity, **kw):
    c.update(applicable=True, justification="Needed (P-001).", current_state="x", basis=["P-001"],
             gap="y", evidence_expected="z", maturity=maturity, owner="ROLE-CTO", **kw)


def test_repo_data_is_valid_in_strict_mode():
    assert validate.validate(copy.deepcopy(BASE), skeleton=False) == []


def test_severity_rules():
    assert [core.base_severity(s) for s in (-1, 0, 1, 2, 3, 5)] == [None, None, "Low", "Medium", "High", "High"]
    d = fresh()
    assess(control(d, "6.1"), 1)          # not legally driven: shortfall 2 -> Medium
    assess(control(d, "8.15"), 0)         # CERT-In/DPDP control: shortfall 3 -> High -> Critical
    assess(control(d, "8.17"), 2)         # CERT-In control: shortfall 1 -> Low -> Medium
    assess(control(d, "5.1"), 3)          # at target: no gap
    core.enrich(d)
    assert control(d, "6.1")["severity"] == "Medium"
    assert control(d, "8.15")["severity"] == "Critical"
    assert control(d, "8.17")["severity"] == "Medium"
    assert control(d, "5.1")["severity"] is None
    c = core.counts(d)
    assert (c["control_gaps"], c["control_gaps_critical"], c["controls_assessed"]) == (3, 1, 4)
    assert errors(d) == []


def test_contract_only_law_never_escalates():
    d = fresh()
    contract = next(le for le in d["profile"]["legal"] if le["applies"] == "contract")
    contract["controls"] = ["5.19"]
    assess(control(d, "5.19"), 1)
    core.enrich(d)
    assert control(d, "5.19")["severity"] == "Medium"      # not escalated
    assert any("contract entry must not list controls" in e for e in errors(d))


def test_clauses_never_escalate_even_when_ids_overlap_a_legal_control():
    d = fresh()
    cl = next(c for c in d["clauses"] if c["id"] == "8.3")   # control 8.3 is legally driven
    cl.update(current_state="x", basis=["P-021"], gap="y", evidence_expected="z", maturity=2, owner="ROLE-CTO")
    core.enrich(d)
    assert cl["severity"] == "Low" and core.counts(d)["clause_gaps"] == 1


def test_unquoted_control_id_is_rejected():
    d = fresh()
    direct = next(le for le in d["profile"]["legal"] if le["id"] == "L-02")
    direct["controls"] = [5.10]                                # YAML would load 5.10 as 5.1
    assert any("quoted string" in e for e in errors(d))
    assert "5.1" not in core.legal_controls(d["profile"])


def test_typed_computed_values_are_rejected():
    d = fresh()
    control(d, "5.1")["_typed"] = ["severity"]                 # what load() records for a typed severity
    assert any("must not be typed" in e for e in errors(d))


def test_bad_assessment_values_are_rejected():
    d = fresh()
    assess(control(d, "5.4"), True)                             # bool is not a maturity
    assess(control(d, "5.5"), 1, target=4)                      # non-default target, no reason
    control(d, "5.6").update(applicable=False, basis=["P-001"])  # excluded, no justification
    e = errors(d)
    assert any("5.4: maturity" in x for x in e)
    assert any("5.5: a non-default target" in x for x in e)
    assert any("5.6: an excluded control needs a justification" in x for x in e)


def test_dpdp_and_roadmap_references_are_checked():
    d = fresh()
    d["dpdp"] = [dict(id="D-01", obligation="o", status="verified", commencement="13 May 2027", acme_gap="g",
                      basis=["P-085"], controls=["5.34"], source_url="http://x", verified_on="yesterday")]
    d["roadmap"] = [dict(id="RM-01", window=30, action="a", owner="ROLE-CTO", addresses=["5.1", "cl.4.1", "R-77"])]
    e = errors(d)
    assert any("D-01: missing 'citation'" in x for x in e)
    assert any("D-01: source_url must be an https URL" in x for x in e)
    assert any("D-01: verified_on must be" in x for x in e)
    for ref in ("'5.1'", "'cl.4.1'", "'R-77'"):                # not gaps / not a risk
        assert any(f"addresses {ref}" in x for x in e)


def test_risk_references_and_retention_rule():
    d = fresh()
    d["risks"] = [dict(id="R-01", title="t", assets=["A-99"], threat="t", vulnerability="v", source="F-09",
                       basis=["P-001"], likelihood=5, impact=5, residual_likelihood=5, residual_impact=5,
                       owner="ROLE-CTO", treatment="retain", controls=["9.9"], plan="p")]
    e = errors(d)
    for msg in ("asset 'A-99'", "source must be", "control '9.9'", "retain_rationale", "missing 'impact_rationale'"):
        assert any(msg in x for x in e), msg


def test_risk_bands_cover_every_reachable_score():
    got = {l * i: core.risk_level(l * i) for l in range(1, 6) for i in range(1, 6)}
    assert got[4] == "Low" and got[5] == "Medium" and got[9] == "Medium"
    assert got[10] == "High" and got[16] == "High" and got[20] == "Critical" and got[25] == "Critical"


def test_missing_control_is_caught():
    d = fresh()
    d["controls"] = [c for c in d["controls"] if c["id"] != "7.4"]
    assert any("missing ['7.4']" in e for e in errors(d))


def test_unknown_basis_and_owner_are_caught():
    d = fresh()
    assess(control(d, "5.2"), 1)
    control(d, "5.2").update(basis=["P-999"], owner="ROLE-NOBODY")
    e = errors(d)
    assert any("P-999" in x for x in e) and any("ROLE-NOBODY" in x for x in e)


def test_partly_filled_control_is_checked_even_in_skeleton_mode():
    d = fresh()
    control(d, "5.3")["maturity"] = 2     # started but incomplete
    assert any(x.startswith("annex_a/5.yml 5.3") for x in errors(d))


def test_strict_mode_requires_every_item():
    assert any("not assessed yet" in e for e in errors(fresh(), skeleton=False))


def test_risk_residual_cannot_exceed_inherent():
    d = fresh()
    d["risks"] = [dict(id="R-01", title="t", assets=["A-01"], threat="t", vulnerability="v", source="profile",
                       basis=["P-001"], likelihood=2, impact=2, residual_likelihood=3, residual_impact=3,
                       owner="ROLE-CTO", treatment="modify", controls=["8.8"], plan="p")]
    assert any("exceeds inherent" in e for e in errors(d))


def test_pentest_snapshot_needs_commit_once_findings_exist():
    d = fresh()
    d["pentest"]["findings"] = [dict(id="F-01", title="t", severity="High", asset="A-02", discovery="author-known")]
    d["pentest"]["source_commit"] = None
    assert any("source_commit" in e for e in errors(d))


def test_readme_counts_block_must_match():
    text = (core.ROOT / "README.md").read_text(encoding="utf-8")
    assert core.readme_counts_block(text).replace("\r\n", "\n") == core.counts_markdown(core.counts(BASE))
    d = copy.deepcopy(BASE)               # unmodified data, so only the risk count differs
    d["risks"] = [{}]
    assert any(e.startswith("README.md") for e in validate.validate(core.enrich(d), True))


def test_tprm_vendor_tiers_must_match_profile_criticality():
    d = fresh()
    d["tprm"] = [dict(id="Q-01", title="t", controls=["5.19"],
                      questions=[dict(id="Q-01.1", text="t", evidence="e", weight=1, tiers=["critical", "bogus"])])]
    ids = [v["id"] for v in d["profile"]["vendors"]]
    d["tprm_meta"] = {"vendor_tiers": {"low": ids + ["V-01", "V-99"], "bogus": []}}
    d["tprm"][0]["questions"][0]["applies_to"] = ["V-98"]
    e = errors(d)
    assert any("needs tiers from" in x for x in e)
    assert any("V-01 must be under 'critical'" in x for x in e)
    assert any("V-01 listed twice" in x for x in e)
    assert any("V-99 is not a supplier" in x for x in e)
    assert any("unknown tier 'bogus'" in x for x in e)
    assert any("applies_to 'V-98'" in x for x in e)


def test_every_high_or_critical_risk_needs_a_roadmap_item():
    d = copy.deepcopy(BASE)
    assert d["risks"]
    d["roadmap"] = [dict(id="RM-01", window=30, action="a", owner="ROLE-CTO", addresses=["R-01"])]
    e = errors(d)
    uncovered = [r["id"] for r in core.enrich(d)["risks"] if r["level"] in ("High", "Critical") and r["id"] != "R-01"]
    assert uncovered and all(any(f"{rid} (" in x for x in e) for rid in uncovered)
