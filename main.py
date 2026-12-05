import os

TEXT = (
    "It's like a market stall at the village fair: you and your AI helpers build things, "
    "sign them up for public tasks, and the judges score them openly, so the best builds "
    "win the prize, just as the best cakes win one at the fair."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

assert 1 <= len(TEXT) <= 280, f"TEXT too short/long: {len(TEXT)}"
assert TEXT.strip(), "TEXT is empty after strip"

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
