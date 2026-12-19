# Repository audit

Baseline a2a5486 on master, initially clean. No applicable AGENTS.md found. Inspection covered tracked source, manifests, lockfiles and test inventory. Production environment, logs and customer records were excluded.

| Source | Finding and disposition |
|---|---|
| routes/web.php, Dashboard.tsx, ResultsPanel.tsx | Inertia/React form sends text, upload and optional job description to Laravel. Results expose scores, metrics, insights and resume drafts. Keep the report concepts. Drop the browser session, form and history. |
| AnalyzeController, ResumeAnalysisService | Validates mode, 10 MiB upload and presence of text/job description. Calls heuristic then Groq then Ollama. Persists ResumeReport and returns source text. Replace persistence and remote model calls with a local script and host review. |
| DocumentExtractor | Smalot extracts PDF text, ZIP/XML reads the DOCX body, TXT is read directly. Extraction loses original page layout. Retain format coverage with bounded local readers. |
| HeuristicScorer | Two weighted category sets, eight section signals, literal skill substrings, frequency-ranked keywords, bounded integer category and overall scores. Keep numeric behavior. Years and phone numbers count as numeric tokens. “JavaScript” can trigger “java”. These signals alone cannot establish proficiency. |
| GroqScorer, OllamaScorer, resources/js/types/analysis.ts | Baseline score context plus truncated source sent to models. JSON lists for insights and keywords, optional structured resume sections in Groq. Merge filters prose. Local edition grounds semantic observations in source quotes. |
| HeuristicScorer::recommendedResume, CareerToolkitService | Web fallback can merge missing keywords into skills and supply hypothetical experience. Omit generated claims, inferred roles and stock achievements. Retain the edit-and-review workflow. |
| ReportController, ReportRenderer, RecommendedResumeRenderer | Escaped HTML, local Dompdf with remote loading disabled, text/HTML drafts. Replicate report sections with independent text renderers and optional local PDF conversion. |
| ResumeReport, User, CareerWorkspace, AuthorizesReportAccess, routes/auth.php | Account ownership, guest tokens, CSRF, throttling and daily limits protect shared web resources. Agent has no shared database, auth endpoints or account. |
| ButlerChat, CareerWorkspace.tsx, legacy/ | Conversational assistant, persistent career workspace, interview/cover letter tools and archived PHP stack are outside the standalone scoring dependency chain. |
| tests/, README.md | Laravel tests focus on authentication, profile and starter examples. No heuristic parity suite found. Readme describes backend setup and labels project MIT. |

Composer also declares MIT. No tracked root LICENSE or separate copyright notice was found. Composer runtime lock licenses include MIT, BSD, Apache, LGPL and multi-license entries. npm lock entries include MIT, Apache, ISC, MPL, BSD, CC-BY and 0BSD. No package from either dependency tree ships. The numeric rubric and English vocabularies are visible to anyone receiving the scripts. Keep private provider prompts, credentials, deployment values, web UI and fixtures from real people out of the archive. Proposed terms apply to new edition materials subject to prior grants. Owner must confirm rights before sale.
