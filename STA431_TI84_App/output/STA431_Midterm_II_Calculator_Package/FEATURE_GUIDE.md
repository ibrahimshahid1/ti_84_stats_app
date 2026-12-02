# STA 431 Midterm II: features and worked derivations

This guide accompanies the TI-84 Plus CE programs launched with **PRGM > STAM2**.
Use **HELP > FIND MY SOLVER** when the question gives unfamiliar numbers. Homework
presets are practice data; the general solvers ask for the current question's data.

On **CE OS 5.3+**, including the connected calculator's **OS 5.8.0**, keep **all 16
programs in Archive** and run STAM2 normally from PRGM. Archived program files persist
through a normal RAM reset, while execution and working lists/strings still need free
temporary RAM. Keep the computer backup as well. TI confirms execution from RAM or
Archive in its [programming guide](https://education.ti.com/html/webhelp/EG_TI84PlusCECode/EN/Subsystems/e-guide_prog_en/Content/M_EnterCommandLine/M_ExeProgram.HTML).

The new derivation routes are **SOLVERS > MGF TOOLS > DIVIDE TRANSFORM**,
**FINITE PMF MGF**, and the automatic pages in **EXPONENTIAL RATE** and
**QUADRATIC LOG MGF**. For discrete marginal formulas use **DISCRETE TABLE >
FORMULA/GRID > MARG/CONDITIONAL > MARGINAL TABLES**; the point-marginal choices
show the individual addends. **LINEAR COMBOS** now shows its derivations after
the existing data-entry prompts.

## What the overnight version already implemented

| Given / asked | Existing tool and coverage |
|---|---|
| Finite PMF or joint PMF | **SOLVERS > DISCRETE TABLE**: normalization, moments, covariance, correlation, marginal and conditional tables, event probabilities, functions and product moments. Manual rows or formula/grid input; up to 30 pairs. |
| Joint PDF and its support | **JOINT DENSITY**: rectangles, triangles, sum constraints, linear bounds, quadrant and numeric curved bounds; normalization and a retained model for subsequent questions. |
| Probability over a joint region | **EVENTS + LIMITS**: inequalities, sums, min/max, rectangles, complements and event conditioning; written integration limits, split regions and reversed order. |
| Marginal or conditional PDF formula | **JOINT DENSITY > FORMULAS**: polynomial formulas on supported straight-edged regions; conditional mean formulas. |
| Conditional on a value | **GIVEN A VALUE**: marginal density value, conditional PDF, conditional moments and interval probabilities. This differs from conditioning on an interval event. |
| Joint continuous moments | **MOMENTS + COV**: means, second moments, variances, product moment, covariance, correlation and functions of the pair. |
| Joint CDF | **CDF OF X AND Y**: rectangle and tail probabilities, min/max, marginal CDFs, PDF recovery and a route from PDF to CDF. |
| One-variable PDF | **DENSITY+INTEGRAL**: finite-bound normalization, moments, intervals, functions and raw/central moments. |
| Numerical iterated integral | **DOUBLE INTEGRAL**: explicit bounds, coarse/refined comparison and a new-resolution option. |
| MGF | **MGF TOOLS**: exponential-rate and quadratic-log templates, numerical moments from a typed MGF, affine transformations and evaluation. |
| Given means, variances and covariances | **LINEAR COMBOS**: one or two combinations of up to three variables; means are optional. |
| Definitions and method selection | **ENCYCLOPEDIA**, **HELP**, and the Homework 4–5 walkthroughs. |

## Derivations to understand and copy

### Exponential PDF to MGF

For a rate \(\lambda>0\), the density is \(f(x)=\lambda e^{-\lambda x}\), \(x>0\).
The rate is the coefficient of \(x\) in the negative exponent. For
\(\tfrac12e^{-x/2}\), enter rate **1/2**.

\[
\begin{aligned}
M_X(t)&=E(e^{tX})
=\int_0^\infty e^{tx}\lambda e^{-\lambda x}\,dx\\
&=\lambda\int_0^\infty e^{-(\lambda-t)x}\,dx
=\lambda\left[-\frac{e^{-(\lambda-t)x}}{\lambda-t}\right]_0^\infty
=\frac{\lambda}{\lambda-t},\qquad t<\lambda.
\end{aligned}
\]

The restriction follows from decay at infinity: \(\lambda-t>0\).
Then

\[
M_X'(t)=\frac{\lambda}{(\lambda-t)^2},\quad
M_X''(t)=\frac{2\lambda}{(\lambda-t)^3},\quad
E(X)=\frac1\lambda,\quad E(X^2)=\frac2{\lambda^2},\quad
\operatorname{Var}(X)=\frac1{\lambda^2}.
\]

For Homework 5 Q3, \(\lambda=3\): \(M_X(t)=3/(3-t)\), \(t<3\),
\(E(X)=1/3\), \(E(X^2)=2/9\), and \(\operatorname{Var}(X)=1/9\).
Replacing the rate by any positive value gives the same method.

### Quadratic log MGF and the transformation \(Z=(X-m)/s\)

Suppose \(M_X(t)=e^{Ct+Dt^2}\), where \(D\ge0\). Differentiate the entire exponential:

\[
M_X'(t)=(C+2Dt)M_X(t),\qquad
M_X''(t)=\{2D+(C+2Dt)^2\}M_X(t).
\]

Thus \(E(X)=C\), \(E(X^2)=C^2+2D\), and \(\operatorname{Var}(X)=2D\).
When \(D>0\), this is the normal MGF; \(D=0\) is a constant random variable.

For \(Z=(X-m)/s\), \(s\ne0\), first convert to \(aX+b\):
\(a=1/s\), \(b=-m/s\). The derivation uses the definition of an MGF:

\[
\begin{aligned}
M_Z(t)&=E[e^{t(aX+b)}]=e^{bt}E[e^{(at)X}]
=e^{bt}M_X(at)\\
&=e^{-mt/s}e^{Ct/s+Dt^2/s^2}
=e^{((C-m)/s)t+(D/s^2)t^2}.
\end{aligned}
\]

For Homework 5 Q4, \(C=4,D=8,m=4,s=4\):

\[
M_Z(t)=e^{-t}e^{4(t/4)+8(t/4)^2}
=e^{-t+t+t^2/2}=e^{t^2/2}.
\]

Therefore \(E(Z)=0\), \(\operatorname{Var}(Z)=1\), and \(Z\sim N(0,1)\).
Both original and transformed MGFs exist for every real \(t\).

For an exponential MGF under a general affine transform, the domain is
\(at<\lambda\): \(t<\lambda/a\) for \(a>0\), \(t>\lambda/a\) for \(a<0\),
and all real \(t\) for \(a=0\). A negative scale reverses the inequality.

### Finite PMF to MGF

For finitely many outcomes \(x_i\) with probabilities \(p_i\),

\[
M_X(t)=\sum_i p_i e^{x_it},\qquad
M_X'(t)=\sum_i x_ip_i e^{x_it},\qquad
M_X''(t)=\sum_i x_i^2p_i e^{x_it}.
\]

Every finite sum exists for all real \(t\). At zero the exponential factors
equal one, leaving the familiar sums for \(E(X)\) and \(E(X^2)\).
For outcomes \(0,1,2\) with weights \(1,2,1\),
\(M_X(t)=1/4+(1/2)e^t+(1/4)e^{2t}\), mean 1 and variance 1/2.
The app normalizes raw weights before constructing the sum.

### Discrete marginal PMFs: sum over the other variable

For Homework 4 Q1, \(p(x,y)=c(x+y^2)\) on
\(x\in\{1,2\}\), \(y\in\{1,2,3\}\). First normalize:

\[
1=c\sum_{x=1}^2\sum_{y=1}^3(x+y^2)=37c,
\qquad c=1/37.
\]

Keep the retained variable symbolic while summing the other one:

\[
\begin{aligned}
g(x)&=\sum_y p(x,y)
=\frac{(x+1)+(x+4)+(x+9)}{37}
=\frac{3x+14}{37},&&x\in\{1,2\},\\
h(y)&=\sum_x p(x,y)
=\frac{(1+y^2)+(2+y^2)}{37}
=\frac{3+2y^2}{37},&&y\in\{1,2,3\}.
\end{aligned}
\]

Both PMFs are zero outside their listed supports. The marginal tables are
\(g(1)=17/37,g(2)=20/37\) and
\(h(1)=5/37,h(2)=11/37,h(3)=21/37\).
For a different grid, the number of terms and the sums of powers change;
the summation rule stays the same. A finite table remains valid even when
no useful polynomial formula is available.

### Linear combinations: show every covariance term

If \(U=c+\sum_i a_iX_i\), then

\[
E(U)=c+\sum_i a_i\mu_i,\qquad
\operatorname{Var}(U)=\sum_i a_i^2\sigma_i^2
+2\sum_{i<j}a_ia_j\sigma_{ij}.
\]

For Homework 5 Q5, \(W=2X+100\), \(V=1.1Y\), so
\(W+V=100+2X+1.1Y\). Enter the coefficients 2 and 1.1 and offset 100:

\[
\operatorname{Var}(W+V)
=2^2(300)+1.1^2(500)+2(2)(1.1)(150)
=1200+605+660=2465.
\]

For Homework 5 Q6, \(U=3X-2Y+Z\):

\[
\begin{aligned}
\operatorname{Var}(U)
&=3^2(4)+(-2)^2(9)+1^2(2)\\
&\quad+2(3)(-2)(1)+2(3)(1)(-1)+2(-2)(1)(0)\\
&=36+36+2-12-6+0=56.
\end{aligned}
\]

For two combinations \(U=c+\sum_i a_iX_i\), \(V=d+\sum_i b_iX_i\),

\[
\operatorname{Cov}(U,V)=\sum_i a_ib_i\sigma_i^2
+\sum_{i<j}(a_ib_j+a_jb_i)\sigma_{ij}.
\]

The covariance cross-term coefficient is \(a_ib_j+a_jb_i\), not automatically
\(2a_ia_j\). Give a missing variable coefficient zero. Constants affect
means but do not affect variance or covariance. Zero covariance alone
does not establish independence.

## Useful next extensions

After these requested derivation tools, the most useful additions would be:

1. A handoff from a joint table or density directly to LINEAR COMBOS, reusing
   its computed moments so the same numbers need not be retyped.
2. Input standard deviations and correlations as an alternative to variances
   and covariances, using \(\sigma_{ij}=\rho_{ij}\sigma_i\sigma_j\).
3. Additional analytic MGF families and independent-sum workflows, with their
   convergence conditions and derivations shown explicitly.

The tests run a token-stream simulator. Transfer and try the actual programs
on the TI-84 Plus CE before relying on them; runtime and expression-entry
behavior on the calculator remain separate checks.

## Corrections included in this pass

The original 283 automated checks passed before the targeted review. The review
found cases outside that coverage, so new regressions were added for the repairs:

* A conditional-formula cancellation loop could hang for a uniform density on
  a shifted rectangle such as 10<X<20, 0<Y<1. Cancellation now requires an actual
  polynomial factor, uses a scale-aware residual and stops at the polynomial degree.
* Matching a numerical 3-by-3 grid could incorrectly produce an independence
  verdict. It now reports an inconclusive check. A polynomial coefficient-rank
  failure proves nonfactorization without printing a false witness pair.
* Invalid entered CDFs could pass the initial checks and produce negative
  probabilities. Lower-edge checks and probability-range guards reject
  demonstrated violations. Finite samples still cannot certify an arbitrary CDF.
* A complement calculation labeled its base-region integral as the requested
  event. The integral is now labeled P(BASE REGION), followed by the complement
  subtraction on the result screen.
* Unknown normalization constants typed as mutable calculator letters are
  rejected in the affected shape-entry paths; enter the shape without c.
* Polynomial output uses parentheses around fractional coefficients, avoiding
  the ambiguity between (1/2)x and 1/(2x).
