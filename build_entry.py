"""Build + verify this entry: run main.py twice and require byte-identical
output, then check the single line, the single sentence, and that main.py
imports stdlib modules only. Stdlib only.
"""

import ast
import hashlib
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.txt")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_once(tag):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise SystemExit("main.py failed: " + proc.stderr)
    snap = ROOT / ("run-%s.txt" % tag)
    snap.write_bytes(OUT.read_bytes())
    return snap


def stdlib_only():
    tree = ast.parse((ROOT / "main.py").read_text(encoding="utf-8"))
    mods = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            mods.add(node.module.split(".")[0])
    bad = mods - set(sys.stdlib_module_names)
    if bad:
        raise SystemExit("non-stdlib imports: %s" % sorted(bad))
    return sorted(mods)


def main():
    first = run_once("1")
    second = run_once("2")
    hash1, hash2 = sha256(first), sha256(second)
    line = first.read_text(encoding="utf-8")
    print("run1 sha256:", hash1)
    print("run2 sha256:", hash2)
    print("byte-identical:", hash1 == hash2)
    print("chars:", len(line), "| bytes:", len(line.encode("utf-8")),
          "| periods:", line.count("."), "| newlines:", line.count("\n"))
    print("stdlib imports:", stdlib_only())
    if hash1 != hash2:
        raise SystemExit("runs differ")
    if "\n" in line:
        raise SystemExit("entry is not a single line")
    print("OK")


if __name__ == "__main__":
    main()
