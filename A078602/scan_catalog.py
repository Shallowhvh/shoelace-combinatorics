"""Usage: python3 scan_catalog.py /path/to/stripped.gz"""

import gzip
import hashlib
import sys
from pathlib import Path


def main(path):
    queries = (b"18888038399089", b"5833192525520409")
    matches = {q: [] for q in queries}
    records = 0
    print("SHA-256", hashlib.sha256(path.read_bytes()).hexdigest())
    with gzip.open(path, "rb") as source:
        for row in source:
            if row.startswith(b"# Last Modified"):
                print(row.decode().strip())
            if not row.startswith(b"A"):
                continue
            sequence, terms = row.split(None, 1)
            records += 1
            if sequence == b"A078602":
                print(row.decode().strip())
            for q in queries:
                if b"," + q + b"," in terms:
                    matches[q].append(sequence.decode())
    print("Sequence records scanned", records)
    for q in queries:
        print(q.decode(), len(matches[q]), "exact matches", *matches[q])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
