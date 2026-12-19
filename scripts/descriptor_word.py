"""Export a working Word copy of the data article. Check both tables survived."""
from pathlib import Path
import subprocess, re, zipfile, xml.etree.ElementTree as ET
base=Path("manuscripts/geospatial_data_descriptor")
s=(base/"main.tex").read_text().replace(r"\tableinput concentrations.tex",(base/"concentrations.tex").read_text().strip())
s=s.replace(r"\resizebox{\textwidth}{!}{%","").replace("\\end{tabular}%\n}","\\end{tabular}")
s=s.replace(r"\begin{tabular}{lll>{\raggedright\arraybackslash}p{6.8cm}}",r"\begin{tabular}{llll}")
s=re.sub(r'\\(?:makeatletter|makeatother|let\\tableinput.*|setlength\{\\emergencystretch\}.*)','',s)
s=s.replace(r'\ref{tab:manifest}','1').replace(r'\ref{tab:summary}','2')
subprocess.run(["pandoc","-f","latex","--citeproc","--bibliography=references.bib","-o","main.docx"],cwd=base,input=s,text=True,check=True)
with zipfile.ZipFile(base/"main.docx") as z:
    doc=ET.fromstring(z.read("word/document.xml"))
    assert len(doc.findall(".//{*}tbl"))==2
    assert any(n.startswith('word/media/') for n in z.namelist())
    text=''.join(x.text or '' for x in doc.findall('.//{*}t'))
    assert "495" in text and "mg/kg dw" in text and "sqlite3" in text
