"""Build reproducible, platform-specific RIA packages. No dependencies."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "ria-educacao"
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
files = sorted(p for p in SKILL.rglob("*") if p.is_file())

def archive(name, entries):
    path = DIST / name
    with ZipFile(path, "w", compression=ZIP_DEFLATED, compresslevel=9) as out:
        for p, arc in sorted(entries, key=lambda x: x[1]):
            info = ZipInfo(str(arc).replace("\\", "/"), (2026, 12, 18, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            out.writestr(info, p.read_bytes(), compresslevel=9)
    return path

gemini = [(p, p.relative_to(SKILL).as_posix()) for p in files]
claude = [(p, "ria-educacao/" + p.relative_to(SKILL).as_posix()) for p in files]
chatgpt = [(p, p.relative_to(ROOT).as_posix()) for p in files]
chatgpt += [(ROOT / x, x) for x in ("plugin.json", ".codex-plugin/plugin.json", "assets/icon.svg", "LICENSE", "FONTES.md")]
archives = [
    archive("RIA-Gemini.zip", gemini),
    archive("RIA-Claude.zip", claude),
    archive("RIA-ChatGPT.zip", chatgpt),
]
(DIST / "SHA256SUMS.txt").write_text("".join(f"{hashlib.sha256(a.read_bytes()).hexdigest()}  {a.name}\n" for a in archives), encoding="utf-8")
for a in archives:
    print(f"{a.name}: {a.stat().st_size:,} bytes")
