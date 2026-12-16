# LlamaIndex application alignment, 2026-12-15

Candidate: David Black. Role: Member of Technical Staff, Applied Research.
Posting: https://jobs.ashbyhq.com/llamaindex/5ef32675-090d-4eb2-bca0-ddb6fbde0215
The lexical target is the retrieved employer posting body (role title, role
overview, responsibilities, essential and desirable qualifications; excludes
location, salary, legal boilerplate and company marketing), frozen as hashed
unigram/bigram features, not copied as prose. Exact contact information removed
from public experiment text; the prior letter also omits a private anecdote. Prior documents transcribed from PDF extraction.

## Reproduce
Python 3, standard library. Run `python metrics.py`; results in scores.json.
To regenerate the original features if you have the exact text body, run
`python metrics.py --freeze /path/to/job_body.txt`. Verify the stored SHA-256.
The script `make_versions.py` reconstructs v1-v3 résumé iterations from v0; v4 is an authored snapshot after the applicant clarification. Letters
are manually authored snapshots. A one-page Sonari letter is the frozen prior
letter, not a submitted LlamaIndex letter.

1. Lexical cosine: TF-IDF unigrams/bigrams, lowercased NFKC, explicit stop list,
   vocabulary and smoothed document frequencies frozen on posting + original
   résumé + original cover letter. Sublinear TF. Feature tokens outside frozen
   vocabulary ignored with OOV fraction logged. Diagnostic only; no fixed ceiling or optimization direction.
2. Semantic cosine: unavailable (no pinned locally cached sentence encoder);
   reported null, not approximated by keyword overlap.
3. Coverage: weighted evidence-marker rubric (direct OR related/adjacent).
   The weights group roughly into docs/OCR/layout 20, model training 18,
   dataset 15, evaluation 15, Python/PyTorch 12, engineering deployment 10,
   autonomy 5, communication 5. This is a heuristic coverage measure, not ATS.
4. Evidence strength: direct=1, adjacent=.5, absent=0. Explicit patterns and
   source IDs are in metrics.py and results. It is a conservative rubric, not
   an entailment model or independent verification. E.g., exploratory
   FLAN-T5 is adjacent, no production VLM training or synthetic data claim.
5. Evidence density: weighted evidence points per 100 tokenized words.
   Counts categories at most once rather than rewarding repeated keywords.
   This is a compression proxy, not a universal information-theory measure.

No blended total: semantic score missing, and lexical similarity is a diagnostic, not a constraint.
The independent integrity gate requires supporting evidence AND historical
consistency or documented correction. claim_audit.json lists reviewed new or
changed claims and exact anchors, and metrics.py checks them. This is an
explicit human review, not an automated truth or contradiction detector.
Inherent limitation: phrase rules can miss valid paraphrases; inspect anchors
and gaps before acting. Scores do not predict interview outcomes. Prior
résumé wording is not automatically ground truth.

## Selection
v0: original three-page résumé and prior letter.
v1: task-relevance ordering / first tailored letter.
v2: evidence-focused change, including early-team context and corrected LLM
experience. The candidate's historical clarification supersedes old wording.
v3: compressed two-page résumé, unchanged v2 letter. Choose v3 only if
weighted coverage and strength are no lower than v2 and integrity passes. The final PDF layout is separately verified. v4: applicant clarifications; role ordering leads with FamilySearch and selected research. Lexical threshold removed (the prior 0.30 suggestion was provisional). No application
submission is implied.

Source evidence and unresolved gaps: evidence_notes.md.

## Follow-up calibration and complete requirement review
Run `python calibrate.py` to reproduce the frozen-feature corruption controls. Optional `--jd /path/to/job_body.txt` adds exact word-run/shingle overlap diagnostics, verifying the frozen source hash. Feature-injection is a synthetic sensitivity test, not natural copied prose, an ATS model, or empirical outcomes calibration. See calibration.json and requirement_review.md.
The v4 rubric explicitly recognizes the equivalent phrase “initial five” and exploratory LoRA experiments; all iterations are recomputed with the same revised matching rules. The frozen lexical features are unchanged.
