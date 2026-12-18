"""Validate layouts, references, checksums, and preserved curriculum counts."""
from pathlib import Path
import hashlib, json, re, zipfile
from html.parser import HTMLParser

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "ria-educacao"
refs = skill / "references"
instruction = (skill / "SKILL.md").read_text()
assert instruction.startswith("---\nname: ria-educacao\n")
assert "A RIA é uma inteligência artificial e pode cometer erros." in instruction
identity = 'Olá! Eu sou a RIA Educação, a inteligência artificial para educadores de Riacho de Santana, criada por Marcos Adriano Marques Silva.'
assert identity in instruction
assert "projeto particular" in instruction.lower() and "NAFE" in instruction
assert identity in (root / "README.md").read_text()
for path in ("README.md", "ATIVAR-RIA.md", "docs/index.html"):
    assert "Triavante" not in (root / path).read_text(), path
class AccessParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = {}
        self.downloads = []
        self.copy_buttons = 0
        self.textareas = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "button" and a.get("id") == "copy":
            self.copy_buttons += 1
        if tag == "textarea":
            self.textareas += 1
        if tag != "a":
            return
        if "download" in a or ".zip" in a.get("href", "").lower():
            self.downloads.append(a)
        if "data-platform" in a:
            self.links[a["data-platform"]] = a["href"]
page = (root / "docs/index.html").read_text()
parser = AccessParser()
parser.feed(page)
assert set(parser.links) == {"chatgpt", "gemini", "claude"}
assert not parser.downloads
assert parser.links == {
    "chatgpt": "https://chatgpt.com/",
    "gemini": "https://gemini.google.com/app",
    "claude": "https://claude.ai/new",
}
assert parser.copy_buttons == 1
assert parser.textareas == 1
assert 'id="request"' in page and 'id="grade"' in page and 'id="component"' in page
assert "Copiar prompt" in page
assert "window.location.assign" not in page
assert "navigator.clipboard.writeText(text)" in (root/"docs/ria-ui.js").read_text()
config=json.loads((root/"docs/ria-config.js").read_text().removeprefix("globalThis.RIA_CONFIG=").rstrip().removesuffix(";"))
assert identity in config["skill"]
assert config["counts"] == {"RCM-EI":93,"RCM-I":993,"RCM-F":1234,"DRCM":46,"BNCC":115}
assert len(config["index"])==12
unique=set()
for g, pack in config["index"].items():
    rows=[r for f in pack["files"] for r in json.loads((root/"docs/data"/f).read_text())]
    assert len(rows)==pack["records"]
    for r in rows:
        assert r["h"] and r["l"] and r["g"] and r["c"]
        assert r["h"] in (refs/config["sources"][r["s"]]).read_text(),r
        unique.add((r["s"],r["k"],r["g"],r["c"],r["h"],r["l"]))
assert len(unique) == sum(config["counts"].values()),len(unique)
for name in set(re.findall(r"RIA_[A-Za-z0-9_]+\.md", instruction)):
    assert (refs / name).is_file(), name
assert len(list(refs.glob("*.md"))) == 11
for p, count in [("RIA_RCM_Anos_Iniciais_v2.md", 993), ("RIA_RCM_Anos_Finais_v2.md", 1234), ("RIA_DRCM_Computacao_v2.md", 46)]:
    text = (refs / p).read_text()
    assert len(re.findall(r"^#### ", text, re.M)) == count, p
for path in ["plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json", "gemini-extension.json"]:
    json.loads((root / path).read_text())
for name, prefix in [("RIA-Gemini.zip", ""), ("RIA-Claude.zip", "ria-educacao/"), ("RIA-ChatGPT.zip", "skills/ria-educacao/")]:
    target = root / "dist" / name
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        for p in skill.rglob("*.md"):
            key = prefix + p.relative_to(skill).as_posix()
            assert z.read(key) == p.read_bytes(), (name, key)
        assert not any(x.endswith((".exe",".sh",".py",".js",".env")) or ".." in x.split("/") for x in z.namelist())
        if name == "RIA-ChatGPT.zip":
            assert json.loads(z.read("plugin.json"))["name"] == "ria-educacao"
            assert json.loads(z.read("plugin.json"))["version"] == "1.0.2"
        if name == "RIA-Gemini.zip":
            assert len(z.namelist()) <= 100 and target.stat().st_size < 100 * 1024**2
    expected = dict(line.split("  ") for line in (root / "dist/SHA256SUMS.txt").read_text().splitlines())
    assert expected[hashlib.sha256(target.read_bytes()).hexdigest()] == name
print("OK: 6 manifestos JSON, 11 referências, 3 pacotes/CRC/SHA256, 2.481 registros curriculares íntegros, cópia do prompt e três links diretos sem downloads.")
