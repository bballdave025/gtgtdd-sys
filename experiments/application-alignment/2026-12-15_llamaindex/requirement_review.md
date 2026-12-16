# Requirement-level audit (2026-12-15, revised v4)

Source: [Member of Technical Staff, Applied Research](https://jobs.ashbyhq.com/llamaindex/5ef32675-090d-4eb2-bca0-ddb6fbde0215), body retrieved 2026-12-15. Requirements below paraphrased. Direct means evidence of the activity, not necessarily the exact modality or employer-scale result; adjacent means applicable evidence but not a demonstrated exact match. Gap means not established by the available evidence, not a declaration of inability. This is a human review, independent of the lexical rubric.

| Posting area | Status | Candidate evidence / disposition |
|---|---|---|
| Develop/train document VLMs | Adjacent | RMMFB classification, manuscript-image analysis, separately exploratory FLAN-T5 LoRA; no completed VLM training result. |
| Curate data, label, synthesize and construct evaluation sets | Mixed | FamilySearch 20k multilingual corpus; RMMFB 3,331 labeled images, provenance and difficult negatives; CaptionCall data/score decisions. Synthetic generation not demonstrated. |
| Assess base models and adapt to performance goals | Adjacent | OCR evaluation, WER package, FLAN-T5 experimentation. No validated post-training improvement claimed. |
| Quality, latency and cost in actual document workflows | Adjacent | Approx. 10x annotation throughput is documented process efficiency, not VLM latency or inference-cost performance. Cover letter proposes measuring quality against runtime costs. |
| Extraction, layout, OCR, reasoning and system evaluation | Mixed | FamilySearch OCR, polygonal segmentation; CaptionCall scoring; Amazon rubric/model-behavior analysis. No claim of an end-to-end enterprise document benchmark. |
| Difficult input formats | Mixed | Archival images, multilingual OCR, manuscript fragments; not specific direct proof of enterprise forms/tables/charts or multi-page parsing. |
| Research to shipped software | Direct | Maintained evaluation code, C# integration, tests, documentation, handoff; Amazon annotation components incorporated into internal workflow. |
| Customer/product needs to experiments | Adjacent | Past annotation feedback and cross-functional research, engineering, product, legal and advocacy collaboration; no invented enterprise customer relationship. |
| Keep up with related research | Direct/adjacent | RMMFB, NTEC, RWKV/14B study, FLAN-T5 experiments. No claim of deep agentic AI or synthetic-data research. |
| AI-assisted engineering | Direct | Current AI-assisted research/code workflow; tool brands only if actually used. |
| Research engineering experience | Direct | FamilySearch, CaptionCall/Sorenson, AGI Data Services and physics research. |
| ML foundations, model evaluation and training | Mixed | Strong evaluation and scientific methodology, exploratory LoRA training; model-training production depth narrower. |
| Python and PyTorch | Mixed | Strong Python; PyTorch listed and used in portfolio, not claiming large-scale training expertise. |
| Relevant CV/NLP/document/OCR domain experience | Direct | Multiple research and professional projects; the posting provides alternatives, not a requirement to have mastered every listed modality. |
| Experiments, iteration, measurable gains | Direct | 10x FamilySearch annotation workflow, WER, RMMFB quality checks, leakage diagnosis. Distinguish workflow throughput from accuracy. |
| Production engineering judgment | Direct | Maintained package and integration, diagnostics, regression tests, dataflow tools. |
| Early-stage ownership / limited structure | Direct transfer | CaptionCall early team within established firm; selected datasets, environment, scoring conventions and tools; mentorship. Not literal startup employment. |
| Independent problem solving | Direct | Self-directed research, research tooling design, startup-like capability building. |
| Technical communication | Direct | Reports, documentation, publications, mentoring and college teaching. |
| Actual startup experience (desirable) | Partial | Startup-like team formation; not a claim of joining a legally independent startup. |
| Founder/early technical hire (desirable) | Partial | Early technical team member; not founder of a startup. |
| Document processing systems (desirable) | Direct | FamilySearch annotation, OCR and acquisition; RMMFB and NTEC research. |
| Synthetic data / adaptation / benchmarks (desirable) | Mixed | Strong benchmark/evaluation work; exploratory LoRA; synthetic data gap. |
| Modern engineering tools (desirable) | Partial | Git, Python, Jupyter, AI-assisted workflows; specific example tools not all attested. spaCy limited familiarity, not requested by this posting. |
| Open-source AI infra/developer tools (desirable) | Partial | Public portfolio and research code, tool-building experience; no claim of contributing to upstream LlamaIndex or other major AI infrastructure. |

Practical check: position advertised as San Francisco hybrid; explicitly verify location expectations before accepting, without claiming willingness to relocate on behalf of the applicant.

## Stop condition
One alert 15-minute correctness/clarity review, then submit. A genuine error, untruth, inability to submit, or location incompatibility is a blocker. An unpolished portfolio piece, imperfect cosine, or a missing optional qualification is not.
