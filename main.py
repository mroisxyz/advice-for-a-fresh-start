import os

ENTRY = (
    "Pick one small thing you can finish today, then finish it; "
    "starting over is easier to believe once there's evidence."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
