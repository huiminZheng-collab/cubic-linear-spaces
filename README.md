# A sharp intersection bound for linear spaces on cubic hypersurfaces

**[Paper (PDF)](paper/cubic.pdf)** · [LaTeX source](paper/cubic.tex) · [Timestamp verification](timestamp/VERIFY.md)

**Preprint v1 · 2026-12-26T16:32:31Z**  
Chinese text with an English abstract. This is an AI-assisted proof draft open for independent mathematical review. It has not been peer reviewed or formally verified.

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

The proof uses formal polynomial restriction, including in characteristics two and three. It does not require a computational enumeration of ranks. To build the paper, run XeLaTeX twice on `cubic.tex` in the `paper` directory with a TeX installation that includes CTeX and Fandol. The manifest identifies the supplied files. Independently compiled PDFs may differ in metadata.

## 中文说明

本文研究任意域上单个三次齐次式的全部最大维线性零空间之交。文中给出全秩精确上界的证明，并重述已知的等号构造。有限域上采用形式恒等消失。论文使用 OpenAI Codex 辅助研究、撰写与核查，欢迎独立审阅。

## Version record

[RELEASE-MANIFEST.sha256](RELEASE-MANIFEST.sha256) identifies the exact paper, source, README and Git attributes. The edition time above is the preparation time. The independent RFC 3161 time is in the [verification record](timestamp/VERIFY.md). The timestamp establishes the existence of the recorded digest. It does not establish authorship, mathematical correctness or priority. The manuscript omits personal names. The public GitHub account is visible.

