# Agensi submission checklist

| Check | Release disposition |
|---|---|
| Product and delivery | One standalone skill, a seller-uploaded ZIP with root SKILL.md. Buyers load paid skills through Agensi MCP. Local extraction instructions apply to separately authorized copies. [Seller overview](https://www.agensi.io/sell) · [Delivery and ownership](https://www.agensi.io/docs/protect-your-work) |
| Format and portability | Name matches the installation directory. Name and description use valid YAML. References resolve from the ZIP. Each script runs independently from a temporary file. [Agent Skills specification](https://agentskills.io/specification) |
| Size and contents | Builder checks website caps of 50 MB and 1,000 files. One skill, nine short text files, no bundled dependencies, binary assets or external script data. Both scripts under 20 KB. Well within the 200 companion-text-file and six-million-character delivery limits. [Packaging rules](https://www.agensi.io/docs/packaging) |
| Listings | Proposed title under 60 characters, summary under 300, five action-led features, buyer-facing copy without off-site links. Title uniqueness, package duplicate check and review result depend on the live form. [Submission form requirements](https://www.agensi.io/docs/submit-on-the-website) |
| Optional tools | Official catalog lists Indeed Search jobs at a starting $0.13/call. No authenticated identifier, complete input/output schemas or binding per-call quote were verified here. No Indeed, Google Jobs or YC adapter or default selection. Only use the runtime discovery procedure when all details are visible, authorized and approved. Scoring remains local. [Tools catalog](https://www.agensi.io/tools) · [Indeed pricing](https://www.agensi.io/tools/indeed) · [Skill integration guide](https://www.agensi.io/docs/skills-that-use-tools) |
| Rights and buyer terms | Original README and Composer manifest say MIT. Proposed edition terms preserve prior grants, original ownership and Agensi delivery terms. Seller verifies rights, notices, confidential material and final license before sale. No independent commercial legal clearance obtained. [Ownership and buyer licence](https://www.agensi.io/docs/protect-your-work) · [Terms](https://www.agensi.io/terms) |
| Live checks | Seller account, payout setup, actual upload, scans, buyer entitlement, tool availability and publication require an authorized marketplace session. |

## Website submission

1. Owner reviews LICENSE and the visible rubrics/scripts, confirms the seller has distribution rights, and approves final pricing and terms. If approved terms change any packaged file, rebuild and rerun the suite.
2. In the resumo-agent directory run `python3 -m unittest discover -s tests -v` and `python3 packaging/build.py`. Verify the checksum from the dist directory with `sha256sum -c resumo-agent-v1.0.0.zip.sha256` or the platform equivalent.
3. With explicit authorization, sign into the seller account, connect the payout method for a paid listing, then open the [submission form](https://www.agensi.io/dashboard/submit). Upload only the versioned ZIP. Keep the checksum and audit in release records.
4. Copy buyer-facing fields from listing.md. Choose HR & Recruiting, one-time pricing and the owner-approved amount. Review detected file/local-execution permissions. Leave external tools empty for this release. Remove any automatically added provider that has no verified contract.
5. Inspect desktop and mobile previews, licensing, limitations, example and permissions. Resolve form validation and duplicate-name checks. Submit for review only with explicit authorization. Record the review outcome before advertising availability.

[Agensi documentation](https://www.agensi.io/docs)
