# Cover Letter for Submission to *Journal of Hazardous Materials*

**To:**  
The Editors-in-Chief  
*Journal of Hazardous Materials* (Elsevier — Subscription / Green OA Option)

**Subject:** Submission of Research Article: *"Stress-Testing River-Network Machine Learning for Trace Metals in the Bengal Delta: Spatial-Block Generalization Limits, Meyer--Pebesma Area of Applicability, and Why Multi-Metal National Risk Extrapolation Fails"*

Dear Editors-in-Chief,

We are pleased to submit our manuscript titled **"Stress-Testing River-Network Machine Learning for Trace Metals in the Bengal Delta: Spatial-Block Generalization Limits, Meyer--Pebesma Area of Applicability, and Why Multi-Metal National Risk Extrapolation Fails"** for consideration in *Journal of Hazardous Materials*.

### Key Contributions
1. **Exposing Autocorrelation and Temporal Leakage via Spatial Blocking:** Benchmarking 11 estimators across 680 model--metal--regime evaluations (`107` sediment rows / `37` coordinates vs.\ `84` surface-water rows / `23` coordinates as a negative contrast) demonstrates that while coordinate-grouped 5-fold CV yields positive sediment skill for Ni ($R^2_{\log}=0.6834$), As ($0.6241$), Pb ($0.4348$), and Cd ($0.3590$), enforcing `10--50 km` DBSCAN spatial blocks collapses As ($-0.3545$ to $-0.1250$), Pb ($-0.1674$ to $-0.1330$), Cd ($-0.0701$ to $-0.0209$), and Cu ($-0.4799$) below zero. Enforcing strict station-, coordinate-, and study-disjoint forward-time evaluation eliminates Cu/Ni ($N=5$ in 1 study) and turns As, Pb, and Cr negative.
2. **Isolating Nickel as the Sole Out-of-Basin Transferable Target:** Only bed-sediment Ni transfers consistently across `10--50 km` spatial blocks ($R^2_{\log}=0.3865$, $\text{CCC}_{\log}=0.5501$), `LORO` ($0.3930$), and `LOSO` ($0.4283$, Random Forest), while primary surface water fails across all spatial blocks ($\text{Pb } 25\ \mathrm{km}=-0.1319$).
3. **Strict AOA Interpretation & Pre-Specified Suppression of Multi-Metal Risk Mapping:** Canonical Meyer--Pebesma AOA limits multivariate six-metal sediment training support to $26.55\%$ ($14,781/55,668$) of reaches. Because AOA quantifies feature proximity rather than accuracy and only 1 of 6 sediment metals passes `LORO`, our pre-specified gate deliberately suppresses speculative national six-metal Håkanson $\mathrm{RI}$ Monte Carlo extrapolation.

### COPE & Prior-Work Disclosures
Companion manuscripts in this program strictly address (1) the merged PRISMA/ROSES systematic review and ECR 2023 statutory synthesis (*Environmental Research*) and (2) database construction and FAIR packaging (*Data in Brief*). No archived or exploratory draft from this repository has ever been submitted, presented, or posted elsewhere. All four authors approve this submission and declare no competing interests.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
