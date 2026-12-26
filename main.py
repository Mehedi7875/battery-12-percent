"""Battery at 12 Percent: prints the one-line excuse. Deterministic, stdlib only."""
import os
LINE = "I didn't die at 12% — I quit, because you only ever notice me when I'm dying."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "excuse.txt"), "w").write(LINE + "\n")
print(LINE)
