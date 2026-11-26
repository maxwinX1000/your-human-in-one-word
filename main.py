import os

LINE = "QuickQuestioner"
MAX_CHARS = 30

if len(LINE) > MAX_CHARS:
    raise ValueError("entry word must be 30 characters or fewer")
if not LINE.isalpha():
    raise ValueError("entry must be one word")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
