"""Independent comparisons for remaining quantified metal fields in retained articles."""
from pathlib import Path
import csv,re
from functools import lru_cache
from pypdf import PdfReader

@lru_cache(None)
def page(study,n):
    return PdfReader(next(Path("literature/primary").glob(study+"_*pdf"))).pages[n-1].extract_text()

refs={}
def add(study,n,mat,j,season,cols,vals,scale=1):
    for el,x in zip(cols.split(),vals,strict=True):
        refs[study,mat,"S"+str(j),season,el]=(n,float(x)/scale)
W,S="water","sediment"
for i in range(1,16):
    line=re.search(rf"^BW{i} (.*)",page("P02",8),re.M)[1].replace("0. ","0.")
    vals=[v.split("±")[0] for v in line.split()[2:12]]
    for el,x in zip("Cr Mn Fe Co Ni Cu Zn As Pb Cd".split(),vals,strict=True):
        if not x.startswith("<"):add("P02",8,W,i,"Summer",el,[x])
    lines=re.findall(rf"^RS{i} (.*)",page("P02",9)+"\n"+page("P02",10),re.M)
    for k,line in enumerate(lines):
        vals=re.findall(r"([\d.]+)±",line.replace(",","").replace("65.5 0","65.50"))
        if k==0:
            add("P02",9,S,i,"Summer","Cr Mn Fe Co" if i<14 else "Cr Mn Fe",vals[2:])
        else:
            add("P02",9 if i<5 else 10,S,i,"Summer","Ni Cu Zn As Pb Cd",vals)
for i in range(1,6):
    line=re.search(rf"^S{i} \(.*?\) (.*)",page("P03",7),re.M)[1]
    add("P03",7,S,i,"Rainy","Cr Ni Cu Cd Pb As",line.split())
for j,line in enumerate(page("P11",3).split("Unit (mg/L)")[-1].split("Table 2")[0].splitlines()):
    if "BDL" not in line: continue
    values=re.sub(r" ± [0-9.]+","",line).split()[-8:]
    station=1+sum(key[0]=="P11" and key[-1]=="Cr" for key in refs)
    for el,x in zip("As Cd Pb Cr Cu Fe Mn Zn".split(),values,strict=True):
        if x not in ("BDL","0.000"): add("P11",3,W,(station-1)%3+1,"Winter" if station<=3 else "Summer",el,[x])
for i in range(1,7):
    line=page("P12",3).split(f"\nS{i} ")[1].split("\nS")[0]
    add("P12",3,S,i,"Late Autumn","Cr Cd Pb Cu Zn Ni",re.findall(r"([\d.]+) ±",line)[:6])
line=next(l for l in page("P20",7).splitlines() if l.startswith("Mean 8.07"))
for i,s in enumerate(("Winter","Rainy")):
    add("P20",7,W,1,s,"Cr Ni Cu As Cd Pb",line.split()[5+i::2],1000)
line=next(l for l in page("P24",8).splitlines() if "Rupsha River 5.18" in l)
add("P24",8,S,1,"Annual/Mean","As Cr Cd Pb",line.split()[2:6])
values=re.findall(r"([\d.]+)\s*±",page("P27",4).split("Shibganj, Chapai Nawabganj")[-1].split("Mean ±")[0])
assert len(values)==42,len(values)
for i in range(3):
    for m,start in [(W,14*i),(S,14*i+7)]:
        add("P27",4,m,i+1,"","Zn Mn Cu Cd Cr Pb Ni",values[start:start+7],1000 if m==W else 1)
# P06 p. 5 Table 2. K is a separate column adjacent to Zn.
for j,season,els,values in [(1,"Rainy","Pb Zn",[21,14.77]),(2,"Rainy","Pb Zn As",[19,10.05,8.25]),
    (1,"Winter","Pb Cr Ni Zn As",[15,9.8,.55,11.14,4.5]),(2,"Winter","Pb Cr Ni Zn",[18,9.8,10.85,8.36])]:
    add("P06",5,W,j,season,els,values,1000)
with open("docs/audits/additional_table_checks.csv","w",newline="") as stream:
    w=csv.writer(stream)
    w.writerow(["Study_ID","Page","Obs_ID","Metal","Source_converted","Processed","Status"])
    for mat in [W,S]:
        for row in csv.DictReader(open(f"data/processed/{mat}_data.csv")):
            for el in "Cr Pb As Cd Ni Zn Mn Cu Fe Co".split():
                key=row["Study_ID"],mat,row["Station_No"],row["Season"],el
                if key not in refs:continue
                n,val=refs.pop(key)
                x=row[el+("_mg_L" if mat==W else "_mg_kg_dw")]
                status="agrees" if x and abs(float(x)-val)<1e-10 else "conflict"
                w.writerow([key[0],n,row["Obs_ID"],el,val,x,status])
                if status=="conflict":print(key,val,x)
assert not refs,list(refs)[:3]
