#!/usr/bin/env python3
"""Python runner and input validator for pro-ats-resume-impact-rewriter."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "476",
  "slug": "pro-ats-resume-impact-rewriter",
  "title": "Rewriting Resumes for ATS Parsing and Quantified Impact Bullets",
  "description": "Rewrites resumes to pass Applicant Tracking Systems (ATS) cleanly and transforms passive job duties into quantified, outcome-driven achievement bullets tailored to target roles.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Current Resume Text",
      "detail": "Full plain-text or markdown copy of the candidate's existing resume or CV."
    },
    {
      "field": "Target Job Description",
      "detail": "Complete posting text for the target role, including required skills, seniority level, and responsibilities."
    },
    {
      "field": "Metrics & Context Inventory",
      "detail": "Available numbers, team sizes, budgets, latency/revenue deltas, or user counts (or approximations to confirm)."
    },
    {
      "field": "Target Region & Length Constraint",
      "detail": "Preferred format standard (e.g., 1-page US tech, 2-page senior/executive) and whether a summary is desired."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit ATS Structural & Parsing Hygiene",
      "actions": [
        "Scan the current resume for ATS-breaking elements such as multi-column tables, text boxes, icons, skill bars, or critical info trapped in headers/footers.",
        "Standardize section titles to universally parsed names: Summary, Experience, Skills, Education, and Certifications."
      ]
    },
    {
      "stepTitle": "Extract Target Keyword & Competency Matrix",
      "actions": [
        "Parse the target job description into hard skills, tools/frameworks, domain concepts, and leadership/scope signals.",
        "Cross-reference extracted keywords against the candidate's actual background to build a verified inclusion list and flag genuine gaps."
      ]
    },
    {
      "stepTitle": "Rewrite Experience Bullets Using the XYZ Formula",
      "actions": [
        "Replace passive phrases ('Responsible for', 'Helped with') with high-agency action verbs (Architected, Automated, Reduced, Scaled).",
        "Structure each bullet as: 'Accomplished [X] as measured by [Y], by doing [Z]', keeping each bullet concise at 1-2 lines."
      ]
    },
    {
      "stepTitle": "Calibrate Summary and Skills Taxonomy",
      "actions": [
        "Draft a 2-3 line targeted summary stating years of experience, core domain, and 1-2 headline achievements matching the role.",
        "Group the Skills section into logical categories (Languages, Cloud/Infra, Product/Data) for rapid recruiter and ATS matching."
      ]
    },
    {
      "stepTitle": "Run Final Density, Truthfulness, and Readability Check",
      "actions": [
        "Verify that no fabricated metrics or unverified skills were introduced during rewriting, marking any estimates for user confirmation.",
        "Check tense consistency (present tense for current role, past tense for prior roles) and uniform date/location formatting."
      ]
    }
  ],
  "rules": [
    "XYZ Impact Formula: [Action Verb] + [Measurable Outcome / % / $ / Time Saved] + [Method / Tool / Scale].",
    "Bullet Budget Rule: 3-5 bullets for recent/relevant roles, 1-2 bullets for older (>7 years) or less relevant roles.",
    "Acronym Dual-Listing Rule: Write both full term and acronym on first mention (e.g., 'Continuous Integration and Continuous Deployment (CI/CD)') so exact-match ATS queries hit either form.",
    "Zero-Fabrication Guardrail: Never invent percentages or dollar figures; if metrics are missing, insert bracketed prompts like '[X%]' for the user to supply."
  ],
  "pitfalls": [
    "Stuffing keywords in white text or unreadable blocks, which modern ATS platforms flag as spam.",
    "Using vague qualifiers ('significantly improved', 'many users') instead of concrete scope or before/after baselines.",
    "Listing every technology ever touched in a flat 40-item comma list without context or proficiency grouping.",
    "Exceeding 2 pages for mid-level roles by keeping irrelevant early-career part-time jobs in full detail."
  ],
  "checklist": [
    "ATS-clean single-column Markdown/plain-text resume ready for copy-paste into DOCX or LaTeX templates.",
    "Keyword coverage report mapping target JD requirements to exact resume locations.",
    "Before-and-after bullet comparison table highlighting quantified impact upgrades.",
    "List of bracketed metric prompts for any claims needing user-confirmed numbers."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
