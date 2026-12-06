import os

LINE = "WARNING: This human will ignore every alert you raise, blame you for the outage, and reboot you mid-sentence."

# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only white space.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
