# Extremal cubic forms and their maximal linear spaces

**English preprint v1 · 27 December 2026**

[Read the paper](paper/pw-rigidity.pdf) · [LaTeX source](paper/pw-rigidity.tex) · [File manifest](RELEASE-MANIFEST.sha256) · [Timestamp verification](timestamp/VERIFY.md)

## The question

Let $f$ be a nonzero cubic over an arbitrary field $k$. Let $r$ be the minimum codimension of a linear space on which $f$ restricts to the zero polynomial. Write $n$ for the codimension of the intersection of all such spaces of codimension $r$, taken over $k$. The [earlier paper](../english/paper/cubic-en.pdf) gives the sharp bound $n\leq\binom{r+2}{2}$. Which cubics attain it?

Theorem 1 gives a proof that for $r\geq4$ equality characterizes the complete-graph cubic of [Polishchuk and Wang](https://arxiv.org/pdf/2206.09121v1#page=5) up to a linear change of variables over $k$ and the addition of unused variables.

$$
f=\sum_{1\le i<j\le r+1}x_i x_j y_{ij}.
$$

All displayed variables are independent. The proof uses formal polynomial identities over finite fields as well. The paper includes the estimates needed from the earlier argument and treats a single cubic.

## Reading and checking the proof

* Sections 2–5 and Appendix A develop the bilinear estimates and account for the simultaneous choices of directions in successive quotients.
* Sections 6–9 prove strictness if two optimal generating spaces meet in codimension at least four in each. Section 10 recovers the extremal configuration in the remaining cases.
* Section 11 recovers the vertex lines from the support after reduction by one linear form.
* Section 12 computes the Fano scheme of the displayed cubic over every field. The scheme calculation for this model is independent of the general classification.

From this directory, run the following commands with pdfLaTeX and Python 3.9 or newer. The source includes its bibliography. The supplied PDF was compiled with TeX Live 2024. Recompilation can change the PDF metadata.

```sh
sha256sum -c RELEASE-MANIFEST.sha256
mkdir -p build
for pass in 1 2 3
do
  pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build paper/pw-rigidity.tex
done
python3 checks/fano_charts.py
```

The [optional check](checks/fano_charts.py) uses the Python standard library with assertions enabled. It computes the edge tangent dimension and vertex Hilbert function in ranks 4 through 7 over the prime fields of characteristics 2, 3 and 5. Compare the output with the [recorded results](checks/results.txt). These finite computations check examples in Section 12. The general proof does not rely on them.

## Status and provenance

This is an AI-assisted research preprint open for independent scrutiny. Internal checks included attempts to construct counterexamples. There has been no external peer review or formal verification. The earlier [Chinese](../paper/cubic.pdf) and [English](../english/paper/cubic-en.pdf) manuscripts remain available with their original manifests. This paper has its own signed file manifest and RFC 3161 timestamp. The manuscript has no author byline. The hosting account and repository history are public.

