---
name: pro-ats-resume-impact-rewriter
description: >-
  Use when: Tailoring a master resume to a specific job description to maximize ATS keyword alignment and recruiter readability. Rewrites resumes to pass Applicant Tracking Systems (ATS) cleanly and transforms passive job duties into quantified, outcome-driven achievement bullets tailored to target roles. Produces: ATS-clean single-column Markdown/plain-text resume ready for copy-paste into DOCX or LaTeX templates. | Kích hoạt khi cần: Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động - Tối ưu hóa CV để vượt qua bộ lọc ATS chuẩn xác và biến mô tả công việc thụ động thành các thành tựu định lượng theo kết quả, may đo cho từng vị trí ứng tuyển..
---

# Rewriting Resumes for ATS Parsing and Quantified Impact Bullets (Viết lại CV vượt qua hệ thống ATS với gạch đầu dòng định lượng tác động)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-ats-resume-impact-rewriter`
> **VI Summary:** Tối ưu hóa CV để vượt qua bộ lọc ATS chuẩn xác và biến mô tả công việc thụ động thành các thành tựu định lượng theo kết quả, may đo cho từng vị trí ứng tuyển.

## 1. When to Use / Khi nào kích hoạt
- Tailoring a master resume to a specific job description to maximize ATS keyword alignment and recruiter readability.
- Converting duty-based experience bullets ('Responsible for...') into measurable impact statements with metrics and scope.
- Auditing resume formatting to eliminate tables, multi-column layouts, headers/footers, or graphics that break ATS parsers.
- Preparing an executive summary or career transition resume that foregrounds transferable outcomes.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Parseability First: Single-column layout, standard section headings, and clean Unicode text ensure 100% ATS extraction accuracy.
- Impact Over Duties: Every bullet must answer 'What changed because of your work?' using the Google XYZ or STAR-M formula.
- Truthful Keyword Alignment: Mirror exact role terminology from the target job description only where genuine experience exists.
- Scannability in 6 Seconds: Lead with strong past-tense action verbs and place key metrics near the front of each bullet.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Resume Text** | Full plain-text or markdown copy of the candidate's existing resume or CV. |
| **Target Job Description** | Complete posting text for the target role, including required skills, seniority level, and responsibilities. |
| **Metrics & Context Inventory** | Available numbers, team sizes, budgets, latency/revenue deltas, or user counts (or approximations to confirm). |
| **Target Region & Length Constraint** | Preferred format standard (e.g., 1-page US tech, 2-page senior/executive) and whether a summary is desired. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- XYZ Impact Formula: [Action Verb] + [Measurable Outcome / % / $ / Time Saved] + [Method / Tool / Scale].
- Bullet Budget Rule: 3-5 bullets for recent/relevant roles, 1-2 bullets for older (>7 years) or less relevant roles.
- Acronym Dual-Listing Rule: Write both full term and acronym on first mention (e.g., 'Continuous Integration and Continuous Deployment (CI/CD)') so exact-match ATS queries hit either form.
- Zero-Fabrication Guardrail: Never invent percentages or dollar figures; if metrics are missing, insert bracketed prompts like '[X%]' for the user to supply.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
