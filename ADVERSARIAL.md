# Adversarial review — Erdős #781

Objections considered and disposition:

1. Wave definition: descending wave = gaps nonincreasing
   (x_j ≥ (x_{j-1}+x_{j+1})/2). Both implementations enumerate
   k-subsets and test gap monotonicity directly; arithmetic
   progressions (constant gaps) are included, as they should be.
   Ascending vs descending is irrelevant by interval reflection, so
   comparison with AW(k;2) literature is valid.
2. Clause encoding: for each wave S, Σ_{i∈S} x_i ≤ k-1 and ≥ 1
   excludes exactly the two monochromatic colourings of S. Colour of
   1 fixed to 0 by complement symmetry.
3. Solver trust: infeasibility at n=f(k) is not left to HiGHS alone;
   verify.py's backtracking search (no shared code) proves the same
   for k=3,4,5,6. Witness colourings are checked from the definition.
4. Lower-bound tightness claim is only for k≤6. Alon–Spencer's
   f(k) ≫ k^3 means f(k) > k^2-k+1 eventually; no contradiction.
5. Negative controls: constant colouring and a witness extended by a
   constant block are detected as containing a monochromatic wave;
   backtracker finds a colouring at n=12,k=4 where one must exist.
