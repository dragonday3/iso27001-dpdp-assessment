#!/usr/bin/env python3
"""Validate the assessment data: completeness, schema and every cross-reference.

Usage:
    py -3.10 build/validate.py              # strict: every control and clause must be assessed
    py -3.10 build/validate.py --skeleton   # allows items that are entirely unassessed

In both modes an item that is partly filled in is checked in full, and the README counts block
must equal the counts computed from the data (run build/build.py to refresh it).
"""
from __future__ import annotations

import argparse
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

ID_RE = re.compile(r"\b(?:P-\d{3}|A-\d{2}|V-\d{2}|DF-\d{2}|PD-\d{2}|L-\d{2}|ROLE-[A-Z]+(?:-[A-Z]+)*)\b")
TREATMENTS = {"modify", "retain", "avoid", "share"}
FINDING_SEVERITIES = {"Critical", "High", "Medium", "Low", "None"}
DISCOVERY = {"author-known", "found-by-method", "after-hint"}
ASSESS_FIELDS_CONTROL = ["applicable", "justification", "current_state", "gap", "evidence_expected",
                         "maturity", "owner"]
ASSESS_FIELDS_CLAUSE = ["current_state", "gap", "evidence_expected", "maturity", "owner"]


def blank(v) -> bool:
    return v is None or (isinstance(v, (str, list, dict)) and not v)


def is_level(v, lo=0, hi=5) -> bool:
    return core.is_int(v) and lo <= v <= hi


class Checker:
    def __init__(self, data: dict, skeleton: bool, root: Path):
        self.d, self.skeleton, self.root, self.errors = data, skeleton, root, []
        p = data["profile"]
        self.facts = {f.get("id") for f in p.get("facts") or []}
        self.assets = {a.get("id") for a in p.get("assets") or []}
        self.vendors = {v.get("id") for v in p.get("vendors") or []}
        self.roles = {r.get("id") for r in p.get("roles") or []}
        self.findings = {f.get("id") for f in (data["pentest"].get("findings") or [])}
        self.control_ids = {str(c.get("id")) for c in data["controls"]}
        self.clause_ids = {str(c.get("id")) for c in data["clauses"]}
        self.risk_ids = {r.get("id") for r in data["risks"]}
        self.dpdp_ids = {o.get("id") for o in data["dpdp"]}
        self.profile_ids = set()
        for k in ["facts", "assets", "data_flows", "personal_data", "vendors", "roles", "legal"]:
            self.profile_ids |= {x.get("id") for x in p.get(k) or []}

    def err(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    # ---------- helpers ----------
    def unique(self, items, where, pattern):
        seen = set()
        for it in items:
            i = it.get("id")
            if not isinstance(i, str) or not re.fullmatch(pattern, i):
                self.err(where, f"bad id {i!r} (expected {pattern})")
            if i in seen:
                self.err(where, f"duplicate id {i}")
            seen.add(i)

    def basis(self, where, ids):
        if blank(ids) or not isinstance(ids, list):
            self.err(where, "basis must be a non-empty list of P-NNN / F-NN IDs")
            return
        for b in ids:
            if b not in self.facts and b not in self.findings:
                self.err(where, f"basis {b!r} is not a profile fact or a pentest finding in the snapshot")

    def control_refs(self, where, ids, allow_empty=False):
        if not isinstance(ids, list) or (not ids and not allow_empty):
            self.err(where, "controls must be a non-empty list of Annex A IDs")
            return
        for c in ids:
            if not isinstance(c, str):
                self.err(where, f"control {c!r} must be a quoted string (unquoted 5.10 loads as 5.1)")
            elif c not in self.control_ids:
                self.err(where, f"control {c!r} is not an Annex A control")

    def role(self, where, r):
        if r not in self.roles:
            self.err(where, f"owner {r!r} is not a role in the profile")

    def date(self, where, v):
        if not isinstance(v, datetime.date):
            self.err(where, f"verified_on must be a YYYY-MM-DD date, got {v!r}")
        elif v > datetime.date.today():
            self.err(where, f"verified_on {v} is in the future")

    def typed(self, where, item):
        if item.get("_typed"):
            self.err(where, f"computed value(s) {item['_typed']} must not be typed in the data")

    # ---------- sections ----------
    def profile(self):
        p, w = self.d["profile"], "profile.yml"
        for k in ["meta", "company", "facts", "roles", "assets", "data_flows", "personal_data", "vendors",
                  "scope", "context", "interested_parties", "legal"]:
            if blank(p.get(k)):
                self.err(w, f"missing section '{k}'")
        self.unique(p.get("facts") or [], f"{w} facts", r"P-\d{3}")
        self.unique(p.get("assets") or [], f"{w} assets", r"A-\d{2}")
        self.unique(p.get("vendors") or [], f"{w} vendors", r"V-\d{2}")
        self.unique(p.get("data_flows") or [], f"{w} data_flows", r"DF-\d{2}")
        self.unique(p.get("personal_data") or [], f"{w} personal_data", r"PD-\d{2}")
        self.unique(p.get("legal") or [], f"{w} legal", r"L-\d{2}")
        self.unique(p.get("roles") or [], f"{w} roles", r"ROLE-[A-Z]+(?:-[A-Z]+)*")
        for f in p.get("facts") or []:
            if blank(f.get("text")) or blank(f.get("area")):
                self.err(f"{w} {f.get('id')}", "fact needs area and text")
        for a in p.get("assets") or []:
            self.role(f"{w} {a.get('id')}", a.get("owner"))
        for pd in p.get("personal_data") or []:
            for k in ["category", "principals", "purpose", "assets", "location", "retention", "facts"]:
                if blank(pd.get(k)):
                    self.err(f"{w} {pd.get('id')}", f"missing '{k}'")
        for le in p.get("legal") or []:
            lw = f"{w} {le.get('id')}"
            for k in ["instrument", "citation", "source_url", "verified_on", "source_note", "applies",
                      "in_force", "key_points"]:
                if blank(le.get(k)):
                    self.err(lw, f"missing '{k}'")
            if not str(le.get("source_url", "")).startswith("https://"):
                self.err(lw, "source_url must be an https URL")
            self.date(lw, le.get("verified_on"))
            if le.get("applies") not in {"direct", "contract"}:
                self.err(lw, "applies must be direct or contract")
            if le.get("source_note") and not (self.root / le["source_note"]).exists():
                self.err(lw, f"source_note {le['source_note']} does not exist")
            if "controls" in le:
                self.control_refs(lw, le["controls"])
            if le.get("applies") == "direct" and "controls" not in le:
                self.err(lw, "a direct legal entry needs a controls list (drives gap severity)")
            if le.get("applies") == "contract" and "controls" in le:
                self.err(lw, "a contract entry must not list controls (only direct law drives severity)")
        # every ID-shaped reference anywhere in the profile must resolve
        dump = core.yaml.safe_dump(p, allow_unicode=True)
        for ref in sorted(set(ID_RE.findall(dump)) - self.profile_ids):
            self.err(w, f"reference {ref} is not defined in the profile")

    def assessed_item(self, item, where, fields, is_control):
        self.typed(where, item)
        started = any(not blank(item.get(f)) for f in fields) or not blank(item.get("basis"))
        if not started:
            if not self.skeleton:
                self.err(where, "not assessed yet")
            return
        if is_control and not isinstance(item.get("applicable"), bool):
            self.err(where, "applicable must be true or false")
            return
        if is_control and item["applicable"] is False:
            if blank(item.get("justification")):
                self.err(where, "an excluded control needs a justification")
            self.basis(where, item.get("basis"))
            return
        need = ["current_state", "evidence_expected", "owner"] + (["justification"] if is_control else [])
        for k in need:
            if blank(item.get(k)):
                self.err(where, f"missing '{k}'")
        self.basis(where, item.get("basis"))
        if not is_level(item.get("maturity")):
            self.err(where, f"maturity must be an integer 0-5, got {item.get('maturity')!r}")
        if "target" in item and item["target"] is not None:
            if not is_level(item["target"]):
                self.err(where, "target must be an integer 0-5")
            elif item["target"] != core.DEFAULT_TARGET and blank(item.get("target_reason")):
                self.err(where, "a non-default target needs target_reason")
        if item.get("shortfall") and item["shortfall"] > 0 and blank(item.get("gap")):
            self.err(where, "maturity is below target, so 'gap' must say what is missing")
        if not blank(item.get("owner")):
            self.role(where, item.get("owner"))

    def controls(self):
        by_theme = {}
        for c in self.d["controls"]:
            by_theme.setdefault(c["_file"], []).append(c)
        for num, (theme, n) in core.THEMES.items():
            f = f"annex_a/{num}.yml"
            items = by_theme.get(f, [])
            expected = [f"{num}.{i}" for i in range(1, n + 1)]
            got = [str(c.get("id")) for c in items]
            if sorted(got) != sorted(expected) or len(got) != n:
                missing, extra = set(expected) - set(got), set(got) - set(expected)
                self.err(f, f"theme {num} must hold exactly {n} controls; missing {sorted(missing)}, "
                            f"extra {sorted(extra)}, total {len(got)}")
            if len(got) != len(set(got)):
                self.err(f, "duplicate control IDs")
            for c in items:
                w = f"{f} {c.get('id')}"
                if not isinstance(c.get("id"), str):
                    self.err(w, "control id must be a quoted string")
                if c.get("theme") != theme:
                    self.err(w, f"theme must be {theme}")
                if blank(c.get("title")):
                    self.err(w, "missing title")
                self.assessed_item(c, w, ASSESS_FIELDS_CONTROL, True)
        if len(self.d["controls"]) != 93:
            self.err("annex_a", f"expected 93 controls in total, found {len(self.d['controls'])}")

    def clauses(self):
        got = [str(c.get("id")) for c in self.d["clauses"]]
        if got != core.CLAUSE_IDS:
            self.err("clauses.yml", f"clauses must be exactly {core.CLAUSE_IDS} in order")
        for c in self.d["clauses"]:
            w = f"clauses.yml {c.get('id')}"
            if blank(c.get("title")):
                self.err(w, "missing title")
            self.assessed_item(c, w, ASSESS_FIELDS_CLAUSE, False)

    def risks(self):
        self.unique(self.d["risks"], "risks.yml", r"R-\d{2}")
        for r in self.d["risks"]:
            w = f"risks.yml {r.get('id')}"
            self.typed(w, r)
            for k in ["title", "assets", "threat", "vulnerability", "source", "plan", "impact_rationale"]:
                if blank(r.get(k)):
                    self.err(w, f"missing '{k}'")
            for a in r.get("assets") or []:
                if a not in self.assets:
                    self.err(w, f"asset {a!r} is not in the profile")
            src = r.get("source")
            if src != "profile" and src not in self.findings:
                self.err(w, f"source must be 'profile' or a pentest finding ID in the snapshot, got {src!r}")
            self.basis(w, r.get("basis"))
            if isinstance(src, str) and src.startswith("F-") and src not in (r.get("basis") or []):
                self.err(w, "a pentest-sourced risk must cite its finding in basis")
            for k in ["likelihood", "impact", "residual_likelihood", "residual_impact"]:
                if not is_level(r.get(k), 1, 5):
                    self.err(w, f"{k} must be an integer 1-5")
            if r.get("score") and r.get("residual_score") and r["residual_score"] > r["score"]:
                self.err(w, f"residual score {r['residual_score']} exceeds inherent score {r['score']}")
            if r.get("treatment") not in TREATMENTS:
                self.err(w, f"treatment must be one of {sorted(TREATMENTS)}")
            if (r.get("treatment") == "retain" and r.get("level") in {"High", "Critical"}
                    and blank(r.get("retain_rationale"))):
                self.err(w, "retaining a High or Critical risk needs retain_rationale (methodology 5.4)")
            self.control_refs(w, r.get("controls"))
            self.role(w, r.get("owner"))

    def dpdp(self):
        self.unique(self.d["dpdp"], "dpdp.yml", r"D-\d{2}")
        for o in self.d["dpdp"]:
            w = f"dpdp.yml {o.get('id')}"
            for k in ["obligation", "citation", "source_url", "verified_on", "status", "commencement", "acme_gap"]:
                if blank(o.get(k)):
                    self.err(w, f"missing '{k}'")
            if not str(o.get("source_url", "")).startswith("https://"):
                self.err(w, "source_url must be an https URL")
            self.date(w, o.get("verified_on"))
            if o.get("status") not in {"verified", "unverified"}:
                self.err(w, "status must be verified or unverified")
            self.basis(w, o.get("basis"))
            self.control_refs(w, o.get("controls"))

    def pentest(self):
        pt, w = self.d["pentest"], "pentest_findings.yml"
        if blank(pt.get("source_repo")):
            self.err(w, "missing source_repo")
        fs = pt.get("findings") or []
        if fs and not re.fullmatch(r"[0-9a-f]{7,40}", str(pt.get("source_commit") or "")):
            self.err(w, "source_commit (hex commit hash of the pentest repo) is required once findings exist")
        self.unique(fs, w, r"F-\d{2}")
        for f in fs:
            fw = f"{w} {f.get('id')}"
            if blank(f.get("title")):
                self.err(fw, "missing title")
            if f.get("severity") not in FINDING_SEVERITIES:
                self.err(fw, f"severity must be one of {sorted(FINDING_SEVERITIES)}")
            if f.get("asset") not in self.assets:
                self.err(fw, f"asset {f.get('asset')!r} is not in the profile")
            if f.get("discovery") not in DISCOVERY:
                self.err(fw, f"discovery must be one of {sorted(DISCOVERY)}")

    def roadmap(self):
        self.unique(self.d["roadmap"], "roadmap.yml", r"RM-\d{2}")
        # Controls by ID ("8.3"), clauses with a "cl." prefix ("cl.8.3"), because the numbers overlap.
        # A control or clause target must actually be a gap.
        gaps = {c["id"] for c in self.d["controls"] if c.get("severity")}
        gaps |= {"cl." + c["id"] for c in self.d["clauses"] if c.get("severity")}
        targets = gaps | self.risk_ids | self.dpdp_ids
        if self.d["roadmap"] or not self.skeleton:
            covered = {a for it in self.d["roadmap"] for a in it.get("addresses") or []}
            for r in self.d["risks"]:
                if r.get("level") in ("High", "Critical") and r.get("id") not in covered:
                    self.err("roadmap.yml", f"{r.get('id')} ({r.get('level')} inherent) is not addressed by any item")
        for it in self.d["roadmap"]:
            w = f"roadmap.yml {it.get('id')}"
            if it.get("window") not in {30, 60, 90}:
                self.err(w, "window must be 30, 60 or 90")
            if blank(it.get("action")):
                self.err(w, "missing action")
            self.role(w, it.get("owner"))
            if blank(it.get("addresses")):
                self.err(w, "addresses must list at least one control gap, clause gap (cl.N), R-NN or D-NN")
            for a in it.get("addresses") or []:
                if not isinstance(a, str) or a not in targets:
                    self.err(w, f"addresses {a!r} is not a control gap, clause gap (cl.N), R-NN or D-NN")

    def tprm(self):
        tiers = {"critical", "high", "medium", "low"}
        self.unique(self.d["tprm"], "tprm.yml", r"Q-\d{2}")
        for s in self.d["tprm"]:
            w = f"tprm.yml {s.get('id')}"
            if blank(s.get("title")) or blank(s.get("questions")):
                self.err(w, "needs title and questions")
            self.control_refs(w, s.get("controls"))
            for q in s.get("questions") or []:
                if blank(q.get("id")) or blank(q.get("text")) or blank(q.get("evidence")):
                    self.err(w, f"question {q.get('id')!r} needs id, text and evidence")
                if blank(q.get("tiers")) or not set(q.get("tiers") or []) <= tiers:
                    self.err(w, f"question {q.get('id')!r} needs tiers from {sorted(tiers)}")
                for v in q.get("applies_to") or []:
                    if v not in self.vendors:
                        self.err(w, f"question {q.get('id')!r} applies_to {v!r} is not a supplier in the profile")
        if self.d["tprm"]:
            # vendor_tiers must list every supplier exactly once, under its criticality in the profile
            vt = self.d.get("tprm_meta", {}).get("vendor_tiers") or {}
            listed = {}
            for tier, vs in vt.items():
                if tier not in tiers:
                    self.err("tprm.yml vendor_tiers", f"unknown tier {tier!r}")
                for v in vs or []:
                    if v in listed:
                        self.err("tprm.yml vendor_tiers", f"{v} listed twice")
                    listed[v] = tier
            for v in self.d["profile"].get("vendors") or []:
                if listed.get(v["id"]) != v.get("criticality"):
                    self.err("tprm.yml vendor_tiers",
                             f"{v['id']} must be under '{v.get('criticality')}' (profile), found {listed.get(v['id'])!r}")
            for v in set(listed) - self.vendors:
                self.err("tprm.yml vendor_tiers", f"{v} is not a supplier in the profile")

    def readme(self):
        path = self.root / "README.md"
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        block = core.readme_counts_block(text)
        want = core.counts_markdown(core.counts(self.d))
        if block is None:
            self.err("README.md", "counts block markers not found")
        elif block.replace("\r\n", "\n") != want:
            self.err("README.md", "counts block is out of date; run py -3.10 build/build.py")

    def run(self) -> list[str]:
        for step in [self.profile, self.controls, self.clauses, self.risks, self.dpdp, self.pentest,
                     self.roadmap, self.tprm, self.readme]:
            step()
        return self.errors


def validate(data: dict, skeleton: bool = False, root: Path = core.ROOT) -> list[str]:
    return Checker(core.enrich(data), skeleton, root).run()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skeleton", action="store_true", help="allow items that are entirely unassessed")
    a = ap.parse_args()
    data = core.enrich(core.load())
    errors = validate(data, a.skeleton)
    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for e in errors:
            print("  " + e)
        sys.exit(1)
    c = core.counts(data)
    print(f"OK ({'skeleton' if a.skeleton else 'strict'}): {c['annex_a_controls']} controls "
          f"({c['controls_assessed']} assessed), {c['clauses']} clauses, {c['risks']} risks, "
          f"{c['dpdp_obligations']} DPDP obligations")


if __name__ == "__main__":
    main()
