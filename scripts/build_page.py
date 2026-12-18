"""Build the static RIA page and grade indexes from the canonical public skill."""
from pathlib import Path
from collections import Counter
import base64, hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/ria-educacao"
REF = SKILL / "references"
DOC = ROOT / "docs"
DATA = DOC / "data"
DATA.mkdir(exist_ok=True)
GRADES = ["ei1","ei2","ei3"] + [str(a) for a in range(1,10)]
SOURCES = {
    "RCM-EI":"RIA_RCM_Educacao_Infantil_v2.md",
    "RCM-I":"RIA_RCM_Anos_Iniciais_v2.md",
    "RCM-F":"RIA_RCM_Anos_Finais_v2.md",
    "DRCM":"RIA_DRCM_Computacao_v2.md",
    "BNCC":"RIA_BNCC_Fallback_v2.md",
}
COUNTS = {"RCM-EI":93,"RCM-I":993,"RCM-F":1234,"DRCM":46,"BNCC":115}
FAIXAS = {
    "0 a 1 ano e 6 meses":"ei1",
    "1 ano e 7 meses a 3 anos e 11 meses":"ei2",
    "4 anos a 5 anos e 11 meses":"ei3",
}
BNCC_EI = {"Bebês":"ei1","Crianças bem pequenas":"ei2","Crianças pequenas":"ei3"}

def jsjson(x):
    return json.dumps(x,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")

def fields(block):
    return dict(re.findall(r"(?m)^- ([^\n:]+): (.*)$",block))

def required(d, k):
    v=d[k]
    assert v.strip(), (k,d)
    return v

def group_ids(s, d):
    if s == "RCM-EI":
        return [FAIXAS[required(d,"Faixa etária no organizador")]]
    if s == "DRCM" and d["Etapa"] == "Educação Infantil":
        # The DRCM does not delimit these seven objectives by age group.
        return ["ei1","ei2","ei3"]
    if s == "BNCC" and "Grupo etário" in d:
        return [BNCC_EI[d["Grupo etário"].split(" — ")[0]]]
    label = d.get("Ano/agrupamento no organizador",d.get("Ano",d.get("Ano(s)","")))
    ids=re.findall(r"([1-9])º",label)
    assert ids,(s,label)
    return ids

def parse(s, path):
    raw=path.read_text()
    # Only actual record headings, never component/group headings.
    pattern=r"(?m)^#{4,5} (CÓDIGO (?:OFICIAL|BNCC): `[^`]+`|OBJETIVO (?:SEM CÓDIGO NA FONTE[^\n]*|DA EDUCAÇÃO INFANTIL — SEM CÓDIGO))\n"
    matches=list(re.finditer(pattern,raw))
    assert len(matches)==COUNTS[s],(s,len(matches))
    for i,m in enumerate(matches):
        block=raw[m.end():].split("\n---\n",1)[0].strip()
        d=fields(block)
        code=re.search(r"`([^`]+)`",m.group(1))
        code=code.group(1) if code and m.group(1).startswith("CÓDIGO") else ""
        a=d.get("Alias somente para busca","").strip("`")
        if s in ("RCM-I","RCM-F"):
            group=required(d,"Ano/agrupamento no organizador")
            comp=required(d,"Componente curricular")
            theme=required(d,"Eixo temático")
            knowledge=required(d,"Saberes")
            h=required(d,"Habilidade — redação da fonte")
            loc=required(d,"Localização no RCM estruturado")
            extras=""
        elif s=="RCM-EI":
            group=required(d,"Faixa etária no organizador")
            comp=required(d,"Campo de experiência")
            theme=""
            knowledge=required(d,"Saberes e conhecimentos — redação da fonte")
            h=required(d,"Objetivo de aprendizagem e desenvolvimento — redação da fonte")
            loc=required(d,"Localização no documento-fonte")
            extras="Experiências propostas: "+required(d,"Experiências propostas — redação da fonte")
            if d.get("Nota de transcrição"): extras+="\nNota de transcrição: "+d["Nota de transcrição"]
        elif s=="DRCM":
            group=d.get("Ano","Educação Infantil (objetivo sem faixa específica no DRCM)")
            comp="Computação"
            theme=required(d,"Eixo")
            knowledge=d.get("Objeto de conhecimento","")
            h=required(d,"Objetivo/habilidade — redação da fonte")
            loc=required(d,"Localização no DRCM estruturado")
            extras="Exemplos e práticas: "+required(d,"Exemplos e práticas registrados na fonte")
        else:
            group=d.get("Ano(s)",d.get("Grupo etário"))
            comp=d.get("Componente curricular",d.get("Campo de experiências"))
            theme=d.get("Organização curricular","")
            knowledge=d.get("Objeto(s) de conhecimento","")
            h=d.get("Habilidade — redação da BNCC",d.get("Objetivo — redação da BNCC"))
            loc=required(d,"Localização na BNCC")
            extras=""
        assert group and comp and h and loc,(s,code)
        record={"s":s,"k":code,"a":a,"g":group,"c":comp,"e":theme,"t":knowledge,"h":h,"l":loc,"x":extras}
        yield group_ids(s,d),record

packs={g:[] for g in GRADES}
counts=Counter()
for source,name in SOURCES.items():
    for ids,r in parse(source,REF/name):
        counts[source]+=1
        for g in ids: packs[g].append(r)
assert dict(counts)==COUNTS
# Build per-grade curriculum files. Multi-year records retain their true grouping.
index={}
# Split per grade in bounded parts (all data stays on the same static site).
for g,items in packs.items():
    parts=[]
    batch=[]
    def write_part(rows):
        path=DATA/f"ria-{g}-{len(parts)+1}.json"
        payload=jsjson(rows).encode("utf-8")
        path.write_bytes(payload)
        assert len(payload)<135000
        parts.append(path.name)
    for item in items:
        if batch and len(jsjson(batch+[item]).encode())>110000:
            write_part(batch);batch=[]
        batch.append(item)
    if batch:write_part(batch)
    index[g]={"files":parts,"components":sorted({r["c"] for r in items if r["s"]!="BNCC"}),"records":len(items)}
for old in DATA.glob("ria-*.json"):
    if old.name not in {p for v in index.values() for p in v["files"]}:old.unlink()
# Original skill and supporting text are embedded in the invisible clipboard payload.
skill=(SKILL/"SKILL.md").read_text().split("---\n",2)[-1].strip()
supplement={p.name:p.read_text() for p in REF.glob("*.md") if p.name not in SOURCES.values()}
config={"skill":skill,"sources":SOURCES,"index":index,"supplement":supplement,"counts":COUNTS}
(DOC/"ria-config.js").write_text("globalThis.RIA_CONFIG="+jsjson(config)+";\n",encoding="utf-8")
icon="data:image/svg+xml;base64,"+base64.b64encode((ROOT/"assets/icon.svg").read_bytes()).decode()
template=(ROOT/"scripts/page_template.html").read_text()
version=hashlib.sha256(b"".join((DOC/p).read_bytes() for p in ["ria-config.js","ria-engine.js","ria-ui.js"])).hexdigest()[:12]
(DOC/"index.html").write_text(template.replace("__ICON__",icon).replace("__VERSION__",version),encoding="utf-8")
print("Registros únicos:",sum(counts.values()),dict(counts))
print("12 recortes por etapa/ano; arquivos:",sum(len(v["files"]) for v in index.values()))
print("Tamanho da base JSON:",sum(p.stat().st_size for p in DATA.glob("*.json")),"bytes")
