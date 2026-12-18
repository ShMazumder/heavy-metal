"""Index exact numerical candidates. Co-occurrence never establishes a source match."""
import csv
import hashlib
import re
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from pypdf import PdfReader

out = Path("docs/audits")
direct = {}
for r in csv.DictReader(open("data/raw/pdf_station_values.csv")):
    key=(r["Study_ID"], r["Matrix"].lower(), r["River"], r["Station_No"], r["Season"], r["Metal"])
    assert key not in direct
    direct[key] = (r["Source_value"],r["Page"])
extra = {(r["Obs_ID"],r["Metal"]):r for r in csv.DictReader(open(out/"additional_table_checks.csv"))}
with (out / "source_crosswalk.csv").open("w", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow(["study","pdf_sha256","obs","station","season","field","value","source_multiplier","candidate_pages","status"])
    files = sorted(Path("literature/primary").glob("P*.pdf"))
    assert len(files) == 28
    for pdf in files:
        uid = pdf.name[:3]
        digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
        pages = defaultdict(set)
        for i, page in enumerate(PdfReader(pdf).pages, 1):
            text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", page.extract_text())
            for num in re.findall(r'(?<![\d.])(?:\d+\.\d+|\.\d+|\d+)(?!\d)', text):
                pages[Decimal(num)].add(i)
            if uid == "P10" and i == 6:
                table = page.extract_text(extraction_mode="layout")
        if uid == "P17":
            source = Path("literature/supplements/P17_S1.pdf")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            table = PdfReader(source).pages[0].extract_text(extraction_mode="layout").split("Sampling Sites")[-1]
        count = 0
        for matrix, suffix in (("water","_mg_L"), ("sediment","_mg_kg_dw")):
            with open(f"data/processed/{matrix}_data.csv") as handle:
                for row in csv.DictReader(handle):
                    if row["Study_ID"] != uid:
                        continue
                    for key, val in row.items():
                        if not val or not key.endswith(suffix) or key.split("_")[0] not in "As Pb Cd Ni Zn Cu Cr Fe Mn Co".split() or "_LOD_" in key:
                            continue
                        value = Decimal(format(float(val), ".12g"))
                        status = "unresolved"
                        scale = 1
                        hits = pages[value]
                        if not hits and matrix == "water":
                            hits = pages[value*1000]
                            scale = 1000
                        if hits:
                            status = "numeric_candidate"
                        if uid == "P10" and matrix == "sediment" and key[:2] in ("Cu","Zn","Pb","Cr","Cd","Ni"):
                            line = next(l for l in table.splitlines() if l.split()[:1] == [row["Station_No"]])
                            means = re.findall(r'(\d+\.\d+)\s*±',line)
                            index = ["pH","OM","Cu","Fe","Zn","Pb","Cr","Cd","Ni"].index(key[:2])
                            status = "table_value_agrees" if Decimal(means[index]) == value else "table_conflict"
                            hits = {6}
                        if uid == "P17":
                            line = next(l for l in table.splitlines() if l.split()[:1] == [row["Station_No"]])
                            col = "Station Cu Zn Fe Mn Pb Cd Ni".split().index(key.split("_")[0])
                            status = "table_value_agrees" if Decimal(line.split()[col]) == value else "table_conflict"
                            hits, scale = {1}, 1
                        el = key.split("_")[0]
                        ref = (uid,matrix,row["River"] if uid in ("P04","P08") else "",row["Station_No"],row["Season"],el)
                        if ref in direct:
                            expected,pn = direct[ref]
                            status = "table_value_agrees" if expected!="BDL" and abs(float(expected)-float(val))<1e-10 else "table_conflict"
                            scale = 1000 if matrix=="water" and uid in ("P09","P18","P22","P28") else 1
                            hits = {pn}
                        if (row["Obs_ID"],el) in extra:
                            evidence = extra[row["Obs_ID"],el]
                            status = "table_value_agrees" if abs(float(evidence["Source_converted"])-float(val))<1e-10 else "table_conflict"
                            hits = {evidence["Page"]}
                            scale = 1000 if matrix=="water" and uid in ("P06","P20","P27") else 1
                        writer.writerow([uid,digest,row["Obs_ID"],row["Station_No"],row["Season"],key,val,scale," ".join(map(str,sorted(hits))),status])
                        count += 1
        if not count:
            writer.writerow([uid,digest,"","","","","","","","no_retained_values"])
        stream.flush()
        print(uid,count,flush=True)
