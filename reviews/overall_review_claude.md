I could only partly audit this. GitHub rate-limited me, so I read the README and `COMPREHENSIVE_PAPERS_REPORT.md`, but not the audit doc, manuscripts, code, data or tests. Everything below about your repo is therefore based on what the repo says about itself. I couldn't verify any of your numerical results.

I also can't query Scopus or Google Scholar from here. I used open-web search plus indexer records, so run your own Scopus pass before you rely on my novelty calls. A starting string: `TITLE-ABS-KEY(("heavy metal*" OR "trace metal*" OR "potentially toxic element*") AND bangladesh AND (river* OR sediment*) AND ("systematic review" OR "meta-analysis" OR "evidence map" OR "machine learning")) AND PUBYEAR > 2017`

## Verified competing work

- **Pandit et al.:** a PRISMA review of 55 documents on 10 metals, 2001–2020, published online July 2024 (your repo lists it as 2025, which is probably the issue date).
- **Bilal et al. 2023:** a systematic review and meta-analysis of surface water quality, public health and ecological risk in Bangladesh. It is Scopus- and WoS-indexed.
- **Kumar et al. 2024:** a synthesis of 143 articles, grouped into coastal, rural, urban and industrial settings.
- **Shammi et al. 2024:** a sediment meta-analysis (1998–2021) covering Cr, Ni, Cu, Cd, Pb and As.
- **Proshad et al. 2025 (Water):** a 2007–2022 river-water meta-analysis with PMF source apportionment, using CF, HPI and MI.
- **Hossen & Mostafa 2023:** published data from 30 Bangladeshi surface water bodies, 12 metals, 2010–2022. This one is missing from your comparator set.
- **Closest ML competitors:**
  - Proshad 2024 used 199 sediment samples, ten ML algorithms and Moran's I.
  - A mangrove-core study ran nested leave-one-core-out CV and reported that predictive skill was mostly uncertain. That is your negative-result framing, already done. I didn't retrieve its date, so check it.
- **HPI critique:** a Danube paper states that the standard enters the index twice, so the lowest-standard metals dominate. Index-comparison critiques also exist (Cai et al. 2015, Rajkumar et al. 2020).
- **ECR 2023:** it was effective 5 March 2023 and repealed the 1997 rules.

The national Bangladesh review space is saturated. Your 28-study corpus is the smallest in this group.

## Audit findings from the repo's own text

1. **The headline numbers disagree with each other.**
   - The ECR jump is 34.9% → 85.6% in the README but 57.5% → 85.6% in the literature report.
   - Surveillance deficit appears as 21.8%, 23.8%, 76.2%, 83.0% and 89.0%. These may be different metrics, but nothing reconciles them.
   - The README calls these "Verified Headline Findings."
2. **A known data error is unfixed in the pushed state.** `P10` Cd holds Cr values, and the report says the fix is "not part of the already-pushed commit." Pooled sediment Cd in Papers 3 and 4 is therefore wrong until it's repaired.
3. **Extraction reliability is unproven.** The log records at least six error classes found after the fact: the P10 column copy, the P22/P23 swap, missing P26 coordinates, a P18 coordinate mis-parse, a P14 mis-tiering, and BibTeX fabrications. A single curator who found this many errors afterward needs independent double-extraction and a reported error rate.
4. **Pseudoreplication and possible duplicates.** The repo itself flags overlapping ranges between P25 and P28 (same Bogura centroid) and between P20 and P21. P25 and P28 both feed Paper 5. The README shows 222 sites but only 58 unique coordinates among 89 georeferenced stations, so 134 sediment rows are not 134 independent points.
5. **Incompatible analytical targets in the ML training set.** P17 uses DTPA-extractable Cu/Zn, which the repo says is about 100× lower than total digestion. It also mixes HF-total with aqua regia, and <2 mm with <106 µm fractions. Flagging this in the discussion doesn't fix the target.
6. **Selection bias in the "systematic" map.** The funnel runs 1,420 → 838 → 74 → 28 with one curator. Inclusion was effectively determined by whether station-level data could be extracted, which is not an unbiased sample of the literature.
7. **Unverified or risky claims.**
   - "Delisted from WoS" for Proshad 2024 has no source. I found the paper but nothing supporting a delisting, so remove it.
   - The claim that Hasi 2025 contains a 1,000× unit error is serious and needs checking against the original table, ideally with the authors contacted first.
   - If the `reviews/` rounds were self- or AI-generated, they aren't peer review and shouldn't be presented as such. Most publishers also require disclosure of AI assistance.

## Brutal review of the four candidates

**`surface_water_synthesis` (Environmental Pollution): not novel as framed, but it has a salvageable core.**
- The ECR 1997 → 2023 exceedance jump is arithmetic from a tighter standard, not a finding about pollution.
- ECR 2023 appears to have a separate environmental standard table for surface water. Screening river water against potable limits would be an apples-to-oranges comparison. Check which table you used, and note that these studies were sampled before the rules existed.
- The HPI 1/Sᵢ² critique is algebra that others have already made. It's an appendix at most.
- The High-Sens subset (N=97) comes from only a handful of studies, so row-level exceedance percentages are pseudoreplicated. You need study-level random effects.
- Half-LOD substitution near the guideline value can manufacture exceedances. Use censored-data methods (ROS or Tobit).
- Trace-metal-clean sampling is never discussed, and Pb contamination during sampling is a classic artifact.
- The defensible core is the analytical-comparability finding (filtration phase, Flame-AAS vs high-sensitivity, 1.7–7.9×) plus the coverage null model.

**`systematic_evidence_map` (Environmental Research): a long shot as it stands.**
- It competes with 55-, 143- and 30-study syntheses using a smaller, more restrictive corpus.
- The novelty is the quality appraisal and comparability audit, not the map. That's only credible with dual screening, a pre-registered protocol and an updated search.

**`geospatial_data_descriptor` (Data in Brief): the most feasible.**
- The novelty bar is lowest, and the curation is the contribution.
- Weaknesses: only 58 unique coordinates, the unfixed P10 error, no measured extraction error rate, and the need to check publisher terms on data taken from tables.

**`sediment_spatial_ml` (Journal of Hazardous Materials): not ready, and the target is too high.**
- The effective sample is small, and the competitors above already cover ML plus spatial CV.
- AOA coverage of 31% reflects where studies were done (Dhaka, Chattogram and a few others), so it is unsurprising.
- Meyer–Pebesma themselves warn that weights from a near-zero-skill model are uninformative. The repo cites this caveat itself.
- The Monte Carlo figure Pr(RI ≥ 600) = 0.3579 inherits model error. Håkanson RI also needs a consistent metal set, and several studies measured only four elements.
- Report sediment LORO/LOSO skill with confidence intervals against trivial baselines. If it doesn't beat them, this is a negative-results paper.

## Roadmap to publication-ready

1. **Freeze and repair (weeks 1–2).** Fix P10, then generate every manuscript number from one script into one results file. Add tests that fail if the README or LaTeX disagrees. Resolve the P25/P28 and P20/P21 overlap from the original tables.
2. **Independent re-extraction (weeks 2–5).** A second person extracts every row used in a headline result, working from the PDFs. Report agreement and error rate. Flag figure-digitized values.
3. **Redo the search (weeks 3–6).** Run Scopus, WoS and Google Scholar through December 2026 yourself and archive the exports. Register the protocol on OSF, dual-screen, and add the missing comparators (Hossen & Mostafa, Rakib 2022, Bilal).
4. **Fix the statistics.** Use study-level random effects or cluster-robust methods and censored-data methods. Screen against the correct ECR 2023 surface-water table. For ML, use nested CV by study and basin, report effective N, and compare against median, IDW and distance-only baselines.
5. **Package.** Follow ROSES/PRISMA checklists, deposit code and data with a DOI, and include author contributions and AI-use disclosure. Check each journal's aims and scope before choosing.

## Best candidates for submission

1. **Submit first: the data descriptor** (Data in Brief). It's about 6–8 weeks of work, mostly steps 1–2.
2. **Flagship: merge Papers 2 and 3** into one methods paper on how filtration, detection limits and censoring drive apparent exceedance in Bangladeshi river-water studies. That's the contribution competitors don't have. Aim at a solid Q1/Q2 venue or Environmental Evidence (the home of ROSES) rather than Environmental Research.
3. **Hold the ML paper** until step 4 shows real skill over baselines. Otherwise reframe it as a cautionary benchmark.

If you can paste the audit doc or the manuscripts' methods sections, I can review those directly.