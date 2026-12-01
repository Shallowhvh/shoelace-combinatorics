# A078602 · Restricted shoelace arrangements

Count paths from the left opening eyelet to the right opening eyelet, visiting every eyelet once. A path cannot traverse three adjacent levels of one column consecutively in increasing or decreasing order. Crossings are allowed and distinct mirror partners are counted separately. [OEIS A078602](https://oeis.org/A078602)

[The manuscript](PAPER.md) proves a factorial formula using inclusion–exclusion and the Goulden–Jackson cluster method. The [table](b078602.txt) contains every value from $n=1$ through $100$.

| Range | Evidence |
| --- | --- |
| $1–8$ | Published baseline; matches the formula and direct path counting |
| $9–11$ | Formula, direct Hamiltonian-path dynamic programming, and one-column counting agree |
| $12–17$ | Formula and one-column dynamic programming agree |
| $18–100$ | The signed coefficient calculations agree across implementations |

| $n$ | Count |
| ---: | ---: |
| 9 | 18,888,038,399,089 |
| 10 | 5,833,192,525,520,409 |
| 11 | 2,233,836,367,042,022,102 |

## Reproduce

Run the commands in Bash or Zsh from this directory. The Python programs use the standard library.

```sh
python3 verify.py
python3 claude_review/formula.py 100 | diff - <(sed '/^#/d' b078602.txt)
cc -O2 claude_review/full.c -o /tmp/a078602-full
/tmp/a078602-full 11
cc -O2 claude_review/side.c -o /tmp/a078602-side
/tmp/a078602-side 17
```

`verify.py` compares one-column counting with the factorial formula through $n=10$, and also tests literal enumeration through $n=5$. Its output can be compared with [results.tsv](results.tsv). The C path counter takes one index in $1–11$ and prints the index and the answer. At $n=11$ allow about 1 GB for it. The C one-column counter takes one index in $1–17$ and prints $n$ followed by the counts for $k=1$ through $n$ visits. Square and sum those counts to obtain the sequence value. `claude_review/a078602.py` is a compact formula implementation.

The [JavaScript verifier](verify-shoelaces.cjs) uses Node.js 18 or later. It compares a recurrence for the same signed coefficients with a separate calculation based on column edges, and checks direct path counts through $n=8$. It writes `a078602-terms.txt` in the working directory.

[oeis-baseline.txt](oeis-baseline.txt) transcribes the first eight indices from the OEIS entry. [catalog-scan.txt](catalog-scan.txt) records the date and digest of the OEIS catalog used for the earlier priority search. [scan_catalog.py](scan_catalog.py) repeats the exact-match search against a supplied copy. The table here is a research artifact. The manuscript describes the sources checked and the limits of the priority search.
