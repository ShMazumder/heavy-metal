# Cover Letter for Submission to Science of The Total Environment

**To:**  
The Editors-in-Chief  
*Science of The Total Environment* (STOTEN)  
Elsevier  

**Subject:** Submission of Original Research Article: *"Machine Learning Prediction of Soil-to-Crop Heavy Metal Bioaccumulation, WHO Threshold Exceedance, and Probabilistic Dietary Risk in Bangladesh"*

Dear Editors-in-Chief,

We are pleased to submit our original research manuscript titled **"Machine Learning Prediction of Soil-to-Crop Heavy Metal Bioaccumulation, WHO Threshold Exceedance, and Probabilistic Dietary Risk in Bangladesh"** for consideration for publication in *Science of The Total Environment*.

### Overview and Key Contributions
Literature syntheses of soil-to-crop heavy metal contamination are frequently used to train food-chain risk models, yet most prior benchmarks overlook study provenance mismatches, missing soil chemistry controls (e.g., pH and organic carbon), and cross-publication data leakage. In this study, we extract and audit 94 paired agricultural soil-and-crop observations across 23 plant species, 6 administrative divisions, and 38 primary studies from Hasi et al. (2025) and establish an objective, leakage-free machine-learning and probabilistic dietary risk framework:

1. **Automated Coordinate-Aligned Extraction & Provenance Tracking:** Character-level bounding-box table parsing links Tables 1 and 3 cleanly while explicitly tracking exact same-study soil pairings ($n=23$) vs. division-median fallback pairings ($n=71$).
2. **Strict `LOSO_Study` and `LODO_Division` Benchmarking:** Benchmarking seven regression models reveals that only crop Zn attains robust continuous out-of-study predictability ($\text{SVR\_RBF}$ $R^2_{\log}=0.2085$, $\rho=0.4949$), candidly demonstrating the physiological ceiling imposed by omitting pH and organic carbon in literature syntheses.
3. **Actionable WHO/FAO Exceedance Classification:** Binary compliance screening achieves strong cross-region utility for crop Zn (`CatBoost_Cls` $\mathrm{AUROC}=0.8639$ `LODO_Division`, $0.8367$ `LOSO_Study`) and moderate screening power for Cr ($0.6520$ `LOSO_Study`) and Cd ($0.6044$ `LOSO_Study`), alongside high observed threshold exceedances for As ($73.7\%$), Pb ($68.5\%$), Cd ($48.8\%$), and Cr ($44.3\%$).
4. **TreeSHAP Provenance Leakage Discovery & 10,000-MC Dietary Risk:** TreeSHAP reveals that `soil_match_exact` ranks ahead of bulk soil concentration for Pb ($0.09558$ vs. $0.03516$) and Cd ($0.08955$ vs. $0.08518$), providing a critical methodological warning for future environmental ML studies. Probabilistic 10,000-iteration Monte Carlo risk propagation identifies staple cereal consumption as the dominant adult dietary risk ($\Pr(\mathrm{THQ}>1)$: $91.85\%$ As, $78.84\%$ Cr, $63.80\%$ Pb, $54.91\%$ Cd).

### COPE Companion-Work Disclosure
This terrestrial soil-to-crop bioaccumulation and dietary exposure study is a strictly separated companion to our spatial hydrographic modeling manuscript (`paper_5_spatial_ml_risk`, targeting *Journal of Hazardous Materials* on river-network AOA and sediment/water ecological risk) and prior descriptive river syntheses. No food-chain data, crop classification benchmarks, or dietary THQ simulations overlap with any sibling manuscript.

### Author Confirmations
- The manuscript is original, has not been published previously, and is not under consideration elsewhere.
- All authors have approved the manuscript for submission and declare no competing interests.
- All parsed datasets, benchmark CSVs, and Python workflows are archived in the project repository.

Thank you very much for your consideration.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
