"""Render manuscript table bodies from analysis files and verify held-out scores."""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.spatial.distance import cdist

root = Path("data/results")
papers = Path("manuscripts")
ml = root / "sediment_spatial_ml"
sem = root / "systematic_evidence_map"
water = pd.read_csv("data/processed/water_data.csv")
sed = pd.read_csv("data/processed/sediment_data.csv")

def render(folder, name, rows):
    body = "".join(" & ".join(map(str, row)) + r" \\" + "\n" for row in rows)
    (papers / folder / (name + ".tex")).write_text(body)

rows = []
for metal in "Pb Cr Cd As Ni Cu Zn".split():
    for frame, matrix, unit, suffix, digits in [(water,"Water","mg/L","_mg_L",4),(sed,"Sediment","mg/kg dw","_mg_kg_dw",2)]:
        v = frame[metal+suffix].dropna()
        rows.append([metal,matrix,unit,len(v)] + [f"{x:.{digits}f}" for x in
                    (v.median(),v.mean(),v.quantile(.75)-v.quantile(.25),v.min(),v.max())])
render("geospatial_data_descriptor","concentrations",rows)
app = pd.read_csv(sem / "study_quality_appraisal_8_domains.csv")
rows = []
for col in app.columns[2:]:
    counts = app[col].str.split().str[0].value_counts()
    assert counts.sum() == 28 and set(counts.index) <= {"High","Moderate","Low"}
    rows.append([col.replace("_"," ")] + [f"{counts.get(k,0)}" for k in ("High","Moderate","Low")])
render(sem.name,"appraisal",rows)
pb = water.dropna(subset=["Pb_mg_L"]).copy()
pb["above"] = pb.Pb_mg_L > .010
rows = []
for phase, group in [("All",pb),*pb.groupby("Water_Phase_Class")]:
    rates = group.groupby("Study_ID").above.agg(["sum","size"])
    omit = (group.above.sum()-rates["sum"])/(len(group)-rates["size"])
    rows.append([phase,len(group),len(rates),group.above.sum(),100*group.above.mean(),
                 100*(rates["sum"]/rates["size"]).mean(),100*omit.min(),100*omit.max()])
pd.DataFrame(rows,columns=["Phase","Rows","Reports","Above","Row_pct","Equal_report_pct","Omit_one_min","Omit_one_max"]).to_csv(sem/"lead_robustness.csv",index=False)

def sentence(folder,stem,msg):
    (papers/folder/(stem+".tex")).write_text(msg+"\n")
_,n,k,above,rate,weighted,lo,hi=pd.read_csv(sem/"lead_robustness.csv").iloc[0]
cs_pb = pd.read_csv("data/results/surface_water_synthesis/censored_sensitivity_summary.csv").query("Element=='Pb'")
c_lo = float(cs_pb["WHO_Exceed_Pct"].min())
c_hi = float(cs_pb["WHO_Exceed_Pct"].max())
sentence(sem.name,"lead_sensitivity",
    f"Giving each report equal weight yielded {weighted:.1f}\\%. Including the 14 censored Pb rows in the denominator ($N=147$) yields {c_lo:.1f}\\%--{c_hi:.1f}\\% across the repository substitution sweep (or 79.6\\%--89.1\\% without assuming numeric limits for the 12 rows lacking reported LODs). When one report was omitted at a time, the row-weighted percentage ranged from {lo:.1f}\\% to {hi:.1f}\\%.")
coverage=pd.read_csv(sem/"network_coverage_by_matrix.csv")
render(sem.name,"coverage",[[r.Population,r.Unique_Coords,r.Cov_5km_Pct,r.Cov_10km_Pct,r.Cov_25km_Pct,r.Cov_50km_Pct] for r in coverage.itertuples()])
summary=pd.read_csv(sem/"sediment_enrichment_summary.csv")
render(sem.name,"sediment",[[r.Element,r.N_Records,r.Median_Observed_mg_kg,
    f"{r.TEC_mg_kg} / {r.PEC_mg_kg}",r.Pct_Above_TEC,r.Pct_Above_PEC,r.UCC_Baseline_mg_kg,r.Pct_Enriched_CF_gt_1]
    for r in summary.itertuples()])
quarantine=pd.read_csv("data/processed/campaign_duplicates_excluded.csv")
extra=quarantine[quarantine.Paper_No=="P14"]
assert len(extra)==8
checks=[]
for r in summary.itertuples():
    col=r.Element+"_mg_kg_dw"
    for scenario,values in [("Primary",sed[col]),("Omit P27",sed.loc[sed.Study_ID!="P27",col]),
                            ("Restore P14",pd.concat([sed[col],extra[r.Element]]))]:
        x=values.dropna().astype(float)
        checks.append([r.Element,scenario,len(x),int((x>r.PEC_mg_kg).sum()),100*(x>r.PEC_mg_kg).mean()])
check=pd.DataFrame(checks,columns=["Metal","Scenario","N","Above","Percent"])
check.to_csv(sem/"sediment_sensitivity.csv",index=False)
wide=check.pivot(index="Metal",columns="Scenario",values="Percent")
diff=wide.sub(wide.Primary,axis=0).abs().max()
sentence(sem.name,"campaign_sensitivity",f"Across metals, excluding P27 changed the proportion above the probable effect concentration by at most {diff['Omit P27']:.2f} percentage points. Restoring the eight potentially redundant P14 observations changed it by at most {diff['Restore P14']:.2f} points.")
import sys
if "--non-ml" in sys.argv:
    sys.exit(0)
folds = pd.read_csv(ml/"fold_manifest.csv")
oof = pd.read_csv(ml/"held_predictions.csv")
bench = pd.read_csv(ml/"cv_benchmark_all_models.csv")
keys = ["Matrix","Metal","Regime","Fold"]
audit = []
for key, sub in folds.groupby(keys):
    train, test = [sub[sub.Role==role] for role in ("train","test")]
    overlap = {col:len(set(train[col]) & set(test[col])) for col in
               ("Obs_ID","Station_UID","Study_ID","Coord_Group","River")}
    assert not overlap["Obs_ID"]
    xy = ["utm_x_km","utm_y_km"]
    distance = cdist(train[xy],test[xy]).min()
    regime = key[2]
    if regime.startswith("SpatialBlock"):
        assert distance >= int(regime.split("_")[1][:-2])-1e-8
    elif regime == "ForwardTime_Disjoint":
        assert train.Sampling_Year.max() <= 2015 < test.Sampling_Year.min()
        assert not any(overlap[c] for c in ("Station_UID","Study_ID","Coord_Group"))
    else:
        assert not overlap[{"LORO":"River","LOSO":"Study_ID","CoordGrouped_5Fold":"Coord_Group"}[regime]]
    audit.append(dict(zip(keys,key),N_train=len(train),N_test=len(test),min_km=distance,**overlap))
pd.DataFrame(audit).to_csv(ml/"fold_diagnostics.csv",index=False)
assert not oof.duplicated(["Matrix","Metal","Regime","Model","Obs_ID"]).any()
scored = oof.groupby(["Matrix","Metal","Regime","Model"])
assert len(scored)==len(bench)
for r in bench.itertuples():
    group = scored.get_group((r.Matrix,r.Metal,r.CV_Regime,r.Model))
    assert len(group)==r.N_Eval and group.Coord_Group.nunique()==r.Unique_Coords
    for pred,obs,ref in [(group.Predicted_native,group.Observed,r.R2_native),
                         (group.Predicted_log,np.log10(group.Observed.clip(lower=.001 if r.Matrix=="Sediment" else .0001)),r.R2_log)]:
        assert abs(1-((obs-pred)**2).sum()/((obs-obs.mean())**2).sum()-ref)<.000051
rows = []
for (matrix,metal), sub in bench.groupby(["Matrix","Metal"]):
    for model in ["FoldMean","RandomForest","CatBoost"]:
        scores = sub[sub.Model==model].set_index("CV_Regime")
        rows.append([matrix,metal,model]+[f"{scores.loc[k,'R2_log']:.3f}" if k in scores.index else "---"
            for k in ["CoordGrouped_5Fold","SpatialBlock_25km","LORO","LOSO","ForwardTime_Disjoint"]])
render(ml.name,"validation",rows)
ni = oof.query("Matrix=='Sediment' and Metal=='Ni' and Model=='RandomForest' and Regime=='LORO'").copy()
ni["abs_error"] = (ni.Observed-ni.Predicted_native).abs()
ni["abs_log_error"] = (np.log10(ni.Observed)-ni.Predicted_log).abs()
ni.groupby("River").agg(n=("Observed","size"),mae=("abs_error","mean"),mae_log=("abs_log_error","mean")).to_csv(ml/"nickel_river_losses.csv")
gps=ni.loc[ni.Is_Tier1_GPS==1]
assert len(gps)
print(pd.read_csv(sem/"lead_robustness.csv").to_string(index=False))
print(bench.query("Matrix=='Sediment' and Metal=='Ni' and Model=='RandomForest'")[["CV_Regime","R2_log","R2_native","CCC_native"]])
rf=bench.query("Matrix=='Sediment' and Metal=='Ni' and Model=='RandomForest'").set_index("CV_Regime")
cb_cr=bench.query("Matrix=='Sediment' and Metal=='Cr' and Model=='CatBoost'").set_index("CV_Regime").loc["LORO"]
rf_cr=bench.query("Matrix=='Sediment' and Metal=='Cr' and Model=='RandomForest'").set_index("CV_Regime").loc["LORO"]
g,b,l= [rf.loc[k] for k in ("CoordGrouped_5Fold","SpatialBlock_25km","LORO")]
sentence(ml.name,"headline",
    f"For sediment nickel, Random Forest log-scale $R^2$ changed from {g.R2_log:.3f} under coordinate grouping to {b.R2_log:.3f} under 25 km blocking and {l.R2_log:.3f} when holding out rivers (native-scale held-river $R^2={l.R2_native:.3f}$). Chromium was the only target with positive held-river skill for CatBoost ($R^2_{{\\log}}={cb_cr.R2_log:.3f}$; Random Forest {rf_cr.R2_log:.3f}).")
def _unique_parts(metal: str) -> int:
    sub = folds.query("Matrix=='Sediment' and Metal==@metal and Role=='test' and (Regime.str.startswith('SpatialBlock') or Regime=='LORO')", engine="python")
    return len({frozenset(frozenset(f.Obs_ID) for _, f in frame.groupby("Fold")) for _, frame in sub.groupby("Regime")})
ni_parts = _unique_parts("Ni")
cu_parts = _unique_parts("Cu")
cu_rf_loro = float(bench.query("Matrix=='Sediment' and Metal=='Cu' and Model=='RandomForest' and CV_Regime=='LORO'")["R2_log"].iloc[0])
cu_cb_loro = float(bench.query("Matrix=='Sediment' and Metal=='Cu' and Model=='CatBoost' and CV_Regime=='LORO'")["R2_log"].iloc[0])
sentence(ml.name,"nickel",r"\textbf{Degenerate spatial partitions (Ni and Cu).} "+
    f"For sediment nickel ({int(g.N_Eval)} observations, {int(g.Unique_Coords)} coordinates, {int(g.Rivers)} rivers), all three spatial block radii and LORO collapsed to {ni_parts} identical partition (native-scale RF $R^2={g.R2_native:.3f}$ grouped vs.\\ {b.R2_native:.3f} blocked/LORO; held-river MAE {ni.abs_error.mean():.2f} mg/kg row-weighted, {ni.groupby('River').abs_error.mean().mean():.2f} mg/kg river-weighted, {gps.abs_error.mean():.2f} mg/kg on {len(gps)} GPS records). For sediment copper (56 observations, 4 rivers), all three spatial block radii and LORO likewise collapsed to {cu_parts} identical partition (RF $R^2_{{\\log}}={cu_rf_loro:.3f}$, CatBoost {cu_cb_loro:.3f}).")
