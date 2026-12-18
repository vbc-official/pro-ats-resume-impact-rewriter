# Rewriting Resumes for ATS Parsing and Quantified Impact Bullets (Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-ats-resume-impact-rewriter` | **License:** MIT

- **EN:** Rewrites resumes to pass Applicant Tracking Systems (ATS) cleanly and transforms passive job duties into quantified, outcome-driven achievement bullets tailored to target roles.
- **VI:** **Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động** - Tối ưu hóa CV để vượt qua bộ lọc ATS chuẩn xác và biến mô tả công việc thụ động thành các thành tựu định lượng theo kết quả, may đo cho từng vị trí ứng tuyển.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Rewriting Resumes for ATS Parsing and Quantified Impact Bullets** (**Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Tailoring a master resume to a specific job description to maximize ATS keyword alignment and recruiter readability.
- Converting duty-based experience bullets ('Responsible for...') into measurable impact statements with metrics and scope.
- Auditing resume formatting to eliminate tables, multi-column layouts, headers/footers, or graphics that break ATS parsers.
- Preparing an executive summary or career transition resume that foregrounds transferable outcomes.

**Sample Prompts (EN / VI):**
- *"Use `pro-ats-resume-impact-rewriter` to execute Rewriting Resumes for ATS Parsing and Quantified Impact Bullets for my current project."*
- *"Áp dụng skill `pro-ats-resume-impact-rewriter` (Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Rewriting Resumes for ATS Parsing and Quantified Impact Bullets."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Parseability First: Single-column layout, standard section headings, and clean Unicode text ensure 100% ATS extraction accuracy.
- Impact Over Duties: Every bullet must answer 'What changed because of your work?' using the Google XYZ or STAR-M formula.
- Truthful Keyword Alignment: Mirror exact role terminology from the target job description only where genuine experience exists.
- Scannability in 6 Seconds: Lead with strong past-tense action verbs and place key metrics near the front of each bullet.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Resume Text** | Full plain-text or markdown copy of the candidate's existing resume or CV. |
| **Target Job Description** | Complete posting text for the target role, including required skills, seniority level, and responsibilities. |
| **Metrics & Context Inventory** | Available numbers, team sizes, budgets, latency/revenue deltas, or user counts (or approximations to confirm). |
| **Target Region & Length Constraint** | Preferred format standard (e.g., 1-page US tech, 2-page senior/executive) and whether a summary is desired. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Current Resume Text": "<Full plain-text or markdown copy of the candidat>",
  "Target Job Description": "<Complete posting text for the target role, inclu>",
  "Metrics & Context Inventory": "<Available numbers, team sizes, budgets, latency/>",
  "Target Region & Length Constraint": "<Preferred format standard (e.g., 1-page US tech,>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit ATS Structural & Parsing Hygiene
  - Scan the current resume for ATS-breaking elements such as multi-column tables, text boxes, icons, skill bars, or critical info trapped in headers/footers.
  - Standardize section titles to universally parsed names: Summary, Experience, Skills, Education, and Certifications.

### Step 2: Extract Target Keyword & Competency Matrix
  - Parse the target job description into hard skills, tools/frameworks, domain concepts, and leadership/scope signals.
  - Cross-reference extracted keywords against the candidate's actual background to build a verified inclusion list and flag genuine gaps.

### Step 3: Rewrite Experience Bullets Using the XYZ Formula
  - Replace passive phrases ('Responsible for', 'Helped with') with high-agency action verbs (Architected, Automated, Reduced, Scaled).
  - Structure each bullet as: 'Accomplished [X] as measured by [Y], by doing [Z]', keeping each bullet concise at 1-2 lines.

### Step 4: Calibrate Summary and Skills Taxonomy
  - Draft a 2-3 line targeted summary stating years of experience, core domain, and 1-2 headline achievements matching the role.
  - Group the Skills section into logical categories (Languages, Cloud/Infra, Product/Data) for rapid recruiter and ATS matching.

### Step 5: Run Final Density, Truthfulness, and Readability Check
  - Verify that no fabricated metrics or unverified skills were introduced during rewriting, marking any estimates for user confirmation.
  - Check tense consistency (present tense for current role, past tense for prior roles) and uniform date/location formatting.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- XYZ Impact Formula: [Action Verb] + [Measurable Outcome / % / $ / Time Saved] + [Method / Tool / Scale].
- Bullet Budget Rule: 3-5 bullets for recent/relevant roles, 1-2 bullets for older (>7 years) or less relevant roles.
- Acronym Dual-Listing Rule: Write both full term and acronym on first mention (e.g., 'Continuous Integration and Continuous Deployment (CI/CD)') so exact-match ATS queries hit either form.
- Zero-Fabrication Guardrail: Never invent percentages or dollar figures; if metrics are missing, insert bracketed prompts like '[X%]' for the user to supply.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Stuffing keywords in white text or unreadable blocks, which modern ATS platforms flag as spam.
- [!] Using vague qualifiers ('significantly improved', 'many users') instead of concrete scope or before/after baselines.
- [!] Listing every technology ever touched in a flat 40-item comma list without context or proficiency grouping.
- [!] Exceeding 2 pages for mid-level roles by keeping irrelevant early-career part-time jobs in full detail.

### Verification Checklist
- [ ] ATS-clean single-column Markdown/plain-text resume ready for copy-paste into DOCX or LaTeX templates.
- [ ] Keyword coverage report mapping target JD requirements to exact resume locations.
- [ ] Before-and-after bullet comparison table highlighting quantified impact upgrades.
- [ ] List of bracketed metric prompts for any claims needing user-confirmed numbers.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-ats-resume-impact-rewriter.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-ats-resume-impact-rewriter` (Windows) or `~/.gemini/config/plugins/pro-ats-resume-impact-rewriter` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-ats-resume-impact-rewriter/` into `.agents/skills/pro-ats-resume-impact-rewriter` or `.claude/skills/pro-ats-resume-impact-rewriter`.

### Repository Layout / Cấu trúc tệp
```text
pro-ats-resume-impact-rewriter/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-ats-resume-impact-rewriter/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
