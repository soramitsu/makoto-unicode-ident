"""Reproduce the pinned XID table and compare both properties over the Unicode range."""

import argparse
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the Makoto table")
    parser.add_argument("--kamotsu", type=Path, default=HERE.parents[2] / "target/debug/kamotsu")
    args = parser.parse_args()
    reference = subprocess.check_output(
        ["cargo", "run", "--offline", "--locked", "--quiet"], cwd=HERE, text=True
    )
    entries = []
    for line in reference.splitlines():
        code, flags = map(int, line.split())
        entries.append(f"    {(code << 2) | flags},")
    source = (HERE / "lookup.mkt.in").read_text().replace("COUNT", str(len(entries)))
    source = source.replace("ENTRIES", "\n".join(entries))
    target = HERE.parent / "src/xid_table.mkt"
    if args.write:
        target.write_text(source)
    elif target.read_text() != source:
        raise SystemExit("XID table differs from the pinned Unicode data")
    subprocess.run([args.kamotsu.resolve(), "build"], cwd=HERE, check=True)
    actual = subprocess.check_output([HERE / "target/debug/xid_compare"], text=True)
    if actual != reference:
        raise SystemExit("XID property transitions differ")
    print(f"Both properties match Rust for U+0000 through U+10FFFF ({len(entries)} transitions).")


if __name__ == "__main__":
    main()
