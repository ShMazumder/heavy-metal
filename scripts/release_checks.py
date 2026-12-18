"""Fail closed on stale source checks and inconsistent release mirrors."""
from pathlib import Path
import csv,hashlib,json,sqlite3
import pandas as pd

base=Path('data/processed')
for name,digest in json.loads(Path('data/raw/provenance_sha256_manifest.json').read_text()).items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
db=sqlite3.connect(f"file:{base}/heavy_metal.db?mode=ro",uri=True)
assert not db.execute("pragma foreign_key_check").fetchall()
assert db.execute("pragma integrity_check").fetchone()[0]=="ok"
tables={"water_data":"water_records","sediment_data":"sediment_records","station_hydrorivers_matched":"station_hydrorivers"}
for path in base.glob("*.parquet"):
    if path.stem.endswith("features_hydro"):continue
    name=tables.get(path.stem,path.stem)
    t=pd.read_parquet(path)
    sql=pd.read_sql_query(f'SELECT * FROM "{name}"',db)
    csv_frame=pd.read_csv(path.with_suffix(".csv"),keep_default_na=False,na_values=[""])
    for other in [sql,csv_frame]:
        assert list(t)==list(other),(name,list(t),list(other))
        for col in t:
            a,b=t[col],other[col]
            if pd.api.types.is_numeric_dtype(a):
                pd.testing.assert_series_equal(a.astype(float),b.astype(float),check_exact=False,rtol=1e-10,atol=1e-12)
            else:
                pd.testing.assert_series_equal(a.astype("string").fillna(""),b.astype("string").fillna(""))
    print(name,len(t))
evid=list(csv.DictReader(open("docs/audits/source_crosswalk.csv")))
keys={(r['obs'],r['field']):float(r['value']) for r in evid if r['status']=='table_value_agrees'}
expected={}
for mat,unit in [('water','_mg_L'),('sediment','_mg_kg_dw')]:
    for r in csv.DictReader(open(base/(mat+'_data.csv'))):
        for col,v in r.items():
            if col.endswith(unit) and col.split('_')[0] in 'Cr Pb Ni As Fe Cu Cd Zn Mn Co'.split() and '_LOD_' not in col and v:
                expected[r['Obs_ID'],col]=float(v)
assert expected==keys and len(keys)==2370
print("Quantified concentrations",len(keys))
print("Matched quantified Pb",db.execute("SELECT count(*) FROM water_records JOIN station_hydrorivers USING(Station_UID) WHERE Pb_mg_L IS NOT NULL").fetchone())

assert len(keys)==sum(r["status"]!="no_retained_values" for r in evid)
assert len({r["study"] for r in evid})==28
for report in Path("literature/primary").glob("P*.pdf"):
    uid=report.name[:3]
    source=Path("literature/supplements/P17_S1.pdf") if uid=="P17" else report
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    assert all(r["pdf_sha256"]==digest and (r["candidate_pages"] or r["status"]=="no_retained_values") for r in evid if r["study"]==uid),uid

ml=Path("data/results/sediment_spatial_ml")
held=pd.read_csv(ml/"held_predictions.csv")
manifest=pd.read_csv(ml/"fold_manifest.csv")
key=["Matrix","Metal","Regime","Fold","Obs_ID"]
test=manifest.loc[manifest.Role.eq("test"),key]
assert not test.duplicated().any()
assert not held.duplicated(key+["Model"]).any()
assert held[key].drop_duplicates().merge(test,how="outer",indicator=True)._merge.eq("both").all()
counts=held.groupby(key).size().reset_index(name="models")
assert counts.models.eq(10+counts.Regime.eq("CoordGrouped_5Fold").astype(int)).all()
for matrix,unit in [("Water","_mg_L"),("Sediment","_mg_kg_dw")]:
    raw=pd.read_csv(base/(matrix.lower()+"_data.csv")).set_index("Obs_ID")
    for metal,g in held.loc[held.Matrix==matrix].groupby("Metal"):
        assert (raw.loc[g.Obs_ID,metal+unit].to_numpy()-g.Observed).abs().max()<1e-10
print("Verified held observations and fold membership",len(held),len(test))
