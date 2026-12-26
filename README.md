# Erdős #781 — exact f(k) for k≤6 (finite partial)

Let f(k) be the least n such that every 2-colouring of {1,...,n}
contains a monochromatic k-term descending wave x1<...<xk, i.e. gaps
x_{i+1}-x_i nonincreasing. Brown–Erdős–Freedman (1990) proved
k^2-k+1 ≤ f(k) ≤ (k^3-4k+9)/3 and asked whether f(k)=k^2-k+1 always;
Alon–Spencer (1989) proved f(k) ≫ k^3, so f(k)=Θ(k^3) and the answer
is no in general. This package computes exact small values only.

## Result (exact, computer-assisted)

  k    : 3  4  5  6
  f(k) : 7 13 21 31   (= k^2-k+1 in each case)

So the Brown–Erdős–Freedman lower bound is tight for k≤6; the first
k where f(k) > k^2-k+1 is at least 7. (f(3)=7 is also in
LeSaulnier–Robertson 2007.) Wave-free colourings of [1,f(k)-1] are in
`results.json`.

Method: MILP (HiGHS via scipy.optimize.milp) with two clauses per
k-term descending wave (not all colour 0, not all colour 1) and the
colour of 1 fixed; feasible at n=f(k)-1, solver-certified infeasible
at n=f(k). Adversarial second implementation: plain backtracking over
colourings (standard library only, `verify.py`) independently proves
no wave-free colouring exists at n=f(k) for k=3,4,5,6, and finds one
at n=f(k)-1 for k≤5. Negative controls included. The k=6
infeasibility is thus confirmed by two unrelated implementations;
only the witness colourings rely on the MILP, and they are checked
directly from the definition.

## Novelty / prior work

Checked 2026-12-26: no Erdős Problem a Day submission and no
December 2026 Zenodo/DataCite claim for #781 located; no OEIS sequence
for f(k) located by description or values (hence no b-file/Links
values found to duplicate). Prior work declared: Brown–Erdős–Freedman
(1990) bounds; Alon–Spencer (1989) cubic lower bound;
LeSaulnier–Robertson (2007) AW(k;r) bounds and AW(3;2)=7; Patil
(12 Dec 2026, Palomar Registry) explicit cubic upper bound. No exact
f(4), f(5) or f(6) was located in these sources. Negative searches
are not a priority proof.

## Reproduce

  python3 compute.py    # MILP feasibility/infeasibility; results.json
  python3 verify.py     # witness check + backtracking + controls

Requires Python 3, numpy, scipy (HiGHS) for compute.py; verify.py is
standard library only. The k=6 MILP infeasibility takes a few minutes;
the backtracking check is faster.
