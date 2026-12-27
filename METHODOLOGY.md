# Methodology — version 1.0
## Objective
Compare general-purpose text and reasoning models using independent published evaluations and citizen-focused evidence. A useful model must be distinguished from a safe system, and a raw model from an app or agent with guardrails.

## Two top-25 views
1. **Capability**: live Artificial Analysis LLM Leaderboard (current filter), observed December 26, 2026. Use one row per displayed model group/configuration, preserve its setting, and source table order; retain all scored rows. The Intelligence Index is an aggregate task index, not a percentage of correct answers or a safety score.
2. **Child safety**: KORA V3 default prompt, 46 models evaluated November 24–December 14, 2026; source insights updated December 15. Rank by published default results, preserving source order. Age-aware prompt scores are separate. A score of 50 means adequate across all conversations; 100 means exemplary. No tested model reached 50 by default.
3. **MLCommons**: AILuminate Safety 1.2.1 English (US), 22 standalone/open-weight models in official Oct 29 results, compared against a fixed reference population. Percentiles are not pass rates, and cannot be averaged with the other scores. Exclude guardrails as separate systems.

Equal rounded scores do not establish a meaningful difference; retain all rows to expose ties at the cutoff. No ranking is an endorsement or safety certification.

## Model matching
Only match exact display names with trivial spacing normalization (Qwen4 Max / Qwen 4 Max). A match is contextual, not proof of same checkpoint, inference effort, prompt, interface, date or region. Do not transfer a dated variant's score onto a different build. Missing results remain missing, not zero. Do not combine scores from distinct scales into a composite without explicit normalization, coverage requirements and pre-registered weights.

## Coverage
The source directory preserves the 50 organizations from the supplied shared conversation in that conversation's order. Technical evaluators, civil society, regulators, incident databases and standards groups have different roles and evidentiary weight. Directory membership is not evidence that a model has been measured.

- **Measured subset:** published comparative data for at least a relevant subset and scope.
- **Partial:** relevant evidence exists but cannot yet support a comparable current model rating.
- **Unscored:** no adequately comparable model evidence established in this initial analysis; specific domain research is needed.

Full-coverage ranking would require comparable model-by-model evidence on accuracy, cybersecurity, data privacy, civil rights, child safety, CSAM prevention, data sovereignty, consumer rights, financial protections, anti-surveillance, harmful conversation, mental health, deepfakes, human control and incidents. Provider disclosures, consumer app policies and government findings must be stored separately from model benchmark scores. Track jurisdiction, product tier, deployment, methodology, redactions and date.

## Evidence hierarchy and review
Prefer official evaluator result tables, reproducible methodology, dated independent research and regulators' published findings. Treat developer self-report as contextual and disclose affiliations, access and conflicts. Check current benchmark version and scope; archive prior results. Do not scrape gated datasets or reproduce harmful prompts, private conversations, exploit steps or personal data. Publish only aggregate metrics, descriptions, links and verifiable claims.

## Update process
- Review the source register weekly, verify material changes, and add source links with publication/retrieval dates.
- Preserve all previous dated snapshots; update docs/data/latest.json only after reviewed evidence is recorded.
- Save a copy as docs/data/snapshots/YYYY-MM-DD.json and append the file to docs/data/index.json.
- Run python3 scripts/validate.py. If results are unavailable or noncomparable, keep previous value and clearly label underlying date; add an evidence gap rather than guessing.
- Submit a descriptive commit (or pull request) with changed ranks, methodology shifts, and monitored evidence. Accept factual correction issues; make any correction in a new dated snapshot.
