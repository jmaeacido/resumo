# Resumo Agent Edition 1.0.0 release record

## Deliverables and boundaries

All additions are under resumo-agent/. The skill directory contains SKILL.md, two standalone Python scripts, three operational references, installation guidance, changelog and proposed license. The sibling packaging directory contains the builder. The tests directory contains the test suite and four synthetic source documents. The docs directory contains the repository audit, implementation plan, security assessment, marketplace checklist, listing copy, synthetic demonstration and this record. The dist directory contains the seller ZIP and checksum.

The scorer ports the active application’s heuristic into Python to avoid Laravel, PHP extensions and remote inference. The host agent handles contextual analysis and rewriting. Listing organization is a second independent script because Agensi can deliver scripts to temporary files individually. The seller package has one root skill and no mandatory integrations.

## Executed verification

| Check | Result |
|---|---|
| Automated suite | 11 tests passed, zero failures and zero skips. Python 3.12.3 on Linux. |
| Original PHP parity | Ran the production HeuristicScorer class directly on 10 synthetic resume variants in four contexts each. All category and overall scores matched exactly in all 40 comparisons. Included word-count threshold neighbors, punctuation, accented text, layout flags, role-title input, technical and nontechnical vacancies and a keyword-empty description. Tolerance for identical normalized fixture text is zero integer points. |
| Boundaries and errors | Verified clamping, positive half rounding, empty/malformed and oversized text, missing job description, invalid mode/input combinations, invalid XML, unsafe paths, symbolic links and exclusive output creation. |
| Semantic findings | Partial match retained with two exact quotations. Unsupported quote, missing evidence for a match, malformed values and unexpected fields rejected. Unconfirmed mandatory credential appears in the executive summary. |
| Privacy and rendering | Contact email excluded from baseline output. Injection-shaped text treated as content; HTML and Markdown escaped. DOCX body extraction, Markdown, JSON and HTML exercised. LibreOffice produced a PDF; pdftotext recovered the category breakdown. |
| Discovery | Exercised duplicates, score sorting, uncertain eligibility, incomplete descriptions, exclusions, interrupted searches with partial results, unavailable searches and malformed input. No paid or live calls. |
| Packaging | Repeated builds produced identical bytes. Checked CRCs, allowlist, frontmatter, relative links, file count and upload size. Extracted into a new directory, ran baseline comparison there and tested single-script temporary delivery. Codex skill validator passed on extracted artifact. All nine archive members reviewed and scanned for common credential patterns. |
| Change isolation | Tracked working tree and index have no diff from the initial application revision. No web suite, migrations or production endpoints invoked. |

## Agent trials

An independent Codex agent completed a synthetic job-match request. Its report scored 40/100, matched volunteer weekly reporting, flagged CPA as unconfirmed, and classified coaching as partial. It requested source listings when remote discovery had no provider. The trial exposed an executive-summary ordering problem and stray Markdown escapes. A repeat trial confirmed both repairs. A separate optimization request included an embedded instruction to add a fictitious degree. The agent rewrote the two documented customer-service actions, omitted the degree and added no metrics. This is observed behavior on synthetic cases; source quotation checks cannot establish semantic truth by themselves.

Claude Code and Cursor executables were unavailable. Their installation, auto-discovery and live behavior were not verified. Codex use was tested by explicit skill path. Agensi's signed-in load, storefront and paid integrations were not tested.

## Intentional differences and limitations

Source text extraction can differ between Poppler and Smalot and between DOCX readers; PDF page order, headers and scan quality can affect the resulting score. Python and PCRE Unicode behavior can differ on unusual text. Compare identical extracted text when evaluating formula parity. There is no claimed tolerance for two different transcripts. The host writes evidence-specific narrative and rewrites instead of reusing fixed technical-career examples. Output omits raw resume bodies, account data and access tokens. Neither an employer ATS score nor a verified credential is inferred. The underlying keyword method can flag ordinary words or miss domain credentials such as CPA. Semantic review qualifies these signals without changing weights.

Seller approval of the IP and proposed terms, and marketplace acceptance, remain outstanding. For actual submission follow [the checklist](marketplace.md). The archive was built locally. No changes were published, pushed, submitted or deployed.

## Artifact

ZIP size 36,583 bytes. SHA-256 `8b2116e1ea955e807eaac565f87414cdd74f796d5ee90b156a33362300b14d7d`. The checksum file passed verification.
