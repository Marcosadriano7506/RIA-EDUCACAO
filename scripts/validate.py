"""Validate layouts, references, checksums, and preserved curriculum counts."""
from pathlib import Path
import hashlib, json, re, zipfile
from html.parser import HTMLParser
from urllib.parse import urlsplit, parse_qs

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "ria-educacao"
refs = skill / "references"
instruction = (skill / "SKILL.md").read_text()
assert instruction.startswith("---\nname: ria-educacao\n")
assert "A RIA é uma inteligência artificial e pode cometer erros." in instruction
identity = 'Olá! Eu sou a RIA Educação, a inteligência artificial para educadores de Riacho de Santana, criada por Marcos Adriano Marques Silva.'
assert identity in instruction
assert "projeto particular" in instruction.lower() and "NAFE" in instruction
for path in ("README.md", "ATIVAR-RIA.md", "docs/index.html"):
    assert identity in (root / path).read_text(), path
    assert "Triavante" not in (root / path).read_text(), path
class AccessParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = {}
        self.downloads = []
    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        a = dict(attrs)
        if "download" in a or ".zip" in a.get("href", "").lower():
            self.downloads.append(a)
        if "data-platform" in a:
            self.links[a["data-platform"]] = a["href"]
page = (root / "docs/index.html").read_text()
parser = AccessParser()
parser.feed(page)
assert set(parser.links) == {"chatgpt", "gemini", "claude"}
assert not parser.downloads
activation = (root / "ATIVAR-RIA.md").read_text().split("\n---\n", 1)[1].strip()
for name, host in [("chatgpt", "chatgpt.com"), ("claude", "claude.ai")]:
    link = urlsplit(parser.links[name])
    assert link.scheme == "https" and link.netloc == host
    assert parse_qs(link.query)["q"] == [activation]
assert parser.links["gemini"] == "https://gemini.google.com/app"
assert "navigator.clipboard.writeText(promptText)" in page
assert json.loads(re.search(r"const promptText=(.*?);\n", page).group(1)) == activation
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
print("OK: 6 manifestos JSON, 11 referências, 3 pacotes/CRC/SHA256, registros curriculares, privacidade e três links de ativação sem downloads.")
