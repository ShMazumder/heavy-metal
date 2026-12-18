"""Compare vertex means with buffered line fractions on the same reach inventory."""
import json
from pathlib import Path
import geopandas as gpd
import pandas as pd
import numpy as np
import shapely
from shapely.geometry import shape

out=Path("data/results/systematic_evidence_map")
boundary=shape(json.loads(Path("data/raw/bangladesh_boundary.geojson").read_text())["geometry"])
r=gpd.read_file("data/raw/hydrorivers_bangladesh.gpkg",layer="hydrorivers_bangladesh",where="ORD_STRA >= 4 AND DIS_AV_CMS >= 50")
assert r.crs.to_epsg()==4326
xy=np.array([np.asarray(g.coords).mean(0) for g in r.geometry])
mask=shapely.contains_xy(boundary,*xy.T)
r=r.loc[mask].to_crs(32645)
assert len(r)==2224
lon,lat=np.radians(xy[mask]).T
weights=r.LENGTH_KM.to_numpy()
rows=[]
for matrix in ["water","sediment","stations"]:
    tab=pd.read_csv("data/processed/"+("stations" if matrix=="stations" else matrix+"_data")+".csv")
    if matrix=="water":
        tab=tab[tab[[m+"_mg_L" for m in "Pb As Ni Cd Cu Cr Zn".split()]].notna().any(axis=1)]
    for rule,df in [("Inclusive",tab),("GPS",tab[tab.Coord_Precision=="EXACT_POINT_DD"])]:
        pts=df[["Lon_WGS84","Lat_WGS84"]].dropna().round(5).drop_duplicates().to_numpy()
        x,y=np.radians(pts).T[:,:,None]
        d=12742*np.arcsin(np.sqrt(np.sin((lat-y)/2)**2+np.cos(lat)*np.cos(y)*np.sin((lon-x)/2)**2)).min(0)
        locations=gpd.GeoSeries(gpd.points_from_xy(*pts.T),crs=4326).to_crs(32645)
        zone=shapely.union_all(locations.buffer(25000,quad_segs=64))
        frac=r.geometry.intersection(zone).length/r.geometry.length
        assert np.isfinite(frac).all()
        rows.append([matrix,rule,len(pts),100*np.average(d<=25,weights=weights),100*np.average(frac,weights=weights)])
result=pd.DataFrame(rows,columns=["Matrix","Locations","Pairs","Vertex_mean_pct","Buffered_fraction_pct"])
ref=pd.read_csv(out/"network_coverage_by_matrix.csv")
assert np.allclose(result.iloc[::2].Vertex_mean_pct.round(1),ref.Cov_25km_Pct)
print(result)
result.to_csv(out/"coverage_sensitivity.csv",index=False)
a,b=[result.iloc[0],result.iloc[1]]
Path("manuscripts/systematic_evidence_map/reach_check.tex").write_text(
    f"Restricting the water analysis to {int(b.Pairs)} GPS coordinate pairs gave {b.Vertex_mean_pct:.1f}\\% at 25 km. As a geometry check, we weighted each reach by the fraction of its projected length inside the union of 25 km buffers (UTM zone 45N). This gave {a.Buffered_fraction_pct:.1f}\\% including proxies and {b.Buffered_fraction_pct:.1f}\\% using GPS alone. Both calculations used the same reach inventory and published length weights.\n")
