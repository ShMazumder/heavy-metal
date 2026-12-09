# Cover Letter for Submission to Journal of Hazardous Materials

**To:**  
The Editors-in-Chief  
*Journal of Hazardous Materials*  
Elsevier  

**Subject:** Submission of Original Research Article: *"Industrial-Proximity-Aware River-Network Machine Learning, Meyer–Pebesma Area of Applicability, and Probabilistic Multi-Metal Risk Forecasting Across the Bengal Delta"*

Dear Editors-in-Chief,

We are pleased to submit our original research manuscript titled **"Industrial-Proximity-Aware River-Network Machine Learning, Meyer–Pebesma Area of Applicability, and Probabilistic Multi-Metal Risk Forecasting Across the Bengal Delta"** for consideration for publication in *Journal of Hazardous Materials*.

### Overview and Key Contributions
Literature-compiled trace-metal inventories across large deltaic river basins frequently suffer from acute skewness, uneven multi-element monitoring coverage, and spatial autocorrelation around industrial zones. Conventional tabular machine-learning studies often evaluate models with ungrouped random cross-validation and publish unmasked continental or national prediction maps without testing environmental applicability domains. In this manuscript, we build and audit a complete spatial machine-learning and probabilistic risk forecasting pipeline across all 55,668 HydroRIVERS reaches of the Bengal Delta:

1. **Leakage-Free Multi-Regime Validation & Nested Bayesian Regularization:** Benchmarking ten model families across coordinate-grouped 5-fold, Leave-One-River-Out (LORO), Leave-One-Study-Out (LOSO), and forward-time ($\text{pre-}2016 \to \ge 2016$) splits shows that sediment Ni maintains strong cross-basin transferability ($R^2_{\log}=0.7354$ grouped; $0.4968$ LORO; $0.6967$ LOSO), whereas dissolved water ensembles overfit unseen basins unless regularized with nested Optuna tuning or supplemented with deduplicated external literature records.
2. **Industrial-Corridor Proximity Drivers Aligned with Source Apportionment:** UTM Zone 45N (`EPSG:32645`) proximity to seven canonical industrial hubs---summarized via `min_dist_industrial_km`---ranks first in TreeSHAP global attribution for both surface water ($0.0953\ \log_{10}$ units) and bed sediment ($0.0328$), outweighing natural discharge and catchment size.
3. **Meyer–Pebesma Area of Applicability (AOA) Auditing & Literature Augmentation:** Six-metal AOA filtering demonstrates that empirical data currently support $29.07\%$ ($16,182/55,668$) of Bengal Delta reaches for sediments and just $0.24\%$ ($134$ reaches) for primary surface water, expanding $8.2$-fold to $1,098$ reaches ($1.97\%$) after unit-harmonized augmentation from Hasi et al. (2025).
4. **Correlated 10,000-Iteration Monte Carlo Risk Propagation:** Positive-semidefinite log-covariance residual sampling yields realistic joint-metal exceedance estimates within AOA envelopes ($\mathrm{HI}=5.563\text{–}5.705$, $\Pr(\mathrm{HI}>1)=0.8381\text{–}0.8486$, $\Pr(\mathrm{CR}>10^{-4})=0.8998\text{–}0.9135$, and sediment $\mathrm{RI}=459.34$).

### COPE Companion-Work Disclosure
In accordance with COPE transparency guidelines, we note that companion manuscripts in our broader research program focus separately on PRISMA systematic evidence appraisal, statutory drinking-water compliance audits, and curated geospatial data publishing, whereas a parallel Track B companion evaluates terrestrial soil-to-crop dietary bioaccumulation (`paper_6_soil_crop_bioaccumulation`). There is no duplicate data or analytical overlap with this manuscript, which addresses river-network predictive modeling, Meyer–Pebesma AOA diagnostics, and correlated aquatic Monte Carlo forecasting.

### Author Confirmations
- The manuscript is original, has not been published previously, and is not under consideration elsewhere.
- All authors have approved the manuscript for submission and declare no competing interests.
- All data, benchmark CSVs, and Python workflows are archived in the project repository.

Thank you very much for your consideration.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
