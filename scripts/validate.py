"""Validate layouts, references, checksums, and preserved curriculum counts."""
from pathlib import Path
import hashlib, json, re, zipfile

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
            assert json.loads(z.read("plugin.json"))["version"] == "1.0.1"
        if name == "RIA-Gemini.zip":
            assert len(z.namelist()) <= 100 and target.stat().st_size < 100 * 1024**2
    expected = dict(line.split("  ") for line in (root / "dist/SHA256SUMS.txt").read_text().splitlines())
    assert expected[hashlib.sha256(target.read_bytes()).hexdigest()] == name
print("OK: 6 manifestos JSON, 11 referências, 3 pacotes/CRC/SHA256, registros curriculares e instruções de privacidade.")
