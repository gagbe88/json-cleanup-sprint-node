#!/usr/bin/env python3
"""Emit the Node.js 22 entry program to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

PROGRAM = """// Keep the first record per id, then sort the survivors by ascending numeric id.
const input = require("fs").readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];
const seen = new Set();
const unique = [];
for (const record of records) {
  if (seen.has(record.id)) continue;
  seen.add(record.id);
  unique.push(record);
}
unique.sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(unique));
"""


def main() -> None:
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(PROGRAM, encoding="utf-8")
            print(f"wrote {candidate}")
            break
        except OSError as error:
            print(f"could not write {candidate}: {error}")

    print(PROGRAM)
    print(f"{len(PROGRAM)} characters")


if __name__ == "__main__":
    main()
