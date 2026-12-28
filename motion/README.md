# Moving families of maximal linear spaces on cubic hypersurfaces

**Anonymous · Preprint v1 · 28 December 2026**

[Paper](paper/moving-families.pdf) · [LaTeX](paper/moving-families.tex) · [Proof supplement](paper/proof-supplement.pdf) · [Checks](checks/) · [Timestamp and verification](timestamp/VERIFY.md)

## Question and result

Let $r$ be the least codimension of a linear space on which a nonzero cubic vanishes as a polynomial over a field $k$. Let $n$ be the codimension of the intersection of all such spaces of codimension $r$ over $k$. The paper treats $r\ge4$ and

$$
n=\binom{r+2}{2}-1.
$$

Theorem A states that the minimum and the intersection commute with every field extension. The reduced geometric parameter space has positive dimension exactly when a linear change over $k$, with unused variables omitted, gives

$$
\sum_{1\le i\le j\le r}x_i x_j y_{ij}
$$

in independent variables. Its reduction is then the disjoint union of a rational point and a projective space of dimension $r-1$. The theorem does not classify all finite configurations at this value of $n$.

Theorem B bounds the span of any family of optimal generators of diameter at least five. The proof compares a pair of original generating spaces before projecting their coefficient spaces.

## Proof dependencies

Read the main article first. Sections 8 and 9 specify the results used from the [supplement](paper/proof-supplement.pdf) and the earlier [rigidity preprint, version 1](../rigidity/paper/pw-rigidity.pdf) cited as [R]. The supplement collects research notes at different stages of the argument. Dates, running heads, local numbering and statements about the status of open cases refer to the individual notes. Its bookmarks and the table below use PDF viewer pages. Two pointers to a repository revision are rendered as v1. External links in the collected notes are omitted.

| Pages | Note |
|---:|---|
| 1–13 | Levels |
| 14–19 | Wide |
| 20–26 | TwoParameters |
| 27–36 | AllSix |
| 37–41 | SideSix |
| 42–44 | Seven |
| 45–48 | Diameter |
| 49–57 | AllFive |
| 58–69 | AllFour |
| 70–91 | RankSix |
| 92–108 | RankFive |
| 109–128 | RankFour |
| 129–145 | One dimension below the cubic intersection bound [P] |
| 146–164 | Descent |
| 165–180 | Moving |
| 181–188 | Singular |

## Reproduction

Run pdfLaTeX three times on the source from the paper directory. A local build may differ in PDF metadata. Use Python 3.10 or later with assertions enabled for the checks.

~~~sh
python -B checks/checks.py
~~~

Compare the output with [results.txt](checks/results.txt). The programs test numerical inequalities and finite examples, including small characteristics. They cannot verify the geometric hypotheses or establish the universal statements. The [manifest](RELEASE-MANIFEST.sha256) identifies the supplied edition. Its timestamp gives evidence of existence by the recorded time. It does not certify authorship, priority or correctness.

## Authorship and AI disclosure

The author directed the research, selected the questions and requested anonymous publication. OpenAI Codex participated extensively in developing mathematical approaches, proofs and counterexample searches, checking the literature, writing and running computations, drafting and revising the English text, and preparing the release. Multiple Codex agents examined parts of the proof and challenged one another's arguments. These checks were internal AI reviews. There has been no independent external peer review or formal verification. This release is a preprint.

The paper and the new files omit personal author details. The hosting account and existing repository history remain visible.
