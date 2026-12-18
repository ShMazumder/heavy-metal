"""Read-only publication checks. Run from repository root with the project Python."""
import csv
import sqlite3
import zipfile
from pathlib import Path

import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.model_selection import GroupKFold

base = Path("data/processed")
ml = Path("data/results/sediment_spatial_ml")
for path in sorted(base.glob("*.csv")):
    with path.open(newline="") as stream:
        rows = csv.DictReader(stream)
        print(path.name, sum(1 for _ in rows), len(rows.fieldnames))
db = sqlite3.connect(f"file:{base}/heavy_metal.db?mode=ro", uri=True)
print("FK violations", db.execute("pragma foreign_key_check").fetchall())
db.close()
with zipfile.ZipFile("manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip") as bundle:
    print("Deposit mismatches", [n for n in bundle.namelist()
          if (base / n).is_file() and bundle.read(n) != (base / n).read_bytes()])
water = pd.read_csv(base / "water_data.csv").dropna(subset=["Pb_mg_L"])
print(water.assign(above=water.Pb_mg_L > .01).groupby("Water_Phase_Class").above.agg(["sum","size"]))
scores = pd.read_csv(ml / "cv_benchmark_all_models.csv")
print(scores.groupby("CV_Regime").size())
print(scores.query("Matrix=='Sediment' and Metal=='Ni' and Model=='RandomForest'")[
    ["CV_Regime","R2_log","R2_native","CCC_native","Support_Tier"]].to_string(index=False))
d = pd.read_parquet(ml / "sediment_modeling_table.parquet").dropna(subset=["Ni_mg_kg_dw"])
print(d.groupby("River").size(), "GPS rows", d.Is_Tier1_GPS.sum())
partitions = set()
for radius in (10,25,50):
    blocks = DBSCAN(eps=radius,min_samples=1).fit_predict(d[["utm_x_km","utm_y_km"]])
    k = len(set(blocks))
    if k < 2:
        print(radius,"insufficient blocks")
        continue
    folds = list(GroupKFold(min(5,k)).split(d,groups=blocks))
    partitions.add(frozenset(frozenset(test) for _,test in folds))
    print(radius,k,[(len(j),len(set(d.iloc[i].Study_ID)&set(d.iloc[j].Study_ID))) for i,j in folds])
print("Unique Ni test partitions",len(partitions))
