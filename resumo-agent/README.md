# Resumo Agent Edition

The portable skill is in [resumo-career-intelligence](resumo-career-intelligence/SKILL.md). For buyer setup, local use and CLI examples, read the [installation guide](resumo-career-intelligence/README.md).

From this directory:

```sh
python3 -m unittest discover -s tests -v
python3 packaging/build.py
```

The build writes the versioned ZIP and SHA-256 file to dist. The runtime needs only Python 3.9+ for plain text and DOCX scoring. Local PDF tests need pdftotext and LibreOffice. The PHP parity test also needs the adjacent original app/Services/HeuristicScorer.php and PHP CLI with mbstring. In a separate checkout the remaining suite runs independently.

Read the [audit](docs/audit.md), [implementation plan](docs/plan.md), [security review](docs/security.md), [release results](docs/release.md), [listing](docs/listing.md) and [submission checklist](docs/marketplace.md).

The current submission candidate is v1.0.1. The [independent pre-release audit](docs/pre-release-audit.md) and [owner approval checklist](docs/release-approval-checklist.md) supersede the v1.0.0 release record for submission decisions.
