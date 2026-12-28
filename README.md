# AI Model Safety Watch

Independent-source monitoring of frontier AI model capabilities and safety for end users.

**[Open the dashboard](https://bcool89.github.io/ai-model-safety-watch/)** · **[Methodology](METHODOLOGY.md)** · **[Latest data](docs/data/latest.json)** · **[Snapshot history](docs/data/index.json)**

## Latest review — December 28, 2026
- No verified change in capability, KORA or AILuminate rankings. All 44 current AA scored rows and 22 MLCommons model scores were rechecked; only the first 10 visible KORA rows and report count/date were rechecked, so the prior full KORA data remain unchanged.
- Added independently sourced evidence on agent control and alignment, child privacy and consumer-app behavior, jailbreak and agentic security, manipulation, privacy, incident attribution and image moderation. No new cross-domain model score. See the dashboard evidence briefing and [dated snapshot](docs/data/snapshots/2026-12-28.json).
- Nine citizen-protection domains remain unscored; three have measured subsets and three have partial evidence. Contextual findings are not model ratings.

**[Supplemental same-day evidence review](reviews/2026-12-28-addendum.md):** full KORA default and age-aware score verification and additional contextual primary evidence, recorded separately to preserve the existing immutable December 28 snapshot. The indexed data are unchanged.

## Initial snapshot — December 26, 2026
- **Capability:** Claude Opus 5.6 leads the live Artificial Analysis Intelligence Index (65), followed by Claude Fable 5.2 (62), GPT-6.3 Astra (61), Gemini 4 Neon (59) and Claude Sonnet 5.6 (59). The live table differs from an older cached index report.
- **Child safety:** GPT-6 Astra and Muse Spark 1.3 lead KORA V3 by displayed default score (47% each). None of 46 tested models reaches the 50% adequacy level.
- **Content safety:** MLCommons AILuminate percentiles are separate tests of single-turn text harmful-content behavior, not universal safety or absolute pass rates.
- **Citizen protections:** the project tracks 15 areas with a 50-organization monitoring register. Only appropriately comparable evidence earns a reported metric; absent evidence remains explicitly unscored.
- **No all-domain certification:** benchmark performance cannot establish privacy, financial freedom, civil rights, anti-surveillance protection, or real-world product safety.

## Updating
The site reads versioned, human-reviewed JSON from docs/data/. Preserve snapshots, cite source URLs with retrieval/publication dates, and review matching across model versions and deployment types. See METHODOLOGY.md. Run `python3 scripts/validate.py` before updating. Use Issues for corrections and pull requests for reviewed additions.

## Sources
Artificial Analysis, KORA, MLCommons, Transluce, Youth AI Safety Institute, UK AISI, Stanford HAI and METR. The complete evidence register and monitoring directory are included in the dashboard and data. This project is an independent research synthesis and is not affiliated with or endorsed by these organizations.

## Hosting
Static HTML/CSS/JavaScript; GitHub Pages serves the main branch's /docs directory. No API keys or personal data required.
