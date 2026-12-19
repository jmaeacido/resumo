# Resumo — AI Career Intelligence Agent

**Summary**  
See how your resume reads, compare your evidence with a specific role and leave with prioritized edits and a professional report you can keep.

## What it does

- Score resume quality across seven weighted categories and show the signals behind each score.
- Compare your experience with required and preferred qualifications in a job description.
- Rewrite summaries and bullets using only experience you can substantiate.
- Rank supplied opportunities, flag missing details and group duplicate listings.
- Export a reviewed assessment as Markdown, JSON, printable HTML or a local PDF.

## About this skill

A resume can mention the right tools while leaving the most important qualification unclear. Resumo shows you which words and sections affect your baseline score, then asks your agent to read the evidence behind them.

**How it works.** Provide a resume and, for a match, the vacancy text. Your agent checks the score, identifies strengths and unresolved requirements, and gives you the next edits in priority order.

**Frameworks and tools.** Resumo uses its own weighted quality and job-match rubrics with local Python scripts. The agent verifies short quotations and explains transferable experience.

**Why use it.** The same extracted text produces repeatable scores. A required credential can be highlighted even when the aggregate match looks good. You can inspect a suggested rewrite alongside the words that support it.

**Use cases.** Prepare a first resume from coursework, tailor an experienced resume to a vacancy, or compare several remote or freelance opportunities.

**Known limitations.** The English-language heuristics estimate readability and lexical alignment. They cannot reproduce an employer's ATS decision, certify qualifications, or verify an opening is still active. Scanned PDFs need local OCR. Live search depends on a verified connector and separately approved tool pricing. This release includes offline listing comparison.

## Who it's for

| Buyer | Benefit | Try asking |
|---|---|---|
| Graduates and job seekers | Turn projects and volunteering into truthful experience bullets | Score my resume and improve my opening summary. |
| Career professionals and developers | Identify required skills with weak evidence | Compare my resume with this developer role. |
| Remote workers and freelancers | Compare listings with work and location preferences | Rank these remote contracts and flag unclear location restrictions. |
| Career coaches | Prepare a repeatable review to discuss with a client | Give me a printable assessment with source evidence. |

## Technical details and privacy

Accepts pasted text, UTF-8 TXT or Markdown, DOCX body text and text PDFs. Requires a host agent that can execute Python 3.9+ locally. PDF extraction uses local pdftotext. PDF generation uses local LibreOffice or browser printing. Core scoring needs no provider keys or Resumo account. The scripts have no telemetry. Your agent's own processing and retention settings apply. Search preferences may be shared only within an authorized discovery workflow. The full resume stays out of provider queries.

## Seller fields

Suggested one-time price USD 9.99, subject to owner approval. Primary category HR & Recruiting. Tags: resume review, job match, ATS, career coaching, resume tailoring. Release 1.0.0. Use the synthetic request and full result in example.md for the demonstration.
