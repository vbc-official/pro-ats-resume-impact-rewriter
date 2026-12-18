import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
