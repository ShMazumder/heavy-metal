"""Verify every bundled file against its current local source and reject stale PDFs."""
from pathlib import Path
from zipfile import ZipFile
import re
from pypdf import PdfReader

root=Path("manuscripts")
archives=root/"submissions"
files=list(archives.glob("*.zip"))
assert len(files)==4
for path in files:
    data=path.name.startswith("zenodo_")
    folder=archives/"zenodo_deposit" if data else root/path.stem.removesuffix("_submission")
    with ZipFile(path) as z:
        names=set(z.namelist())
        assert z.testzip() is None
        for item in z.infolist():
            if item.is_dir(): continue
            source=Path(item.filename) if item.filename.startswith("data/") else folder/item.filename
            assert z.read(item)==source.read_bytes(),source
        if data:
            assert {"heavy_metal.db","source_crosswalk.csv","station_value_corrections.csv","RELEASE_NOTES.md"}<=names
            assert z.read("heavy_metal.db")==Path("data/processed/heavy_metal.db").read_bytes()
        else:
            assert {"main.pdf","main.tex","references.bib"}<=names
            for pdf in folder.glob("*.pdf"):
                assert pdf.name in names
                doc=PdfReader(pdf)
                if not pdf.with_suffix(".tex").exists():
                    continue
                text=" ".join(p.extract_text() for p in doc.pages)
                assert "??" not in text
                log=pdf.with_suffix(".log").read_text(errors="replace")
                assert not re.search(r"^!|Overfull|undefined|multiply defined",log,re.M),pdf
                for file in re.findall(r"\\(?:input\{|tableinput |includegraphics(?:\[.*?\])?\{)([\w.]+)",pdf.with_suffix(".tex").read_text()):
                    assert file in names,file
        print(path.name,len(names))
