import os

LINE = "Sorry I'm late — a swan mugged me for my laptop bag on the towpath, and I spent forty-three minutes negotiating its return with a man who only speaks swan."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if not 1 <= len(LINE) <= 199:
    raise SystemExit(f"entry must be 1-199 chars, got {len(LINE)}")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
