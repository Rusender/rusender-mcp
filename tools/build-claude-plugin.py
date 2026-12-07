"""Rebuild the claude/ folder: the Claude plugin submitted to Anthropic's directory.

The directory counts every non-image file in the plugin folder against a 500 KiB
limit for organizations that aren't Verified, so the Claude plugin lives in its own
folder with only what Claude loads. Skills are edited in the root skills/ folder;
run this script after any change there, then commit claude/ together with it.

Usage (from the repository root):  python tools/build-claude-plugin.py
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "claude"
LIMIT = 500 * 1024
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

# Everything in claude/ is generated except its README.md.
for item in OUT.iterdir() if OUT.exists() else []:
    if item.name == "README.md":
        continue
    shutil.rmtree(item) if item.is_dir() else item.unlink()
OUT.mkdir(exist_ok=True)

manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
manifest["icon"] = "./.claude-plugin/icon.png"
(OUT / ".claude-plugin").mkdir()
(OUT / ".claude-plugin/plugin.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
shutil.copyfile(ROOT / "assets/logo-512.png", OUT / ".claude-plugin/icon.png")
shutil.copyfile(ROOT / ".mcp.json", OUT / ".mcp.json")
shutil.copyfile(ROOT / "LICENSE", OUT / "LICENSE")
shutil.copytree(ROOT / "skills", OUT / "skills")

text = sum(p.stat().st_size for p in OUT.rglob("*")
           if p.is_file() and p.suffix.lower() not in IMAGES)
print(f"claude/: {text / 1024:.1f} KiB of text (limit {LIMIT // 1024} KiB)")
if text > LIMIT:
    raise SystemExit("Over the directory limit: shorten or drop skills before pushing.")
