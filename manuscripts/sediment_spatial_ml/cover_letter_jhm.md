# Cover Letter for Submission to Journal of Hazardous Materials

**To:**  
The Editors-in-Chief  
*Journal of Hazardous Materials*  
Elsevier  

**Subject:** Submission of Original Research Article: *"Industrial-Proximity-Aware River-Network Machine Learning, Meyer–Pebesma Area of Applicability, and Probabilistic Bed-Sediment Risk Across the Bengal Delta"*

Dear Editors-in-Chief,

We are pleased to submit our original research manuscript titled **"Industrial-Proximity-Aware River-Network Machine Learning, Meyer–Pebesma Area of Applicability, and Probabilistic Bed-Sediment Risk Across the Bengal Delta"** for consideration for publication in *Journal of Hazardous Materials*.

### Overview and Key Contributions
Literature-compiled trace-metal inventories across large deltaic river basins frequently suffer from acute skewness, uneven multi-element monitoring coverage, and spatial autocorrelation around industrial zones. Conventional tabular machine-learning studies often evaluate models with ungrouped random cross-validation and publish unmasked continental or national prediction maps without testing environmental applicability domains. In this manuscript, we build and audit a complete spatial machine-learning and probabilistic bed-sediment risk pipeline across all 55,668 HydroRIVERS reaches of the Bengal Delta, explicitly contrasting bed sediments against surface waters as a negative-transferability control:

1. **Leakage-Free Multi-Regime Validation & Nested Bayesian Regularization:** Benchmarking eleven modeling strategies across coordinate-grouped 5-fold, Leave-One-River-Out (LORO), Leave-One-Study-Out (LOSO), and forward-time ($\text{pre-}2016 \to \ge 2016$) splits shows that sediment Ni maintains strong cross-basin transferability ($R^2_{\log}=0.6577$ grouped; $0.3518$ LORO; $0.6637$ LOSO), whereas surface-water ensembles fail generalization across unseen corridors ($R^2_{\log}\le 0.1086$ grouped, all LOSO $<0$).
2. **Industrial-Corridor Proximity Drivers Aligned with Source Apportionment:** UTM Zone 45N (`EPSG:32645`) proximity to major industrial hubs (`dist_narayanganj_km`, `dist_dhaka_core_km`, and `min_dist_industrial_km`) ranks highest in TreeSHAP global attribution across sediment and water ensembles.
3. **Meyer–Pebesma Area of Applicability (AOA) Guardrails:** Six-metal AOA filtering demonstrates that empirical data currently support $31.15\%$ ($17,343/55,668$) of Bengal Delta reaches for bed sediments and only $0.23\%$ ($127$ reaches) for surface water, justifying deliberate suppression of speculative water-risk mapping.
4. **Correlated 10,000-Iteration Bed-Sediment Monte Carlo Risk Propagation:** Positive-semidefinite log-covariance residual sampling within validated sediment AOA bounds yields a mean reach-median Håkanson Risk Index $\mathrm{RI}=463.25$ (median $474.33$, mean 95th percentile $1,725.74$, $\Pr(\mathrm{RI}\ge 600)=0.3579$), preventing the $+15.5\%$ inflation seen under unmasked extrapolation ($\mathrm{RI}=535.25$).

### COPE Companion-Work Disclosure
In accordance with COPE transparency guidelines, we note that companion manuscripts in this research program focus separately on (1) surface-water regulatory exceedance screening and statutory ECR 2023 compliance audits, (2) a PRISMA/ROSES critical systematic review and 8-domain methodological quality appraisal, and (3) a curated geospatial data descriptor. An earlier exploratory bed-sediment prototype and legacy crop/conference drafts have been retired and consolidated into the present manuscript so there is zero duplicate publication or analytical overlap.

### Author Confirmations
- The manuscript is original, has not been published previously, and is not under consideration elsewhere.
- All authors have approved the manuscript for submission and declare no competing interests.
- All data, benchmark CSVs, and Python workflows are archived in the project repository.

Thank you very much for your consideration.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
