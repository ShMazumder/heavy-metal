Brutal audit: ShMazumder/heavy-metal
The repository has changed materially since the earlier review. The current README now presents four active manuscripts, not the earlier six-paper portfolio:
1. systematic_evidence_map
2. surface_water_synthesis
3. geospatial_data_descriptor
4. sediment_spatial_ml
It also claims a much more developed reproducible pipeline: a relational database, four analysis workflows, manuscript builds, automated tests, and a Zenodo package. That is meaningful progress—but a reproducible repository is not automatically a valid scientific study, and a compiled PDF is not evidence that its claims survive independent scrutiny.

I’ll distinguish three things throughout this audit: what the repository itself demonstrates, what published literature already covers, and what still needs independent verification. I cannot truthfully claim a live Scopus database search unless Scopus records are actually accessible; I will not invent Scopus coverage or citation counts. Google Scholar and publisher-indexed records can identify direct competitors, but they do not replace a documented Scopus query and export.
1. Executive verdict
No manuscript is submission-ready today
The strongest route is Paper 2, surface_water_synthesis, after a focused statistical and regulatory re-audit. Paper 5, sediment_spatial_ml, is the strongest longer-term methodological opportunity, but its claimed Meyer–Pebesma AOA implementation does not match the published method as currently coded. Paper 3 has a potentially valuable critical-review contribution, but its novelty claims, search documentation, and sediment evidence need substantial repair. Paper 4 is a useful research asset, not yet a defensible standalone data paper.
Candidate	My verdict	Main reason
Paper 2 – Surface-water synthesis	Best candidate to develop first	Distinctive analytical-comparability and regulatory-audit angle; water records are not affected by the identified P10 sediment error
Paper 5 – Sediment spatial ML	High potential, major rework	Strong question about spatial transferability, but AOA implementation and small effective sample size undermine current national inference
Paper 3 – Systematic evidence map	Potentially publishable after rebuild	Existing reviews and a newer evidence map substantially weaken broad novelty claims; single-curator extraction and incomplete audit trail
Paper 4 – Geospatial data descriptor	Hold	Useful structured dataset, but a known data error remains and the permanent DOI is still pending
Paper 1 / Paper 6	Keep retired	The repository's own audit identifies serious leakage, invalid pairing, and/or data-integrity problems in these prototypes

Important distinction: this is a ranking of research potential after remediation, not a claim that any manuscript has passed independent scientific validation. I inspected current repository files and compared them with publisher/PubMed-indexed literature. I did not execute the repository's full pipeline or independently reproduce every number in this review. The repository's statement that 12/12 tests passed is a repository-reported result, not a test run I independently performed.

2. The most serious repository finding: a known error remains in the data
The repository's own COMPREHENSIVE_PAPERS_REPORT.md records a critical extraction error discovered during its P10 PDF inspection:
- In Nur-E-Alam et al. (2022), Karnaphuli sediment Cd is reported as 0.77–1.17 mg/kg, mean 0.94 mg/kg.
- The repository says that the Cr values (33.91–65.47 mg/kg) were mistakenly copied into the Cd field.
- The current data/processed/sediment_data.csv still contains P10 rows with repeated Cr-like values in adjacent columns. For example, the P10 S5 record contains 65.47,65.47; the P10 series contains the same duplication pattern across S1–S15. See the current CSV around P10 records.
- The active data descriptor still reports sediment Cd maximum 65.47 mg/kg in its Table 2. See Paper 4 source.
This is not a cosmetic error. It affects any analysis that uses the sediment Cd column, including:
1. Pooled sediment Cd distributions and summary statistics.
2. The claimed percentage of sediment Cd observations above the UCC baseline.
3. Sediment ecological-risk calculations and any Cd-derived risk interpretation.
4. The data descriptor's published maximum and potentially its derived database exports.
The repository audit says P10 is ungeoreferenced and therefore does not affect Paper 5's spatial ML. That may be true for the current georeferenced ML subset. It does not make the error harmless: Paper 3 and Paper 4 still use the broader sediment corpus.

Required action: correct the source extraction from the original P10 PDF, regenerate every dependent CSV/Parquet/SQLite table, rebuild all downstream results and manuscript PDFs, and add a regression test that checks the P10 Cd values against the source table. Do not merely edit the displayed maximum in the LaTeX.

There is a broader lesson here: the test suite checks row counts, IDs, schema, and selected invariants, but the P10 error demonstrates that those tests do not yet establish chemical-value correctness. A test that confirms 289 sediment rows can pass while a metal column is wrong.

3. Direct literature competition: what the current manuscripts are up against
The following are not merely papers in the same broad field. They overlap with the repository's actual research questions, data matrices, methods, or claims.
A. Reviews and evidence maps
Published work	Direct overlap	Consequence for your manuscript
Pandit et al. (2025), A comprehensive scenario of heavy metals pollution in the rivers of Bangladesh during the last two decades. DOI 10.1007/s11356-024-34225-6	PRISMA review of 55 documents on 10 metals in Bangladesh river water, 2001–2020; seasonal and regional comparisons	Paper 3 cannot claim to be the first systematic review of Bangladesh river-water metals. Paper 2 must show what its analytical and regulatory audit adds beyond pooled concentration summaries.  pubmed.ncbi.nlm.nih.gov+1
Hasi et al. (2025), Heavy metals in the soil, water, plants, and river sediments of Bangladesh: A synthesis. DOI 10.1016/j.wmb.2025.100266	Synthesis of 100 studies across soil, water, plants, and sediments; claims nationwide comparison	This is a major competitor to Paper 3's national synthesis framing and Paper 4's database rationale. The repository must explain why its audited subset and observation-level provenance are more reliable—not simply larger or more comprehensive.  sciencedirect.com+1
Das et al. (2025), Heavy Metals and Microplastics as Emerging Contaminants in Bangladesh’s River Systems. DOI 10.3390/toxics13090803	Critical review of heavy metals in water, sediment and biota, focused on Buriganga and Dhaleshwari	Another reason to avoid generic claims about being the first critical review of river contamination in Bangladesh. Its geographical scope is narrower, so it does not automatically invalidate a national evidence audit.  mdpi.com+1
Hoque et al. (2026), Urban Wastewater and River Health in Bangladesh: A Systematic Evidence Map Revealing a Dhaka Bias and a Neglected Barnoi River. DOI 10.56557/jogee/2026/v22i411304	A 2026 systematic evidence map of 204 primary field studies, mapping regional, matrix and pollutant coverage	This directly competes with Paper 3's evidence-map and geographical-bias narrative, although it covers broader river health and wastewater rather than only heavy metals. Your paper needs a sharply differentiated analytical-quality and metal-specific contribution.  ikprress.org+1
Bilal et al. (2023), Surface water quality, public health, and ecological risks in Bangladesh. DOI 10.1007/s11356-023-28879-x	Systematic review/meta-analysis of Bangladesh surface-water quality and risk	Paper 2 and Paper 3 need an explicit comparison with this review, not a passing citation.  pubmed.ncbi.nlm.nih.gov

B. New primary studies that directly challenge generic contamination and ML claims
Published work	Direct overlap	Consequence
Bhairab–Rupsha integrated assessment (2026), DOI 10.1002/clen.70271	HPI, HEI, water and sediment, seasonal sampling, ICP-MS, pollution indices, spatial mapping and PCA	HPI/HEI plus mapping is not a novel contribution by itself. Paper 2's value must be the critical audit of the published evidence, not another HPI calculation.  onlinelibrary.wiley.com
Meghna River ML study (December 2026), DOI 10.1016/j.jece.2026.125777	ML estimation of WQI, pollution indices and ecological risk in a Bangladesh river	Generic “machine learning for Bangladesh river water quality” positioning is now directly crowded. Its WQI model predicts an index calculated from the same input parameters, which the authors acknowledge is formula approximation rather than independent prediction. Paper 5 must avoid a similar circularity.  sciencedirect.com
Gorai River sediment assessment (July 2026), DOI 10.1038/s41598-026-48853-0	Spatial distribution, ecological risk and source apportionment of 10 metals in sediment	Generic sediment mapping and ecological-risk claims are not enough to establish novelty.  nature.com+1
Sundarbans sediment study (November 2026), DOI 10.1016/j.marpolbul.2026.120042	Spatial sediment-metal distribution, ecological risk and PMF source apportionment	Competes with conventional spatial sediment risk mapping and source interpretation.  sciencedirect.com
Turag–Shitalakshya integrated study (11 December 2026), DOI 10.1007/s11356-026-38469-2	Water, sediment and fish; 180 samples; ecological and human-health risk; bioaccumulation	The latest direct evidence makes generic integrated river contamination and risk framing especially difficult to defend.  Scilit+1
Buriganga source–risk study (September 2026), DOI 10.1016/j.teadva.2026.200157	Hydrochemical, multivariate and risk assessment with seasonal comparisons	Generic multi-index risk assessment and seasonal river pollution narratives are crowded.  sciencedirect.com

Bottom line: the novelty is not “Bangladesh has heavy-metal contamination,” “we mapped metal pollution,” “we used HPI,” or “we used machine learning.” Those claims are already well represented. The potentially defensible contributions are measurement comparability, evidence provenance, limits of national inference, and spatial transferability under honest validation.
4. Repository-level integrity audit
Beyond the P10 error, I found several issues that should be resolved before treating the current audit report as a reliable submission sign-off.
Finding	Evidence in the current repository	Severity
P10 Cd extraction error remains	The forensic report acknowledges it, but the current CSV still shows the duplicated values.	Critical
The meaning of 557 records is ambiguous	The repository describes 289 sediment rows and 268 water rows. Of the water rows, 162 are metal records and 106 are bulk physicochemical records. Thus, 557 is not 557 heavy-metal measurements.	High
Coordinate count is inconsistent	README says 89 georeferenced stations across 58 coordinates; the current audit report and manuscripts say 62 unique coordinates.	High
Sediment record count needs reconciliation	Paper 4 Table 2 reports 269 sediment records, whereas the canonical database and other documents report 289. There may be a legitimate complete-case denominator, but it is not adequately explained.	High
PRISMA trail is not independently auditable	The manuscript claims 1,420 records screened, but the described prisma_screening_records.csv has only 16 aggregated rows and five columns. This is a summary of screening stages, not a record-level screening history.	Critical
Search is out of date	The review search stops on 31 March 2025, despite relevant competing publications appearing later in 2025 and 2026.	Critical
Data release is incomplete	Paper 4 explicitly says the permanent Zenodo DOI is pending.	High
Authorship metadata is unfinished	The active manuscripts still contain Author One, Author Two, University Name, and placeholder email addresses.	Submission blocker

The key references are the repository audit, comprehensive literature report, processed sediment data, and Paper 4 source.
The 557-record problem
The repository's own inventory gives:
Data category	Records
Sediment records	289
Surface-water metal records	162
Bulk physicochemical water-quality records	106
Total database records	557
Actual sediment + water trace-metal records	451

The manuscripts should consistently distinguish database records, trace-metal observations, study counts, station counts, and unique coordinates. They are not interchangeable denominators.
The PRISMA problem
The manuscript says that Web of Science, Scopus, PubMed/MEDLINE and Google Scholar/institutional citation chaining were searched. But the current repository does not provide enough material to independently reconstruct the claimed search:
- Exact database-specific search strings and execution dates.
- Exported search results or stable record identifiers.
- Duplicate-removal decisions.
- Record-level title/abstract and full-text exclusion reasons.
- A reproducible link between the screening records and the 28 included papers.
A 16-row flow summary is useful, but it does not prove that 1,420 individual records were screened as described.

Do not describe the review as fully reproducible or strictly PRISMA-compliant until this evidence is available.

5. Google Scholar and Scopus verification: what I could and could not confirm
I checked publisher records, PubMed records, indexed literature-search results, and secondary indexing information. One useful example is Pandit et al. (2025): its DOI and publication details are independently visible, and an indexing record explicitly identifies it as Scopus-indexed. 

pubmed.ncbi.nlm.nih.gov+1

However, I could not access authenticated Google Scholar or Scopus search interfaces through this session. I therefore cannot honestly report:
- A complete Google Scholar result count.
- A complete Scopus result count.
- A verified Scopus export of all competing articles.
- A definitive Scopus-indexing status for every journal in your proposed submission list.
- Reliable current Google Scholar citation counts.
This matters because Google Scholar and Scopus are not interchangeable. A search-engine result, publisher page, PubMed entry, or secondary indexing record is not the same thing as a documented Scopus query.
What the final bibliographic audit must contain
Run and archive the following searches through your institutional Scopus and Web of Science access, supplemented by Google Scholar:
Search concept	Example query
Bangladesh river-water metals	"TITLE-ABS-KEY((""heavy metal*"" OR ""trace metal*"") AND (river OR ""surface water"") AND Bangladesh)"
Bangladesh sediment metals	"TITLE-ABS-KEY((""heavy metal*"" OR ""potentially toxic element*"") AND sediment AND river AND Bangladesh)"
Reviews and meta-analyses	"TITLE-ABS-KEY(Bangladesh AND (heavy metal* OR trace metal*) AND (review OR ""meta-analysis"" OR ""evidence map""))"
Spatial and ML prediction	"TITLE-ABS-KEY(Bangladesh AND (river OR sediment) AND (""machine learning"" OR spatial prediction OR ""area of applicability""))"
Geospatial data products	"TITLE-ABS-KEY(Bangladesh AND (river OR sediment) AND (database OR dataset OR ""data descriptor"" OR geospatial))"

Use the actual submission-preparation date as the final search date, not March 2025. Save the query strings, database names, search dates, exported records, DOI lists, and deduplication decisions in the repository.

6. Brutal peer review of each active manuscript
Paper 2 — surface_water_synthesis
My first-choice candidate
What is genuinely interesting

This manuscript has a potentially defensible research contribution: published river-water metal measurements may not be directly comparable because analytical method, filtration, digestion, detection limits, and regulatory benchmark choices differ.

The strongest possible story is not that Bangladesh's rivers are polluted. It is that the published evidence used to assess river-water contamination is heterogeneous, and that this heterogeneity changes how regulatory exceedance and monitoring gaps should be interpreted.

The recent Bhairab–Rupsha study already combines HPI, HEI, seasonal water and sediment measurements, ICP-MS, spatial mapping and multivariate analysis. The December 2026 Meghna paper combines pollution indices, ecological risk and ML. Therefore, another paper built around HPI, HEI and spatial mapping would be weak. 

onlinelibrary.wiley.com+1

Major weaknesses

1. The instrument comparison is not causal. The repository compares Flame-AAS and high-sensitivity methods using observations from different published studies. Method, study, river, year, sampling design, filtration, digestion and laboratory may all be confounded. A significant Mann–Whitney result does not prove that Flame-AAS caused higher measured concentrations.

2. The current row-level Mann–Whitney comparison ignores study clustering. The source code calls mannwhitneyu on the measurement groups. The observations are nested within studies, so treating all rows as independent can produce overly small p-values. The comparison needs study-aware inference.

3. The instrument classification needs a technique-level audit. A technique should be classified from the reported analytical method, not inferred from a manufacturer or instrument brand. The ML feature code, for example, includes keywords such as Agilent and Spectro in its high-sensitivity classification. Those names alone do not establish whether an instrument was operating in ICP-MS, ICP-OES or AAS mode.

4. The HPI result is less novel than the manuscript implies. The current implementation assumes an ideal value of zero and calculates \(Q_i=100M_i/S_i\), with \(W_i\propto1/S_i\). Under that assumption, the squared standard dependence is a mathematical consequence of the selected HPI formulation. It is an important sensitivity issue, but not a new pollution index or proof that the index is inherently invalid.

5. HPI–HEI correlation is not independent validation. Both indices are calculated from the same concentrations and WHO standards. A high correlation is expected from their shared mathematical construction; it does not independently validate either index.

6. The regulatory interpretation must be more precise. Drinking-water guidelines applied to raw river-water measurements are a potable-use screening comparison. They are not automatically ambient ecological water-quality criteria, nor do they establish the condition of treated drinking water.

7. The seasonal analysis is underpowered. The manuscript acknowledges paired seasonal study counts of only three to five. It should report uncertainty and call the result inconclusive, not interpret non-significance as proof that seasons do not matter.

Required reanalysis
- Reclassify every water measurement by analytical technique, filtration status, digestion protocol, and reported LOD/LOQ.
- Compare methods within the same study wherever possible.
- If there are insufficient within-study comparisons, describe between-study differences as associations, not analytical-method effects.
- Use hierarchical or study-clustered models; report the number of independent studies, not just the number of observations.
- Recalculate exceedance estimates with study-level resampling and appropriate small-sample uncertainty.
- Recalculate HPI under alternative standards, panels, missing-analyte rules and detection-limit assumptions.
- Compare the conventional HPI against a clearly defined unweighted alternative, but do not label one as objectively correct without a defensible policy rationale.
- Separate potable-guideline screening from ambient ecological criteria throughout the abstract, results, figures and conclusion.
- Treat the 25 km monitoring buffer as an operational sensitivity threshold, not proof that a river segment is actually monitored.
Recommended positioning

Can Published River-Water Metal Measurements in Bangladesh Be Compared? An Analytical-Quality, Regulatory-Benchmark, and Spatial-Evidence Audit

Potential journal route: Environmental Pollution as the first target, with Environmental Monitoring and Assessment as a more conservative alternative. Confirm current scope, indexing and publication terms before submission; I have not independently verified their current quartile or indexing status here.

Paper 5 — sediment_spatial_ml
Strongest methodological opportunity, but not ready
This manuscript has a potentially more original question than a conventional pollution map:
When can a model trained on scattered literature-derived river observations be trusted to predict concentrations in unsampled river reaches?

That is worth investigating. The manuscript's use of coordinate-grouped, leave-one-river-out, leave-one-study-out and forward-time validation is directionally appropriate.

But one important methodological claim currently fails verification.

Critical: the implementation is not demonstrably the published Meyer–Pebesma AOA method.

The manuscript says it implements Meyer–Pebesma AOA using cross-validated training distances. However, the current compute_aoa_dissimilarity() implementation in src/features/metrics.py calculates training distances to the nearest non-identical training point. It does not, in that function, exclude observations belonging to the same cross-validation fold.

The original Meyer–Pebesma method calculates the training DI using the nearest training observation not in the same CV fold. The upper-whisker threshold is then derived from those cross-validated training DI values. 

besjournals.onlinelibrary.wiley.com+1

The difference is material. The reported 31.15% sediment AOA and 0.23% water AOA cannot be treated as verified canonical Meyer–Pebesma AOA results until the implementation is corrected or independently demonstrated to be equivalent.

Other major weaknesses

1. Small effective sample size. The sediment model has 134 observations, but only 37 unique coordinates across 11 studies. This is a small and clustered dataset for a six-metal national spatial prediction exercise.

2. Coordinate quality is mixed. The repository reports 49 Tier-1 GPS stations and 40 Tier-2 inferred or approximate locations among the 89 georeferenced stations. A coordinate derived from a river bounding box or district centroid is not equivalent to a GPS sample point. A model that uses both needs coordinate-uncertainty sensitivity analyses.

3. Model selection may be optimistic. The manuscript reports the best-performing estimator across multiple models and validation regimes. If the same CV results are used both to select the winning estimator and to report its performance, the reported best score is optimistic. Use nested selection or pre-specify a primary model and report the full benchmark.

4. SHAP is not source apportionment. Industrial-hub distance being an important predictor does not prove that industrial discharge caused the observed concentrations. Distance to industrial hubs may also proxy for urbanization, river identity, sampling density and publication bias.

5. The risk map is a screening exercise. Håkanson RI values based on predicted concentrations and Upper Continental Crust backgrounds are not direct measurements of biological effects or bioavailable toxicity. A 10,000-iteration simulation cannot compensate for an inappropriate background value or an unvalidated predictive model.

6. Monte Carlo uncertainty is incomplete if it only propagates residual covariance. It should distinguish residual uncertainty, parameter/model uncertainty, input uncertainty and geospatial uncertainty. PSD correction of a covariance matrix does not itself validate the assumed multivariate-normal residual model.

7. The surface-water negative-transferability result is useful, but it does not validate sediment predictions. It demonstrates that the water dataset is unsuitable for the proposed transfer task. It is not independent validation of the sediment model.

Required reanalysis
- Implement canonical fold-aware AOA, with fold definitions matching the spatial or study-level validation regime.
- Derive feature weights using training data only in each relevant validation step.
- Report AOA coverage separately by metal and model; then define any joint multi-metal domain explicitly.
- Re-run AOA with Tier-1 GPS-only data and compare it against the Tier-1 + Tier-2 analysis.
- Use nested model selection or a pre-registered primary model.
- Report all model results, not just the winning result.
- Test spatially blocked and leave-one-study-out performance with uncertainty intervals.
- Run sensitivity analyses using alternative sediment background references.
- Describe RI as a model-derived ecological screening index, not measured ecological harm.
- Do not publish a national sediment risk map outside the verified AOA.
Recommended positioning

Spatial Transferability and Applicability Limits of Literature-Derived Heavy-Metal Models Across Bangladesh's River Sediment Network

Potential journal route: Journal of Environmental Management or Ecological Indicators after methodological correction. Journal of Hazardous Materials is an ambitious target, but I would not submit the current version there.

Paper 3 — systematic_evidence_map
Rebuild the review before submission
The idea is still useful, but the current framing is too broad.

Pandit et al. already published a PRISMA review of Bangladesh river-water metals. Hasi et al. synthesized 100 studies across soil, water, plants and sediments. Hoque et al. published a 2026 evidence map of 204 primary river-health studies. 

pubmed.ncbi.nlm.nih.gov+2

The repository's defensible contribution is therefore not a first national synthesis. It could be a critical evidence audit of analytical quality, comparability, coordinate precision and the limits of national inference.

Major weaknesses
- Search stops in March 2025. It misses the 2025–26 literature that now competes with the manuscript.
- The screening trail is not record-level reproducible.
- Extraction was performed by a single curator. Automated checks do not replace independent extraction or reviewer verification.
- The P10 Cd error contaminates sediment results.
- The claimed 8-domain CEE appraisal needs a clearly justified rubric, explicit domain definitions, scoring rules and evidence for each judgement.
- The manuscript's 557-record headline should distinguish trace-metal observations from bulk physicochemical records.
- The Cr meta-regression OR of 33.95 has a very wide reported confidence interval. It should be presented as an unstable exploratory association unless a robust small-cluster analysis supports it.
- The claim that the review is the first comprehensive PRISMA/ROSES review should be removed or narrowly qualified.
My recommendation: do not submit Paper 3 in its current form. Either:
1. Integrate its strongest analytical-quality appraisal into Paper 2 and avoid two overlapping papers built on the same water dataset; or
2. Rebuild Paper 3 as a genuinely distinct systematic evidence audit, updating the search to December 2026 and documenting every screening and extraction decision.
I favour option 1 for the first submission.

Paper 4 — geospatial_data_descriptor
Hold until data integrity is resolved
The relational database, coordinate provenance and HydroRIVERS links could form a useful research asset. A properly documented database can be publishable even when its source measurements are heterogeneous.

But a data descriptor is not a way to publish an unverified compilation.

Weaknesses
- P10 Cd is wrong in the current data.
- The permanent DOI is pending.
- The license for the data itself needs to be explicit; an MIT code license does not automatically license the dataset.
- The 89 georeferenced stations include both exact and approximate coordinates.
- The 133 descriptive gazetteer entries should not be presented as geospatially resolved sampling stations.
- The 557-row denominator needs a data dictionary that distinguishes water-metal, sediment-metal and bulk water-quality records.
- The dataset must preserve original reported values and harmonized values separately, with traceable conversions.
- The data descriptor needs to explain what users can do with the dataset that cannot be done from the existing reviews and published supplementary tables.
Required data release

Before submission, provide:
- A permanent Zenodo DOI.
- A clear CC BY or other appropriate data license.
- A versioned data dictionary.
- Primary-source references for every observation.
- PDF page/table/row provenance.
- Original concentration, original unit, converted concentration, dry/wet basis and conversion rule.
- Analytical method, digestion, filtration, LOD/LOQ and nondetect handling.
- Coordinate precision tier and location uncertainty.
- Relational schema and reproducible database-generation scripts.
- A changelog and data-quality report.
Potential journal route: Data in Brief after the database is corrected and released. I would not target Scientific Data until the dataset has a stronger independent utility, complete metadata and a defensible data-release package.

7. Final candidate ranking
These scores are my qualitative assessment of novelty and defensibility after remediation, not journal acceptance probabilities.
Rank	Candidate	Novelty potential	Current readiness	Recommendation
1	Paper 2 – Surface-water synthesis	High	Moderate–low	Develop and submit first after statistical reanalysis
2	Paper 5 – Sediment spatial ML	High	Low	Rebuild AOA and validation before submission
3	Paper 3 – Systematic evidence map	Moderate	Low	Merge key appraisal with Paper 2 or rebuild as a distinct review
4	Paper 4 – Geospatial data descriptor	Moderate	Low	Publish after correcting data and minting DOI
—	Paper 1 – Original sediment ML prototype	Low in current form	Retired	Do not revive as a separate manuscript
—	Paper 6 – Soil-crop bioaccumulation prototype	Low in current form	Retired	Do not revive without genuine paired measurements

Why Paper 2 wins
Paper 2 has three advantages:
1. Its water dataset is not affected by the P10 sediment error.
2. Its strongest contribution—analytical comparability and regulatory interpretation—is distinguishable from another conventional river pollution assessment.
3. Its scope can be made narrow enough to avoid duplicating the full systematic evidence map.
But it only wins if the instrument comparison and index claims survive the reanalysis. If they do not, the paper must be reframed rather than preserving attractive but unsupported statistics.

8. Publication roadmap: the order I would actually follow
Phase 0 — Freeze and establish provenance
Mandatory gate
- Create a tagged baseline commit.
- Record SHA-256 hashes for all primary PDFs, raw files and derived outputs.
- Lock Python and package versions.
- Identify every manuscript result and the exact script/output that generates it.
- Maintain a machine-readable result-to-source ledger.
Exit condition: every reported number has a traceable source and reproducible derivation.

Phase 1 — Correct the scientific data
Mandatory gate
- Correct P10 Cd from the primary PDF.
- Re-audit all P01–P28 metal values, units, basis, methods and coordinates.
- Independently verify every extreme value and ambiguous extraction.
- Have a second reviewer independently re-extract at least a substantial, pre-specified sample; ideally, independently verify all observations used in primary results.
- Rebuild CSV, Parquet and SQLite outputs from the corrected source tables.
Exit condition: no unresolved source-to-database discrepancies; tests verify values, not just row counts.

Phase 2 — Update the literature review
- Search Scopus, Web of Science, PubMed and Google Scholar through the actual submission date.
- Save full search strings, dates and exported records.
- Reconcile Pandit 2025, Hasi 2025, Das 2025, Hoque 2026 and the new primary studies.
- Record why each included and excluded study meets or fails the eligibility criteria.
- Re-run the novelty matrix for all four active manuscripts.
Exit condition: no broad novelty claim remains unsupported by a current comparative literature review.

Phase 3 — Complete Paper 2 first
- Rebuild instrument comparisons with study-level dependence.
- Recalculate exceedances with correct denominators and uncertainty.
- Audit the HPI formula and all sensitivity analyses.
- Separate potable screening from ambient ecological interpretation.
- Re-run the spatial coverage analysis with coordinate-tier sensitivity.
- Rewrite the abstract and conclusions around what the published evidence can actually support.
Exit condition: all primary claims remain true under the pre-specified sensitivity analyses.

Phase 4 — Rebuild Paper 5 independently
- Correct the AOA implementation.
- Re-run fold-aware AOA under spatial and study-level validation.
- Re-run Tier-1-only and mixed-coordinate analyses.
- Address model-selection optimism.
- Reassess risk maps with background-value and uncertainty sensitivity.
- Restrict inference to supported reaches.
Exit condition: the prediction domain is demonstrably supported by validation, not merely by a distance threshold.

Phase 5 — Decide on Papers 3 and 4
- Decide whether Paper 3 is merged into Paper 2 or rebuilt with a distinct RQ.
- Correct and version the Paper 4 dataset.
- Mint the DOI, add a license and publish a reproducible data release.
- Check that Paper 2, Paper 3 and Paper 4 are not redundant publications of the same contribution.
Exit condition: each manuscript has a distinct research question, contribution, dataset description and results.

Phase 6 — Independent pre-submission review
- Ask a researcher who did not build the pipeline to reproduce the primary tables and figures.
- Ask an environmental chemist to audit analytical methods and regulatory interpretations.
- Ask a statistician to review clustered comparisons, meta-regression and validation.
- Compile the manuscripts from a clean environment.
- Re-run all tests and archive the complete outputs.
Exit condition: the paper can withstand a reviewer asking, “Show me exactly where this number came from.”

9. The first manuscript I would prepare
I would begin with Paper 2, but I would change its central message.

Proposed title

Can Published River-Water Metal Measurements in Bangladesh Be Compared? An Audit of Analytical Quality, Regulatory Benchmarks, and Spatial Evidence Gaps

Research questions
1. How do analytical technique, filtration, digestion and reporting quality affect the comparability of published river-water metal measurements?
2. How do the choice and interpretation of regulatory benchmarks change the reported exceedance profile?
3. How sensitive are HPI-based conclusions to standard selection, metal panels, missing observations and weighting?
4. How geographically representative is the published monitoring evidence, accounting for coordinate uncertainty and river-network structure?
Results that should be retained only if they survive reanalysis
- High-sensitivity versus Flame-AAS differences.
- ECR 1997 versus ECR 2023 exceedance differences.
- Dissolved versus unfiltered/total-recoverable differences.
- HPI weighting concentration and panel sensitivity.
- Spatial monitoring gaps and their uncertainty.
No number should be carried forward simply because it appears in the current PDF. Every headline result must be regenerated from the corrected data and independently checked.

Final decision
Do not submit any of the four active manuscripts yet. The P10 error alone blocks Paper 3 and Paper 4, and the AOA implementation mismatch blocks the central methodological claim in Paper 5. Paper 2 is the best first candidate because it can be separated from those two defects, but its statistical and regulatory claims still require a proper reanalysis.

The repository is now much better organized than the original portfolio. It has a useful data architecture, explicit retired manuscripts, reproducible scripts and a more honest record of some limitations. However, the phrase “scientifically remediated” in the audit document is premature while a known extraction error remains in the active data and a central AOA implementation has not been shown to match the cited method.

My recommendation is to make Paper 2 the first controlled publication project, not to rush four submissions. One paper with independently verified data, defensible statistics and a genuinely differentiated contribution is worth more than four polished manuscripts carrying unresolved scientific errors.