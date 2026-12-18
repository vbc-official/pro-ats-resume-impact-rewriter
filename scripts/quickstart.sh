#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="476"
SKILL_SLUG="pro-ats-resume-impact-rewriter"
REPO_URL="https://github.com/vbc-official/pro-ats-resume-impact-rewriter.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Current Resume Text" "Full plain-text or markdown copy of the candidate's existing resume or CV."
  printf '  - %s: %s\n' "Target Job Description" "Complete posting text for the target role, including required skills, seniority level, and responsibilities."
  printf '  - %s: %s\n' "Metrics & Context Inventory" "Available numbers, team sizes, budgets, latency/revenue deltas, or user counts (or approximations to confirm)."
  printf '  - %s: %s\n' "Target Region & Length Constraint" "Preferred format standard (e.g., 1-page US tech, 2-page senior/executive) and whether a summary is desired."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] ATS-clean single-column Markdown/plain-text resume ready for copy-paste into DOCX or LaTeX templates."
  printf '%s\n' "2. [ ] Keyword coverage report mapping target JD requirements to exact resume locations."
  printf '%s\n' "3. [ ] Before-and-after bullet comparison table highlighting quantified impact upgrades."
  printf '%s\n' "4. [ ] List of bracketed metric prompts for any claims needing user-confirmed numbers."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
