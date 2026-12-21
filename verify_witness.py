#!/usr/bin/env python3
"""
Exact verification script for:
    "Revisiting the Speedup Factor of Partitioned EDF"
    Xin Han, Hanbin Yang, Zizhao Chen, Zhishan Guo, Xingwu Liu
    (Submitted to Information and Computation)

Uses only the Python 3 standard library (compatible with Python >= 3.7).
Verifies with exact integer/rational arithmetic (and 50-digit Decimal arithmetic
for the closed-form integral in Lemma 13):
    1. Section 4.1 introductory example (n = 7)
    2. Theorem 1, Step 1 witness vector p' (n = 8, LCM + 8 = 80)
    3. Theorem 1, Step 2 witness vector p  (n = 32, LCM + 32 = 13,479,872)
    4. Corollary 2 constrained-deadline witness q (m = 10^5)
    5. Example 1 / Table 1 values (n = 5)
    6. Lemma 13 & Theorem 2 upper-bound constants (c = 0.8)

Usage:
    python verify_witness.py
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math
import time
from typing import Iterable, List, Tuple


def lcm_many(values: Iterable[int]) -> int:
    """Compute the least common multiple of positive integers (Python >= 3.7)."""
    result = 1
    for v in values:
        result = result // math.gcd(result, v) * v
    return result


def dbf_direct(periods: List[int], t: int) -> int:
    """Evaluate sum_{i=1}^n f((t - i) / p_i) directly for integer t >= 1."""
    total = 0
    for i, pi in enumerate(periods, start=1):
        if t >= i:
            total += (t - i) // pi + 1
    return total


def check_feasible_exact(periods: List[int]) -> Tuple[bool, int, int, Tuple[int, int, int], Tuple[int, int, int]]:
    """
    Verify Condition (5):
        sum_{i=1}^n f((t - i) / p_i) <= t   for all integers 1 <= t <= LCM(p) + n.

    Uses an exact jump-point accumulator (bytearray). Since each task releases
    at most one job per integer time point (p_i >= 1), the jump at any t is at
    most n (asserted <= 255). Cross-checks against dbf_direct at t = 1..min(200, T),
    at the tightest slack point for t > n, and at t = T.
    """
    n = len(periods)
    assert n <= 255, "bytearray accumulator requires n <= 255"
    assert all(isinstance(pi, int) and pi > 0 for pi in periods)

    lcm_val = lcm_many(periods)
    horizon = lcm_val + n

    delta = bytearray(horizon + 1)
    for i, pi in enumerate(periods, start=1):
        for t in range(i, horizon + 1, pi):
            delta[t] += 1

    demand = 0
    min_slack_all = (10**18, -1, -1)   # (slack, t, demand)
    min_slack_gt_n = (10**18, -1, -1)  # (slack, t, demand) for t > n
    feasible = True

    for t in range(1, horizon + 1):
        demand += delta[t]
        slack = t - demand
        if slack < min_slack_all[0]:
            min_slack_all = (slack, t, demand)
        if t > n and slack < min_slack_gt_n[0]:
            min_slack_gt_n = (slack, t, demand)
        if t <= 200:
            assert dbf_direct(periods, t) == demand, f"Mismatch at t={t}"
        if demand > t:
            feasible = False
            break

    if feasible:
        if min_slack_gt_n[1] != -1:
            assert dbf_direct(periods, min_slack_gt_n[1]) == min_slack_gt_n[2]
        assert dbf_direct(periods, horizon) == demand

    return feasible, lcm_val, horizon, min_slack_all, min_slack_gt_n


def utilization(periods: List[int]) -> Fraction:
    return sum((Fraction(1, pi) for pi in periods), Fraction(0))


def xi_exact(periods: List[int]) -> Fraction:
    n = len(periods)
    return sum((Fraction(n - i, n * pi) for i, pi in enumerate(periods, start=1)), Fraction(0))


def eta_exact(periods: List[int]) -> Fraction:
    n = len(periods)
    return sum((Fraction(2 * (n - i) + 1, 2 * n * pi) for i, pi in enumerate(periods, start=1)), Fraction(0))


def verify_section4_intro_example() -> None:
    print("[1/6] Section 4.1 introductory example (n = 7)")
    p7 = [8, 9, 5, 6, 7, 8, 12]
    ok, lcm_val, horizon, ms_all, ms_gt = check_feasible_exact(p7)
    u = utilization(p7)
    xi = xi_exact(p7)
    xi_all_n = Fraction(7 - 1, 2 * 7)
    assert ok and u < 1
    assert xi == Fraction(7601, 17640)
    assert xi > Fraction(4308, 10000) > xi_all_n
    print(f"      p = {p7}")
    print(f"      LCM = {lcm_val}, checked t = 1..{horizon}: FEASIBLE (min slack all={ms_all[0]} at t={ms_all[1]}, t>7: {ms_gt[0]} at t={ms_gt[1]})")
    print(f"      utilization = {u} ({float(u):.8f}) < 1")
    print(f"      xi(p) = {xi} ({float(xi):.10f}) > 0.4308 > 3/7 = {float(xi_all_n):.10f}  [PASS]")


def verify_theorem1_step1() -> List[int]:
    print("\n[2/6] Theorem 1, Step 1 (n = 8)")
    p_prime = [12, 8, 6, 8, 6, 8, 9, 12]
    ok, lcm_val, horizon, ms_all, ms_gt = check_feasible_exact(p_prime)
    u = utilization(p_prime)
    eta = eta_exact(p_prime)
    assert ok and lcm_val == 72 and horizon == 80
    assert u == Fraction(71, 72) < 1
    assert eta == Fraction(193, 384) > Fraction(1, 2)
    print(f"      p' = {p_prime}")
    print(f"      LCM = {lcm_val}, checked t = 1..{horizon}: FEASIBLE (min slack all={ms_all[0]} at t={ms_all[1]}, t>8: {ms_gt[0]} at t={ms_gt[1]})")
    print(f"      utilization = {u} ({float(u):.8f}) < 1")
    print(f"      eta(p') = {eta} ({float(eta):.12f}) > 0.5  [PASS]")
    return p_prime


def verify_theorem1_step2(p_prime: List[int]) -> List[int]:
    print("\n[3/6] Theorem 1, Step 2 (n = 32)")
    k = 4
    p_double_prime = [k * p_prime[(j - 1) // k] for j in range(1, 33)]
    eta_pp = eta_exact(p_double_prime)
    assert eta_pp == Fraction(193, 384)

    p = list(p_double_prime)
    p[28:32] = [44, 46, 45, 185]  # p_29, p_30, p_31, p_32

    u = utilization(p)
    eta = eta_exact(p)
    assert u == Fraction(365031, 374440) < 1
    assert eta == Fraction(1204693, 2396416)
    assert eta > Fraction(502705, 1000000)

    t0 = time.perf_counter()
    ok, lcm_val, horizon, ms_all, ms_gt = check_feasible_exact(p)
    elapsed = time.perf_counter() - t0
    assert ok and lcm_val == 13479840 and horizon == 13479872 and horizon < 15_000_000

    print(f"      eta(p'') = {eta_pp} == eta(p') (lifting invariant verified)")
    print(f"      p = {p}")
    print(f"      LCM = {lcm_val}, checked ALL t = 1..{horizon:,} in {elapsed:.2f}s: FEASIBLE")
    print(f"      min slack: all={ms_all[0]} at t={ms_all[1]}; t>32: {ms_gt[0]} at t={ms_gt[1]} (demand={ms_gt[2]})")
    print(f"      utilization = {u} ({float(u):.10f}) < 1")
    print(f"      eta(p) = {eta} ({float(eta):.12f}) > 0.502705  [PASS]")
    return p


def verify_corollary2(p: List[int]) -> None:
    print("\n[4/6] Corollary 2 constrained-deadline witness (m = 10^5)")
    n = len(p)
    k = 3125
    m = n * k
    assert n == 32 and m == 100_000
    assert all(pi > i for i, pi in enumerate(p, start=1)), "Expected p_i > i for all 1..32"

    # Exploit exact block structure q_{(i-1)k + l} = k * p_i for 1 <= l <= k to compute
    # exact rational xi(q) and verify q_j >= j across all 10^5 entries explicitly.
    q = [k * p[(j - 1) // k] for j in range(1, m + 1)]
    assert len(q) == m
    assert all(qj >= j for j, qj in enumerate(q, start=1))

    # Block sum: sum_{l=1}^k (m - ((i-1)k + l)) = k*(m - (i-1)k) - k*(k+1)/2
    xi_q = Fraction(0)
    for i, pi in enumerate(p, start=1):
        num_i = k * (m - (i - 1) * k) - k * (k + 1) // 2
        den_i = m * (k * pi)
        xi_q += Fraction(num_i, den_i)

    # Cross-check identity xi(q) = eta(p) - utilization(p) / (2m)
    assert xi_q == eta_exact(p) - utilization(p) / (2 * m)
    rho_q = 1 + xi_q
    assert xi_q == Fraction(37646291219, 74888000000)
    assert rho_q > Fraction(15027, 10000)

    print(f"      Verified p_i > i (1..32) and q_j >= j (1..{m:,}); feasibility follows from Lemma 4 Step 1")
    print(f"      xi(q)  = {xi_q} ({float(xi_q):.12f})")
    print(f"      rho(tau(q)) = 1 + xi(q) = {float(rho_q):.12f} > 1.5027  [PASS]")


def verify_table1_example() -> None:
    print("\n[5/6] Example 1 / Table 1 (n = 5)")
    p5 = [60, 21, 20, 71, 70]
    ok, lcm_val, horizon, ms_all, ms_gt = check_feasible_exact(p5)
    assert ok
    s_sets = [
        [j for j in range(1, 6) if j + p5[j - 1] <= i + p5[i - 1]]
        for i in range(1, 6)
    ]
    sizes = [len(s) for s in s_sets]
    alpha = sorted(sizes)
    assert s_sets == [[1, 2, 3], [2, 3], [2, 3], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5]]
    assert sizes == [3, 2, 2, 5, 5]
    assert alpha == [2, 2, 3, 5, 5]
    print(f"      p = {p5} (LCM = {lcm_val}, checked t = 1..{horizon}: FEASIBLE)")
    print(f"      i + p_i = {[i + pi for i, pi in enumerate(p5, start=1)]}")
    print(f"      S_i     = {s_sets}")
    print(f"      |S_i|   = {sizes}, sorted alpha_i = {alpha}  [PASS]")


def verify_upper_bound_constants() -> None:
    print("\n[6/6] Lemma 13 & Theorem 2 upper-bound constants (c = 0.8)")
    c = Fraction(4, 5)
    c1 = 2 - 1 / c
    c2 = (2 * c - 1) ** 2 / (4 * c)
    err_coeff = 1 + c2 / (1 - c1)
    b3_exact = (c / 3) * (1 - (1 - c) ** 3)

    assert c1 == Fraction(3, 4)
    assert c2 == Fraction(9, 80)
    assert err_coeff == Fraction(29, 20)
    assert b3_exact == Fraction(496, 1875)
    assert b3_exact < Fraction(26454, 100000)

    # 50-digit Decimal evaluation of closed-form integral in Lemma 13
    getcontext().prec = 50
    closed_form = (
        Decimal(1) / Decimal(8)
        + (Decimal(7) / Decimal(180)) * (Decimal(14) / Decimal(5)).ln()
        - (Decimal(1) / Decimal(10)) * (Decimal(5) / Decimal(2)).ln()
    )
    assert closed_form < Decimal("0.07342")

    # Cross-check closed form against composite Simpson quadrature in u-space
    def integrand_u(u: float) -> float:
        if u == 0.0:
            return 0.0
        return u * math.log((1.0 + 3.0 * u) / (1.0 - u))

    panels_u = 2000
    a_u, b_u = 0.0, 0.6
    h_u = (b_u - a_u) / panels_u
    s_u = integrand_u(a_u) + integrand_u(b_u)
    for j in range(1, panels_u):
        s_u += (4.0 if j % 2 == 1 else 2.0) * integrand_u(a_u + j * h_u)
    quad_u = (1.0 / (4.0 * 0.8)) * (h_u / 3.0) * s_u
    assert abs(quad_u - float(closed_form)) < 1e-12

    # Additional independent check directly in x-space: (1/2) * int_0^{0.1125} g_{0.8}(x) dx
    def g_08(x: float) -> float:
        rad = max(0.0, 0.36 - 3.2 * x)
        u = math.sqrt(rad)
        return math.log((1.0 + 3.0 * u) / (1.0 - u))

    panels_x = 20000
    a_x, b_x = 0.0, 0.1125
    h_x = (b_x - a_x) / panels_x
    s_x = g_08(a_x) + g_08(b_x)
    for j in range(1, panels_x):
        s_x += (4.0 if j % 2 == 1 else 2.0) * g_08(a_x + j * h_x)
    quad_x = 0.5 * (h_x / 3.0) * s_x
    assert abs(quad_x - float(closed_form)) < 1e-6

    const_sum = Fraction(1, 5) + Fraction(26454, 100000) + Fraction(7342, 100000)
    assert const_sum == Fraction(53796, 100000)
    n_thresh = 65000
    err_total = Fraction(145, 100) + Fraction(1, 2)
    assert err_total == Fraction(195, 100)
    final_bound = const_sum + err_total / n_thresh
    assert final_bound == Fraction(53799, 100000) < Fraction(5380, 10000)

    print(f"      c = {c}, c1 = {c1}, c2 = {c2} ({float(c2):.4f}), 1 + c2/(1-c1) = {err_coeff} ({float(err_coeff):.2f})")
    print(f"      (c/3)(1-(1-c)^3) = {b3_exact} ({float(b3_exact):.10f}) < 0.26454")
    print(f"      Integral closed form = {str(closed_form)[:15]} < 0.07342")
    print(f"      Simpson check: u-space diff = {abs(quad_u - float(closed_form)):.2e}, x-space diff = {abs(quad_x - float(closed_form)):.2e}")
    print(f"      0.2 + 0.26454 + 0.07342 = {float(const_sum):.5f}; at N={n_thresh}: {float(final_bound):.5f} < 0.5380  [PASS]")


def main() -> None:
    t_start = time.perf_counter()
    print("=" * 74)
    print("Exact Verification for 'Revisiting the Speedup Factor of Partitioned EDF'")
    print("=" * 74)
    verify_section4_intro_example()
    p_prime = verify_theorem1_step1()
    p = verify_theorem1_step2(p_prime)
    verify_corollary2(p)
    verify_table1_example()
    verify_upper_bound_constants()
    print("=" * 74)
    print(f"ALL 6 VERIFICATION CHECKS PASSED (total elapsed: {time.perf_counter() - t_start:.2f}s)")
    print("=" * 74)


if __name__ == "__main__":
    main()
