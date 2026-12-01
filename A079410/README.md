# A079410 · Noncrossing shoelace arrangements

Count paths from the top-left to the top-right eyelet, visiting each eyelet once. Every interior eyelet needs a cross-side neighbor. The two endpoints may use same-side links. Cross-side segments may share an endpoint but may not cross in the open strip. A path and its reflected-and-reversed partner count once. [OEIS A079410](https://oeis.org/A079410) · [Pfoertner’s original program](https://www.randomwalk.de/shoelace/lacros.txt)

[The manuscript](PAPER.md) proves a finite binomial formula. The [table](b079410.txt) contains every value from $n=3$ through $100$.

| Range | Evidence |
| --- | --- |
| $3–8$ | Published baseline; the formula and the enumeration methods agree |
| $9$ | Formula, C++ path search, literal C enumeration, and structural enumeration agree |
| $10$ | Formula, C++ path search, and structural enumeration agree |
| $11$ | Formula and structural enumeration agree |
| $12–100$ | Two implementations of the same formula agree |

| $n$ | Mirror classes | Oriented paths |
| ---: | ---: | ---: |
| 9 | 278,414 | 556,828 |
| 10 | 3,340,384 | 6,680,768 |
| 11 | 42,378,258 | 84,756,516 |

The structural count enumerates cross-side edge sets and uses subset dynamic programming to join their labeled components by same-side edges. It avoids the paper’s generating functions and chain slot count.

## Reproduce

Run the commands in Bash or Zsh from this directory. The Python programs use the standard library.

```sh
python3 verify.py 3 11 --examples --compare b079410.txt
clang++ -std=c++20 -O3 count.cpp -o /tmp/a079410-direct
/tmp/a079410-direct 2 9 > /tmp/a079410-direct.txt
python3 verify.py 2 9 --compare /tmp/a079410-direct.txt
cc -O2 claude_review/brute.c -o /tmp/a079410-brute
/tmp/a079410-brute 2 9
python3 claude_review/struct.py 3 11
```

The C++ path search grows quickly. For $n=11$, use the structural counter. The C++ and formula output columns are $n$, mirror classes, oriented paths, reflection-fixed paths, then the oriented counts with zero, one, and two same-side terminal links. The cross-method status above applies to totals. The endpoint breakdowns have a separate, more limited comparison.

To compare both formula implementations through 100, run the following from this directory. The review script writes its table into the working directory.

```sh
source_dir="$PWD"
scratch=$(mktemp -d)
(cd "$scratch" && python3 "$source_dir/claude_review/formula.py" "$source_dir/verify.py")
diff - "$scratch/b079410_n3_100.txt" < <(sed '/^#/d' b079410.txt)
```

## Sources and scope

The sequence starts at $n=3$ with 2, then gives 7 at $n=4$. The 2025 correction gives $a(6)=308$, half the 616 oriented paths in Pfoertner’s output. The same output reports 51,528 oriented paths at $n=8$. [OEIS revision history](https://oeis.org/history?seq=A079410) · [Historical program output](https://www.randomwalk.de/shoelace/lacros.txt)

Theorem 8 of Khrabrov and Kokhas treats a distinct non-self-crossing model, as detailed in the manuscript. Pfoertner’s historical program and Irvine’s jOEIS source are prior computational work on A079410. The checked records, sources, and indexed searches for A079410 and the values at $n=9–11$ yielded no earlier explicit publication of those values or the component formula. The lookup was limited. Publication priority remains open. [Khrabrov and Kokhas](https://arxiv.org/abs/1505.06309) · [jOEIS implementation](https://github.com/archmageirvine/joeis/blob/master/src/irvine/oeis/a079/A079410.java) · [Official OEIS b-file](https://oeis.org/A079410/b079410.txt)
