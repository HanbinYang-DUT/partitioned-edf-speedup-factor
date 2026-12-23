# Revisiting the Speedup Factor of Partitioned EDF

Elsevier `elsarticle` manuscript prepared for *Information and Computation*.

- **Authors:** Xin Han, Hanbin Yang, Zizhao Chen, Zhishan Guo, Xingwu Liu
- **Key results:** Improves the bounds on the relaxation factor $\rho$ from $[1.5, 14/9]$ to $(1.5027, 1.5380)$, disproving the conjecture that $\rho = 1.5$, and narrows the asymptotic speedup factor bound of $\mathrm{P}^{DM}$-EDF for constrained-deadline sporadic tasks on identical multiprocessors.

## Repository Contents

| File | Description |
| --- | --- |
| `BetterBounds.tex` / `BetterBounds.pdf` | Clean, submission-ready manuscript (no revision markup) |
| `BetterBounds_annotated.tex` / `BetterBounds_annotated.pdf` | Annotated review copy with highlighted edits, `[Rev #k]` tags, and concise Chinese rationale notes |
| `CoverLetter.tex` / `CoverLetter.pdf` | Submission-ready cover letter to the Editor-in-Chief (uploaded separately in Editorial Manager) |
| `verify_witness.py` | Self-contained Python 3 script (standard library only) verifying all witness vectors, feasibility checks up to $t = 13{,}479{,}872$, Table 1, and upper-bound constants |
| `references.bib` | Cleaned BibTeX bibliography database |
| `elsarticle-num.bst` | Elsevier numbered bibliography style |
| `eta-xi.png` | Fig. 1: Auxiliary sequence $\{\eta_n\}$ vs. $\{\xi_n\}$ |
| `decomposition.png` | Fig. 2: Triangular summation domain decomposition |
| `upperbound-flow.png` | Fig. 3: Proof dependency flow in Section 5 |
| `changeorder.png` | Fig. 4: Changing the order of summation in Lemma 12 |

## Building from Source

### Clean submission version (`pdflatex`)

```bash
pdflatex BetterBounds.tex
bibtex BetterBounds
pdflatex BetterBounds.tex
pdflatex BetterBounds.tex
```

### Annotated review version (`xelatex`)

```bash
xelatex BetterBounds_annotated.tex
bibtex BetterBounds_annotated
xelatex BetterBounds_annotated.tex
xelatex BetterBounds_annotated.tex
```

## Verifying the Examples

Requires Python 3 (standard library only, no third-party packages):

```bash
python verify_witness.py
```

Checks all six numerical claims in under 2 seconds using exact integer/rational arithmetic (plus 50-digit `Decimal` and Simpson cross-checks for the closed-form integral in Lemma 13).

## Notes

- This manuscript is an extended journal version of the paper published at IEEE RTSS 2021.
- Compiling `BetterBounds_annotated.tex` requires `xelatex` with the `ctex` package and Chinese font support; the clean submission version (`BetterBounds.tex`) compiles with standard `pdflatex`.
