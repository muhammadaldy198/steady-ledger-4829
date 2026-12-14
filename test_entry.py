import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BANNED = ["gamma", "max pain", "funding", "perp", "basis", "prime broker", "moon",
          "soar", "explode", "skyrocket", "guaranteed", "to the moon", "massive"]


def run(out: Path) -> str:
    env = dict(os.environ, ENTRY_OUTPUT=str(out))
    subprocess.run([sys.executable, "-P", "-s", str(ROOT / "main.py")],
                   env=env, check=True, capture_output=True)
    return out.read_bytes().decode("utf-8")


def main() -> None:
    with tempfile.TemporaryDirectory() as d:
        a = run(Path(d) / "a" / "entry.txt")
        b = run(Path(d) / "b" / "entry.txt")
    assert a == b, "output not deterministic"
    assert a.endswith("\n") and a.count("\n") == 1, "must be a single line"
    line = a.rstrip("\n")
    assert line.strip() and 1 <= len(line) <= 160, f"bad length {len(line)}"
    assert len(re.findall(r"\$\d[\d,]*", line)) == 1, "need exactly one $ figure"
    assert "Dec 18" in line, "must name Friday Dec 18"
    low = line.lower()
    hits = [w for w in BANNED if w in low]
    assert not hits, f"banned words: {hits}"
    print(f"OK {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
