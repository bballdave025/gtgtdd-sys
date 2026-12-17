*BEGIN: Context Document Header*

# CONTEXT DOCUMENT — Continuation

## Project

**Name:** jobhunt — Job Hunt kamMA (main)

**Description:** Maintain the job-search conductor across applications, company research, evidence-grounded résumé/cover-letter preparation, interview preparation, and bounded portfolio work. Optimize for suitable long-term employment, while keeping application execution distinct from research and portfolio development.

---

## Continuation Metadata

**Prepared at:** 1797465160_2026-12-16T18:52:40-0500

Boston time per context_documents README; corresponding Mountain time 2026-12-16T16:52:40-07:00.

**Continued from chat:** Job_hunt_2026_01.5.1-main_begin2026-12-12T094151-0700 (main lineage; exact title of the Dec 16 material-preparation chat not recovered)

**Also involving:**

- 20261216T10:45 Submit LlamaIndex application (company research/application)
- 20261216T12:06 LlamaIndex Analysis and Summary (source policy correction)
- Job_hunt_2026_01.5.2-jobhunt-klasprep_begin2026-12-12T094151-0700
- RMMFB and RWKV/LoRA learning workstreams

---

## Author / Source

**User (GitHub):** @bballdave025

---

## Intent for This Context

Continue from the current LlamaIndex application checkpoint without redoing the company research or losing the résumé evidence corrections. Re-establish the wider application pipeline after the KLAS decision, not a single-employer bet.

---

## Usage Instructions

- Treat this document as the continuation checkpoint; newer direct evidence and user corrections supersede stale status.
- Continue with minimal re-derivation. Reinterpret only when explicitly requested.
- Public repository: do not put private correspondence, recruiter contact details, personal financial/health details, application credentials, original private files, or proprietary/employer data here.
- The checkpoint records conversation-derived status, not a fresh audit of Drive, application portals, trackers or email.
- Dave note -- we hit the chat limit in the middle of preparing the final resume version, which is now complete and at [BLACK-David_Resume_LlamaIndex_2026-12-16_2pg_v6.pdf](https://drive.google.com/file/d/1VW4oPTnWo1FEAr-wng7BoZn0RA3bxM7b/view). Do check it once.

*ENDOF: Context Document Header*

## 1. Continuity / source hierarchy

- [Main Dec 12 LN](LN_jobhunt_2026-12-12_jobhunt_-_main-continuation.md): prior application priorities, portfolio ranking and protected RMMFB work, evidence links, earlier handoffs. Its KLAS pending-status language is superseded below.
- [Dec 12 main PCDP](PCDP_jobhunt_2026-12-12_jobhunt_-_main-continuation.md).
- [Dec 12 KLAS technical LN](LN_jobhunt_2026-12-12_klasprep_-_technical-interview.md): contract for the separate technical-study chat, not a current interview invitation.
- [Dec 10 LN](LN_jobhunt_2026-12-10_ctx01_-_klas-phone-screen-and-portfolio-continuation.md): prior job history and preparation; [November 28 handoff](LN_gtgtdd_2026-11-28_ctx01_-_jobhunt-utah-continuation.md) for broader context.
- [Job-hunt evidence protocol](../job-hunt-evidence-protocol.md). Use the existing Asana action system and underlying source records rather than creating a parallel tracker; inspect current state before mutating it.
- [RWKV learning PCDP](PCDP_rwkvbetter_2026-12-10_-_learning-through-correction.md) remains a separate learning/correction handoff.
- This LN's companion is [the new PCDP](PCDP_jobhunt_2026-12-16_-_main-continuation-llamaindex.md).

## 2. Status at changeover

| Thread | State supported by available context | Next action |
| --- | --- | --- |
| LlamaIndex — Member of Technical Staff, Applied Research | Dec 16 materials through v6; application pending in latest recovered preparation discussion. No submission receipt seen. | Finish requested profile wording if not already done; inspect rendered PDF, verify final files and live posting, then user submits or specifically authorizes submission. |
| KLAS Research | HR screen completed; Dave subsequently reported not advancing. | Record actual disposition in existing tracker after checking it; reuse technical prep rather than treating KLAS as an active interview. |
| Other applications | No new submission receipts or accurate post-Dec-12 tracker reconciliation recovered here. | Check existing open actions, submissions, employer responses, suitable leads and receipts; do not infer application status from an alert or job listing. |
| RMMFB | Returns to high priority following the KLAS preparation period; other applications use time not earmarked for it. | Preserve separate project blocks; consult RMMFB specialist/current repo for implementation state. |
| Work-search administration | Ongoing separate administrative commitments; completion not verified. | Keep evidence of real applications/work-search activities; check official rules and current records for any administrative decision, without putting private details in this public checkpoint. |

## 3. LlamaIndex application — immediate work

### Role and company context

The Dec 16 research discussion identified the role as **Member of Technical Staff, Applied Research**, San Francisco hybrid; reported published range $180K–$250K plus 0.1–0.4% equity. The posting was reported open in that discussion. Recheck the actual listing before submitting; don't assume that compensation, location, or availability is still current.

Dave explicitly wanted company research *before* opening the application: history and founders, funding sources and investment thesis, strategic direction, customers, location plans, profitability and likely exit, and must-read technical material. Prior research reported the GPT Index roots in November 2022, incorporation in 2023, founders Jerry Liu and Simon Suo, and $27.5M in disclosed funding; those are historical research findings to verify against source dates before repeating in an application or interview. Profitability, runway, valuation, internal roadmap, stakeholder report, and acquisition/IPO intent were **not established**. Do not turn a funding announcement or founder's aspirations into financial certainty.

Technical topics surfaced: document understanding and parsing, OCRia / OCRia-nano-1.5, evaluation and document benchmarks, cost/latency of VLM inference, training-data labels, agentic document workflows and BackOfficeBench. The previous research identified the About page, Norwest's investment thesis, Jerry Liu's “Building the Document Context Layer,” inference-stack and parsing-benchmark materials as reading candidates. Recover source URLs from the research conversation or search anew; this is a pointer list, not a set of independently verified citations.

### Explicit standing source policy (Dec 16)

Company material (including https://www.llamaindex.ai/) is useful evidence and useful for tailoring application materials, but **must not be privileged over independent evidence** merely because it is primary, official, or company-authored. Distinguish company claims/marketing, direct technical evidence, independent corroboration and interpretation; evaluate by methodology, relevance, date, quality and corroboration. The previous instruction to remember LlamaIndex as a preferred citation source was superseded.

### Materials and revision state

Prior assistant reported two-page résumé and one-page cover letter prepared through v6, with Drive/PDF outputs and a metric plot; final locations and exact v6 filenames are not independently recovered. Do not upload older files simply because they are easier to find. Previously located artifacts include:

- `BLACK-David_Resume_LlamaIndex_2026-12-16_2pg_v4.pdf` — historical iteration, not necessarily final.
- `BLACK-David_Cover_Letter_LlamaIndex_2026-12-16_v3.pdf` — historical iteration.
- `JD_MemberOfTechnicalStaff_AppliedResearch_at_LlamaIndex.pdf` — archived JD, compare with live listing.
- `llamaindex_metric_evolution.pdf` — internal revision-comparison figure; keep separate from employer-facing materials.

Find latest versions in the originating chat/authorized Drive files. Verify both render correctly, have the intended page counts, contact details and latest approved content. Do not invent a v6 filename or provide an unverified sandbox link.

**Latest user-requested edit:** update the résumé profile to emphasize tackling ill-defined problems/questions and creating useful ontologies or structured representations. Dave wants to inspect the PDF formatting before submitting. This step follows the retrieved v6 evaluation; completion of the profile edit is not confirmed. Keep it concise and consistent with demonstrated evidence. Do not delay submission for more portfolio polish. LlamaIndex is one strong target, not the sole job-hunt bet.

### Evidence and positioning

- **RMMFB:** corrected candidate corpus count **106,830** images (after removal of obvious duplicates, as recovered in the Dec 16 application discussion); **3,331** curated images. Explicitly distinguish the candidate pool from the labeled/curated collection and the rights-eligible training / sealed-evaluation subsets. Do not claim a trained result, rights clearance for the entire pool or a production deployment. If using the exact candidate count externally, corroborate against original count provenance.
- **FamilySearch:** approximately tenfold labeling-throughput improvement in the previously documented workflow; keep context and rounding honest.
- **CaptionCall / Sorenson:** explicitly include benchmarking/evaluation, normalization/scoring, dataset acquisition, creation and management as supported by prior résumé evidence, alongside applied speech science and ML/ASR. Do not inflate project ownership or imply unsupported modern VLM production.
- **Earlier document work:** restore the Church History Department / Granite Mountain Records Vault Document Specialist experience; it is relevant evidence of document handling and archival domain understanding.
- **Physics/research:** PHENIX scientific research and measurement, reproducible computing; Snow College teaching as appropriate. Use the evidence ledger for exact accepted metrics/publication/patent details rather than reconstructing from memory.
- **ML/learning:** Python, CV/document analysis, dataset curation, evaluation, reproducibility. FLAN-T5/RWKV learning is exploratory; distinguish corrected seq2seq and causal-LM workflows, and do not present learning corrections as successful production deployments.
- Actual gap: modern VLM production experience not established. Present transferable experience honestly; no unsupported expertise claims.

### Internal fit-scoring / claim integrity

Prior assistant reported v6 metrics: cosine similarity 0.1151, weighted requirement coverage 86%, weighted evidence strength 77.5%, evidence density 6.98. These are internal heuristic comparisons across iterations (v0–v6), not employer evaluation, probability of interview, scientific validation, or independently verified final calculations. Recover methodology and plot if making another iteration. The reported claim-integrity checks passed, but verify the final changed text again. Do not optimize metrics at the expense of readability, evidence quality or truthful specificity.

## 4. KLAS — disposition and reusable research

Dave reports he did not proceed beyond the initial interview. The interview nevertheless provided confidence; the preparation is not wasted. Do not imply a second interview or ongoing KLAS recruiting commitment.

The technical side thread remains useful independently:
- Lead-in 1 (interviewer to case study), Lead-in 2 (candidate question on survey changes).
- Case A: rating improvement; distinction between description, prediction, association and intervention/causal effects; estimand, uncertainty definition, ordinal response, clustering and confounding.
- Case B: old/new survey calibration; measurement equivalence rather than correlation alone, paired/split-panel designs, ordinal or IRT/invariance considerations, hierarchical models.
- Ambiguity corpus: clarification/repair, provenance boundaries, synthetic demonstrator, annotation and leakage control; no employer data transfer or unverified proprietary-roadmap claims.
- Bayesian vs frequentist foundations, likelihood, confidence/credible/prediction intervals, R/Python/Stan as appropriate, explicit tensor/index notation for regression when useful.

Keep these in the KLAS specialist/learning thread or bounded portfolio tasks; no new long study sprint solely for an employer that did not advance the candidacy. No outreach or implementation assumed.

## 5. Broader job-search operating rules

- Continue as **Job Hunt kamMA**, the conductor for fit, prioritization, application and interview actions, source evidence and next steps.
- Use an ADHD-friendly, one-concrete-next-action workflow. First finish and verify the immediate application; then switch to other suitable leads. Avoid letting perfecting a résumé, long technical study, or a single employer consume all available application time.
- Keep previously identified family-supplied job leads and existing commitments in prioritization without exposing them here; verify which are still open.
- For each target, verify posting/requisition, location/remote rules, fit and evidence; tailor materials from the claim ledger without fabricating outcomes. Save submitted versions and receipts, reconcile the existing tracker, avoid duplicate applications.
- Preserve the distinction between researcher/assistant suggestions, user-reviewed final files, actual application submissions and employer replies. Do not send messages or submit on the user's behalf unless explicitly authorized.
- Protect RMMFB as separate research/publication work. The Dec 12 LN has conditional portfolio candidates and near-finished-project priorities. Portfolio presentation for a specific technical interview can be bounded before that interview; don't put an entire portfolio rebuild on the critical path to applying.
- Keep sensitive or rights-restricted files in authorized private storage. Evidence summaries in public context should remain job-relevant and safe for public disclosure.

## 6. Immediate next steps

1. Confirm the latest LlamaIndex résumé and cover letter; determine if the profile update was completed. If not, make the bounded edit, render both and let Dave inspect the PDFs before submission.
2. Verify live posting and exact role; user submits or explicitly directs submission. Capture receipt and application date if actually submitted; reconcile tracker without duplicates. If already submitted by Dave, retrieve confirmation and skip reapplication.
3. Reconcile KLAS disposition (not advanced) and the remaining active job pipeline using current evidence. No verified tracker updates are claimed in this LN.
4. Identify the next suitable application in a bounded time block. Preserve RMMFB allocation, with other job applications taking non-RMMFB time.
5. If necessary, park a concise LlamaIndex technical-interview plan (document analysis, benchmarks, evaluation, VLMs, cost/latency) for use only when relevant.

## 7. Handoff caveats

This is a continuation from the available Dec 12 repository documents and Dec 16 conversation-derived context, not a complete transcription of every intervening conversation. Exact originating Dec 16 chat title, final v6 artifact paths, whether the requested profile edit was completed, post-Dec-12 tracker details, and any later submission receipt remain to be verified. Ask a narrow question only where current evidence cannot resolve the next step. No application, outreach, portal action, or tracker mutation was performed to create this checkpoint.

*End of context document*
