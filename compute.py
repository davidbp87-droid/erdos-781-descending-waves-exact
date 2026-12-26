#!/usr/bin/env python3
"""Exact f(k) for k=3..6, Erdos #781 (descending waves), via MILP.

f(k) = least n such that every 2-colouring of {1..n} contains a
monochromatic k-term descending wave x1<...<xk (gaps nonincreasing).
For each k we exhibit a wave-free colouring of [1, k^2-k] (MILP feasible)
and prove infeasibility at n = k^2-k+1 (HiGHS, solver-certified).
Hence f(k) = k^2-k+1 for k=3,4,5,6, matching the Brown-Erdos-Freedman
lower bound.  Requires numpy, scipy (HiGHS).  Run: python3 compute.py
"""
import itertools
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix


def waves(n, k):
    return [S for S in itertools.combinations(range(n), k)
            if all(S[i + 1] - S[i] >= S[i + 2] - S[i + 1]
                   for i in range(k - 2))]


def solve(n, k, timelimit=900):
    W = waves(n, k)
    m = len(W)
    A = lil_matrix((2 * m + 1, n), dtype=float)
    for i, S in enumerate(W):
        for j in S:
            A[i, j] = 1
            A[m + i, j] = 1
    A[2 * m, 0] = 1  # symmetry: colour of 1 fixed to 0
    lb = np.concatenate([np.full(m, -np.inf), np.full(m, 1.0), [0.0]])
    ub = np.concatenate([np.full(m, k - 1.0), np.full(m, np.inf), [0.0]])
    t = time.time()
    r = milp(c=np.zeros(n),
             constraints=[LinearConstraint(A.tocsr(), lb, ub)],
             integrality=np.ones(n), bounds=Bounds(0, 1),
             options={"time_limit": timelimit, "mip_rel_gap": 0})
    dt = time.time() - t
    colouring = None
    if r.x is not None:
        colouring = "".join(str(int(round(v))) for v in r.x)
    print(f"k={k} n={n} waves={m} status={r.status} time={dt:.1f}s "
          f"colouring={colouring}", flush=True)
    return {"k": k, "n": n, "waves": m, "status": int(r.status),
            "seconds": round(dt, 1), "colouring": colouring}


def main():
    results = {}
    for k in (3, 4, 5, 6):
        n0 = k * k - k
        feas = solve(n0, k)
        infeas = solve(n0 + 1, k)
        assert feas["status"] == 0 and feas["colouring"], feas
        assert infeas["status"] == 2, infeas  # HiGHS: infeasible
        results[str(k)] = {"f": n0 + 1, "feasible_at_f_minus_1": feas,
                           "infeasible_at_f": infeas}
    with open("results.json", "w") as fh:
        json.dump(results, fh, indent=1)
    print("f(3..6) =", [results[str(k)]["f"] for k in (3, 4, 5, 6)])


if __name__ == "__main__":
    main()
