#!/usr/bin/env python3
"""Independent verification for Erdos #781 package (stdlib only).

1. Witness check: colourings in results.json at n=f(k)-1 contain no
   monochromatic k-term descending wave (checked from the definition).
2. Adversarial second implementation: plain backtracking search over
   colourings (colour of 1 fixed) proves no wave-free colouring exists
   at n=f(k), for k=3,4,5,6, without any MILP solver.
3. Negative controls: tampered witnesses / claims must be rejected.
Run: python3 verify.py
"""
import itertools
import json
import sys
import time

sys.setrecursionlimit(10000)


def waves(n, k):
    return [S for S in itertools.combinations(range(n), k)
            if all(S[i + 1] - S[i] >= S[i + 2] - S[i + 1]
                   for i in range(k - 2))]


def has_mono_wave(colouring, k):
    n = len(colouring)
    for S in waves(n, k):
        if len({colouring[j] for j in S}) == 1:
            return S
    return None


def backtrack_exists(n, k):
    """True iff a wave-free 2-colouring of [0..n-1] exists (col[0]=0)."""
    ending = [[] for _ in range(n)]
    for S in waves(n, k):
        ending[S[-1]].append(S[:-1])
    col = [-1] * n
    col[0] = 0
    nodes = 0

    def dfs(i):
        nonlocal nodes
        nodes += 1
        if i == n:
            return True
        for c in (0, 1):
            if any(all(col[j] == c for j in pre) for pre in ending[i]):
                continue
            col[i] = c
            if dfs(i + 1):
                return True
            col[i] = -1
        return False

    t = time.time()
    found = dfs(1)
    return found, nodes, round(time.time() - t, 1)


def main():
    with open("results.json") as fh:
        results = json.load(fh)
    ok = True
    for k in (3, 4, 5, 6):
        entry = results[str(k)]
        f = entry["f"]
        colouring = entry["feasible_at_f_minus_1"]["colouring"]
        assert len(colouring) == f - 1, (k, colouring)
        bad = has_mono_wave(colouring, k)
        print(f"k={k}: witness length {len(colouring)} mono wave: {bad}")
        ok &= bad is None
        found, nodes, secs = backtrack_exists(f, k)
        print(f"k={k}: backtracking at n={f}: colouring exists={found} "
              f"nodes={nodes} time={secs}s")
        ok &= not found
        # sanity: backtracker must find a colouring at n=f-1 for k<=5
        if k <= 5:
            found2, _, _ = backtrack_exists(f - 1, k)
            print(f"k={k}: backtracking at n={f-1}: exists={found2}")
            ok &= found2
    # Negative controls
    mono = "0" * 20
    assert has_mono_wave(mono, 5) is not None
    tampered = list(results["5"]["feasible_at_f_minus_1"]["colouring"])
    # flipping every bit must stay wave-free (symmetry); instead append
    # a constant block, which must be detected
    assert has_mono_wave("".join(tampered) + "11111", 5) is not None
    found, _, _ = backtrack_exists(12, 4)  # f(4)-1: must exist
    assert found
    print("negative controls: PASS")
    print("VERIFY", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
