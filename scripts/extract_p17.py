"""Transcribe publisher supplement page 1, Tables S1 and S3, with station checks."""
from pathlib import Path
import csv
import re
from pypdf import PdfReader

text = PdfReader("literature/supplements/P17_S1.pdf").pages[0].extract_text(extraction_mode="layout")
rows = {}
for line in text.splitlines():
    fields = line.split()
    if not fields or not re.fullmatch(r"S\d+", fields[0]):
        continue
    if len(fields) == 3:
        station, lat, lon = fields
        def decimal(dms):
            deg, minute, second = map(float,re.findall(r"[0-9]+(?:\.[0-9]+)?",dms))
            return round(deg + minute/60 + second/3600, 8)
        rows[station] = [station,lat,lon,decimal(lat),decimal(lon)]
    else:
        assert len(fields) == 8
        rows[fields[0]].extend(fields[1:])
assert set(rows) == {f"S{i}" for i in range(1,16)}
assert all(len(row)==12 for row in rows.values())
with Path("data/raw/P17_supplement.csv").open("w",newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow("Station_No Latitude_Raw Longitude_Raw Lat_WGS84 Lon_WGS84 Cu Zn Fe Mn Pb Cd Ni".split())
    writer.writerows(rows.values())
