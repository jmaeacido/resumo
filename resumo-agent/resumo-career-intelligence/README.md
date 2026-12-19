# Resumo Agent Edition 1.0.1

On Agensi, connect your agent to Agensi MCP, sign in, acquire access and request the skill in chat. The marketplace supplies the instructions and local script to the agent. No Resumo login or provider key is needed for scoring.

For a creator-owned or separately authorized local copy, extract the release ZIP into a directory named `resumo-career-intelligence` in the agent's configured skills directory. Start a fresh session or point the agent directly to SKILL.md. Make Python 3.9+ available as python3 (on Windows use the Python launcher). Use a Python and converter installation receiving security updates from its vendor. No pip install is required.

Try “Score my resume and give me the two changes that matter most,” “Compare my CV with this job description and flag missing required qualifications,” or “Rewrite my summary for this role using only my documented experience.”

To use the numeric baseline directly, open a terminal in a private directory containing your inputs. Replace SCRIPT with the full path to scripts/resumo.py. Filenames passed as inputs/outputs must be plain names within that directory.

```sh
python3 -I SCRIPT resume resume.txt
python3 -I SCRIPT job resume.docx --job vacancy.txt --format html --out assessment.html
python3 -I SCRIPT job resume.docx --job vacancy.txt --review review.json --format pdf --out reviewed.pdf
```

TXT and Markdown must be UTF-8. DOCX reads body paragraphs. Text PDFs require local Poppler pdftotext. For scanned documents provide a local OCR transcript. PDF output requires LibreOffice or printing the HTML report in a browser. Numeric heuristics use an English vocabulary. The host agent adds contextual review and verifies source quotations. A supplied job description is sufficient for a job match. Discovery can rank supplied listings offline.

The script reads only the named input files, keeps temporary conversions local and writes a report only at your request. Output and short source quotations may contain sensitive information. Your agent provider's processing and retention settings also apply. The skill has no telemetry, backend or account history.
