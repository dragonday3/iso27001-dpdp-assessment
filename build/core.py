"""Load the assessment data and compute every derived value (severity, risk scores, counts).

Derived values are never typed into the data files. validate.py and build.py both use this module,
so the report, the workbook and the README counts come from one computation.
"""
from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

THEMES = {"5": ("organisational", 37), "6": ("people", 8), "7": ("physical", 14), "8": ("technological", 34)}
CLAUSE_IDS = ["4.1", "4.2", "4.3", "4.4", "5.1", "5.2", "5.3", "6.1.1", "6.1.2", "6.1.3", "6.2", "6.3",
              "7.1", "7.2", "7.3", "7.4", "7.5", "8.1", "8.2", "8.3", "9.1", "9.2", "9.3", "10.1", "10.2"]
DEFAULT_TARGET = 3
SEVERITIES = ["Critical", "High", "Medium", "Low"]
RISK_LEVELS = ["Critical", "High", "Medium", "Low"]
# Values the build computes. If one is typed into the data, load() records it and the validator rejects it.
COMPUTED = {"severity", "shortfall", "target_eff", "legal_driver", "score", "level", "residual_score",
            "residual_level", "acceptance"}


def _yaml(path: Path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load(data_dir: Path = DATA) -> dict:
    controls = []
    for num, (theme, _) in THEMES.items():
        doc = _yaml(data_dir / "annex_a" / f"{num}.yml") or {}
        for c in doc.get("controls") or []:
            c["theme"] = doc.get("theme")
            c["_file"] = f"annex_a/{num}.yml"
            controls.append(c)
    tprm = _yaml(data_dir / "tprm.yml") or {}
    clauses = (_yaml(data_dir / "clauses.yml") or {}).get("clauses") or []
    risks = (_yaml(data_dir / "risks.yml") or {}).get("risks") or []
    for item in controls + clauses + risks:
        if isinstance(item, dict):
            item["_typed"] = sorted(COMPUTED & set(item))
    return {
        "profile": _yaml(data_dir / "profile.yml") or {},
        "controls": controls,
        "clauses": clauses,
        "risks": risks,
        "dpdp": (_yaml(data_dir / "dpdp.yml") or {}).get("obligations") or [],
        "pentest": _yaml(data_dir / "pentest_findings.yml") or {},
        "roadmap": (_yaml(data_dir / "roadmap.yml") or {}).get("items") or [],
        "tprm": tprm.get("sections") or [],
        "tprm_meta": {k: v for k, v in tprm.items() if k != "sections"},
        "policies": sorted(p.stem for p in (data_dir.parent / "policies").glob("*.md")),
    }


def legal_controls(profile: dict) -> set[str]:
    """Controls named by a legal entry that binds Acme directly (methodology section 4, step 3)."""
    out = set()
    for entry in profile.get("legal") or []:
        if entry.get("applies") == "direct":
            out |= {c for c in entry.get("controls") or [] if isinstance(c, str)}
    return out


def base_severity(shortfall: int) -> str | None:
    if shortfall <= 0:
        return None
    return {1: "Low", 2: "Medium"}.get(shortfall, "High")


def escalate(sev: str) -> str:
    return {"Low": "Medium", "Medium": "High", "High": "Critical", "Critical": "Critical"}[sev]


def is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def score_item(item: dict, legal: set[str] | None) -> None:
    """Attach shortfall and severity to a control (legal set given) or a clause (legal=None)."""
    item["target_eff"] = item.get("target") if is_int(item.get("target")) else DEFAULT_TARGET
    item["shortfall"] = item["severity"] = None
    item["legal_driver"] = legal is not None and str(item.get("id")) in legal
    if item.get("applicable") is False or not is_int(item.get("maturity")):
        return
    item["shortfall"] = item["target_eff"] - item["maturity"]
    sev = base_severity(item["shortfall"])
    if sev and item["legal_driver"]:
        sev = escalate(sev)
    item["severity"] = sev


def risk_level(score: int) -> str:
    if score >= 20:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def acceptance_needed(r: dict) -> str | None:
    """Who must accept the residual risk (methodology 5.4 and interpretation note 5 for section 5)."""
    lvl = r.get("residual_level")
    if lvl in ("High", "Critical"):
        return "CEO, reported to the board"
    if lvl == "Medium":
        return "Risk owner and CEO" if r.get("owner") == "ROLE-CTO" else "Risk owner and CTO"
    if lvl == "Low":
        return "Risk owner"
    return None


def score_risk(r: dict) -> None:
    r["score"] = r["level"] = r["residual_score"] = r["residual_level"] = None
    if is_int(r.get("likelihood")) and is_int(r.get("impact")):
        r["score"] = r["likelihood"] * r["impact"]
        r["level"] = risk_level(r["score"])
    if is_int(r.get("residual_likelihood")) and is_int(r.get("residual_impact")):
        r["residual_score"] = r["residual_likelihood"] * r["residual_impact"]
        r["residual_level"] = risk_level(r["residual_score"])
    r["acceptance"] = acceptance_needed(r)


def enrich(data: dict) -> dict:
    legal = legal_controls(data["profile"])
    for c in data["controls"]:
        score_item(c, legal)
    for cl in data["clauses"]:
        score_item(cl, None)
    for r in data["risks"]:
        score_risk(r)
    return data


def counts(data: dict) -> dict:
    """Every number the report and README state. Computed only here."""
    cs = data["controls"]
    gaps = [c for c in cs if c.get("severity")]
    clause_gaps = [c for c in data["clauses"] if c.get("severity")]
    risks = data["risks"]
    return {
        "profile_facts": len(data["profile"].get("facts") or []),
        "annex_a_controls": len(cs),
        "controls_assessed": sum(1 for c in cs if c.get("applicable") is False or is_int(c.get("maturity"))),
        "controls_applicable": sum(1 for c in cs if c.get("applicable") is True),
        "controls_excluded": sum(1 for c in cs if c.get("applicable") is False),
        "control_gaps": len(gaps),
        **{f"control_gaps_{s.lower()}": sum(1 for c in gaps if c["severity"] == s) for s in SEVERITIES},
        "clauses": len(data["clauses"]),
        "clause_gaps": len(clause_gaps),
        "risks": len(risks),
        "risks_from_pentest": sum(1 for r in risks if str(r.get("source", "")).startswith("F-")),
        **{f"risks_{s.lower()}": sum(1 for r in risks if r.get("level") == s) for s in RISK_LEVELS},
        "risks_residual_high": sum(1 for r in risks if r.get("residual_level") in ("High", "Critical")),
        "dpdp_obligations": len(data["dpdp"]),
        "dpdp_unverified": sum(1 for d in data["dpdp"] if d.get("status") != "verified"),
        "roadmap_items": len(data["roadmap"]),
        "tprm_questions": sum(len(s.get("questions") or []) for s in data["tprm"]),
        "policies": len(data.get("policies") or []),
    }


COUNT_LABELS = {
    "profile_facts": "Acme profile facts (evidence basis)",
    "annex_a_controls": "Annex A controls in the assessment",
    "controls_assessed": "Annex A controls assessed",
    "controls_applicable": "Applicable controls (Statement of Applicability)",
    "controls_excluded": "Excluded controls",
    "control_gaps": "Control gaps",
    "control_gaps_critical": "Control gaps: Critical",
    "control_gaps_high": "Control gaps: High",
    "control_gaps_medium": "Control gaps: Medium",
    "control_gaps_low": "Control gaps: Low",
    "clauses": "Clauses 4-10 (sub-clauses) in the assessment",
    "clause_gaps": "Clause gaps",
    "risks": "Risks in the register",
    "risks_from_pentest": "Risks from pentest findings",
    "risks_critical": "Risks: Critical",
    "risks_high": "Risks: High",
    "risks_medium": "Risks: Medium",
    "risks_low": "Risks: Low",
    "risks_residual_high": "Risks still High or Critical after treatment (need CEO acceptance)",
    "dpdp_obligations": "DPDP obligations mapped",
    "dpdp_unverified": "DPDP obligations not yet verified",
    "roadmap_items": "Roadmap actions",
    "tprm_questions": "Supplier questionnaire questions",
    "policies": "Policies drafted",
}

COUNTS_START = "<!-- counts:start (generated by build/build.py; do not edit) -->"
COUNTS_END = "<!-- counts:end -->"


def counts_markdown(c: dict) -> str:
    rows = "\n".join(f"| {COUNT_LABELS[k]} | {v} |" for k, v in c.items())
    return f"{COUNTS_START}\n| Measure | Count |\n|---|---|\n{rows}\n{COUNTS_END}"


def readme_counts_block(readme_text: str) -> str | None:
    a, b = readme_text.find(COUNTS_START), readme_text.find(COUNTS_END)
    if a < 0 or b < 0:
        return None
    return readme_text[a:b + len(COUNTS_END)]
