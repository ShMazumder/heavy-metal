"""Extract station rows from fixed PDF tables. Fail closed on layout changes."""
import re
import csv
from decimal import Decimal
from pathlib import Path
from functools import lru_cache
from pypdf import PdfReader

@lru_cache(None)
def page(uid,n):
    return PdfReader(next(Path("literature/primary").glob(uid+"_*pdf"))).pages[n-1].extract_text()

records=[]
def add(uid,n,matrix,station,season,columns,values,river="",div=1):
    for metal,x in zip(columns.split(),values,strict=True):
        if metal=="Hg":
            continue
        val=x if x=="BDL" else str(Decimal(x)/div)
        records.append([uid,n,matrix,river,"S"+str(station),season,metal,val])
W,S="Water","Sediment"
for uid,n,mat,letter,size,columns,winter_first in [
    ("P01",10,S,"B",15,"Cr Ni Cu As Cd Pb",True),
    ("P04",6,W,"BS",5,"Cr Zn Fe Pb Cu Ni",True),
    ("P04",6,W,"TS",5,"Cr Zn Fe Pb Cu Ni",True),
    ("P04",8,S,"BS",5,"Cr Zn Fe Pb Cu Ni",True),
    ("P04",8,S,"TS",5,"Cr Zn Fe Pb Cu Ni",True),
    ("P09",5,W,"S",10,"As Cr Cd Pb",False),
    ("P09",6,S,"S",10,"As Cr Cd Pb",False),
    ("P13",6,S,"P",8,"Cr Ni Cu As Cd Pb",True),
    ("P18",8,W,"S",10,"As Cr Cd Pb",False),
    ("P18",9,S,"S",10,"As Cr Cd Pb",False),
    ("P19",10,S,"R",21,"Cr Ni Cu As Cd Pb",False),
    ("P28",4,W,"S",10,"Cr Ni Cu As Cd Pb",True),
    ("P28",5,S,"S",10,"Cr Ni Cu As Cd Pb",True)]:
    text=page(uid,n)
    if uid=="P13":
        text=re.sub(r"\s*\([^()]*\)","",text)
    for j in range(1,size+1):
        match=re.search(r"\b"+letter+str(j)+r"\s+((?:(?:\d+(?:\.\d+)?|BDL)\s+){"+str(2*len(columns.split()))+"})",text+" ")
        assert match,(uid,n,j,letter)
        vals=match[1].split()
        for ix,season in enumerate(("Winter","Summer") if winter_first else ("Summer","Winter")):
            add(uid,n,mat,j,season,columns,vals[ix::2],{"BS":"Buriganga","TS":"Turag"}.get(letter,""),1000 if mat==W and uid!="P04" else 1)
for metal in "Cr Mn Ni Cu Zn As Cd Pb".split():
    lines=re.findall("^"+metal+r" (.*)",page("P05",6),re.M)
    for season,line in zip(["Rainy","Winter"],lines,strict=True):
        for j,x in enumerate(line.split()[:7],1):
            add("P05",6,S,j,season,metal,[x])
for i,block in enumerate(page("P22",8).split("Surface water")[1:]):
    if i==1: block+="\n"+page("P22",9).split("Table 4 (continued)")[1]
    cols=["As Cd Pb Hg Cr","Ni Cu Fe Mn Zn"][i]
    for j in range(1,11):
        line=re.search(r"St-"+str(j)+r" (.*)",block)[1].split()
        for ix,season in enumerate(["Winter","Rainy"]):
            add("P22",9 if i==1 and j==10 else 8,W,j,season,cols,line[ix::2],div=1000)
# Table 2, published page 684. Multi-line means and SDs transcribed separately.
for river,lines in {
"Buriganga":[".010 5.531 .029 1.814 .811 .011 1.036 2.074",".021 5.123 .020 1.434 .764 BDL .954 2.888","BDL 4.710 BDL .860 .725 .025 .564 1.885"],
"Shitalakhya":[".010 .090 .820 3.013 .164 .235 .711 1.086","BDL .072 .540 2.490 .222 .223 .643 1.770",".015 .024 .741 4.417 1.424 BDL .881 .980"],
"Karnaphuli":[".033 .544 2.015 1.575 .713 .535 1.214 .784",".031 .460 2.445 2.031 .756 .424 1.223 .881",".024 .391 2.179 2.110 .545 .093 1.451 .914"],
"Meghna":[".081 .040 1.144 22.924 .055 .271 .433 .667",".050 .040 1.460 20.127 .043 .213 .352 .554",".073 .040 BDL 18.490 .112 .192 .091 .190"],
"Padma":["BDL .015 .052 2.700 .352 .023 .754 .041","BDL .021 .041 2.459 .337 .051 .551 .013",".011 .025 .013 1.887 .225 .933 .611 .012"]}.items():
    for season,line in zip(["Winter","Summer","Rainy"],lines,strict=True):
        add("P08",8,W,1,season,"Cd Cr Cu Fe Mn Pb Zn Ni",line.split(),river)
with open("data/raw/pdf_station_values.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow("Study_ID Page Matrix River Station_No Season Metal Source_value".split())
    w.writerows(records)
