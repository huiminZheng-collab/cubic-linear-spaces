# A sharp intersection bound for linear spaces on cubic hypersurfaces

**[Paper (PDF)](paper/cubic-en.pdf)** · [LaTeX source](paper/cubic-en.tex) · [Timestamp verification](timestamp/VERIFY.md)

**English edition v1 · 2026-12-26T16:46:14Z**  
This directory contains the complete English translation of the [Chinese preprint](../paper/cubic.pdf). The two editions have the same ten sections and numbered equations. This is an AI-assisted proof draft open for independent mathematical review. It has not been peer reviewed or formally verified.

## The question

Let $f$ be a nonzero cubic form on a finite-dimensional vector space over an arbitrary field $k$. Let $r$ be the least codimension of a linear subspace on which $f$ vanishes identically as a polynomial. How large can the codimension of the intersection of all such subspaces of codimension $r$ be?

The paper gives a proof of the sharp value

$$
c_k(r)=\binom{r+2}{2},\qquad r\ge 1.
$$

The proposed upper bound applies to arbitrary families of optimal subspaces, including those which cannot be represented in a common coordinate system. The matching lower bound is the construction in [Polishchuk and Wang, Proposition 3.3](https://arxiv.org/pdf/2206.09121v1#page=5).

## Reading the proof

- Sections 1–3 give the lower bound, a bilinear dimension estimate and a reduction over the original field.
- Sections 4–5 track quadratic support and the span of quadratic evaluations along one sequence of quotients.
- Sections 6–9 treat small diameters, mixed coordinates and one-dimensional parameter spaces. Section 10 assembles the proof.

The proof uses formal polynomial restriction, including in characteristics two and three. It does not require a computational enumeration of ranks. To build the paper, run pdfLaTeX twice on `cubic-en.tex` in the `paper` directory with a TeX installation that includes Latin Modern, titlesec and the usual AMS packages. The manifest identifies the supplied files. Independently compiled PDFs may differ in metadata.

## Chinese edition

The [original paper](../paper/cubic.pdf), [Chinese source](../paper/cubic.tex), [original RFC 3161 record](../timestamp/VERIFY.md) and [original commit](https://github.com/huiminZheng-collab/cubic-linear-spaces/tree/9cb3fa76d143fa1fb836ab7ea77f523c0c94717d) are preserved. No mathematical result has been added to this translation.

## Version record

[RELEASE-MANIFEST.sha256](RELEASE-MANIFEST.sha256) identifies the exact English paper, source and README. The edition time above is the preparation time. The independent RFC 3161 time is in the [verification record](timestamp/VERIFY.md). The timestamp establishes the existence of the recorded digest. It does not establish authorship, mathematical correctness or priority. The manuscript omits personal names. The public GitHub account is visible.

