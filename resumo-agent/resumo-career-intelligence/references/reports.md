# Report export

For reviewed assessments, create a private UTF-8 JSON array. Each finding has exactly these string fields. Keep quotes short, contiguous and on a single line.

```json
[{"kind":"requirement","priority":"high","status":"partial","text":"Required: reporting automation. SQL reporting is documented, but automation is unconfirmed.","resume_quote":"Prepared SQL reports","job_quote":"Automate reporting workflows"}]
```

Kinds are strength, weakness, recommendation, optimization and requirement. Use high, medium or low priority. Requirements need job evidence and matched, partial or unconfirmed status. Only unconfirmed requirements may omit the resume quote (use an empty string). Other findings use observed status and may leave job_quote empty. Semantically verify the relationship as well as the wording. The script checks exact quote presence, not entailment.

Repeat the same scoring command with `--review review.json --format md --out assessment.md`. Supported formats are json, md, html and pdf. JSON includes mode, overall, categories with score/weight/evidence, summary, signals, highest/lowest category, baseline recommendations, prioritized findings and disclaimer. HTML is self-contained. Local PDF export needs LibreOffice; otherwise export HTML and use a local browser's Print / Save as PDF. Use a fresh filename. Remove agent-created temporary inputs and review files after delivery unless the user asks to retain them. Retain user originals.

For a discovery report include filters, source URLs, date checked, exclusions, missing data and ranked results. For an optimization-only request return the before/after edits with evidence. A numeric assessment is optional for these requests.
