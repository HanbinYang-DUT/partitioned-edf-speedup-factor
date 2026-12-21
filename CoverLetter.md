# Cover Letter (Draft)

Dear Editor-in-Chief,

We are pleased to submit our manuscript entitled *"Revisiting the Speedup Factor of Partitioned EDF"* by Xin Han, Hanbin Yang, Zizhao Chen, Zhishan Guo, and Xingwu Liu for consideration for publication in *Information and Computation*.

## Overview and Relevance to *Information and Computation*

This paper studies the relaxation factor $\rho$ — the speedup factor of uniprocessor schedulability testing via the piecewise-linear approximate demand bound function — and its direct implications for the speedup factor of Deadline-Monotonic Partitioned-EDF ($\mathrm{P}^{DM}$-EDF) for constrained-deadline sporadic tasks on identical multiprocessors. Building directly on the analytical framework established in *Information and Computation* (Liu et al., Vol. 279, 2021, 104743), we narrow the range of $\rho$ from $[1.5, 14/9]$ to $(1.5027, 1.5380)$, disproving the longstanding conjecture that $\rho = 1.5$ and reducing the gap between the lower and upper bounds by over 36%.

## Summary of Extensions over the IEEE RTSS 2021 Preliminary Version

A preliminary version of this work appeared in the *Proceedings of the 42nd IEEE Real-Time Systems Symposium (RTSS 2021)*, pp. 431–440 (DOI: `10.1109/RTSS52674.2021.00046`). The present journal manuscript substantially extends the conference version in the following four respects:

1. **Stronger lower bound and smaller explicit witness:** We improve the lower bound on $\rho$ from $1.5026$ to $1.5027$ via a two-step lifting and local-tuning construction on $32$ tasks (Theorem 1), accompanied by exact rational verifications of the auxiliary scores and utilization bounds, and reduce the size of the explicit constrained-deadline witness achieving this bound by a factor of five (from $5 \times 10^5$ tasks in RTSS 2021 to $10^5$ tasks in Corollary 2).
2. **Complete, self-contained proofs of omitted lemmas:** We provide full, rigorous proofs for all core upper-bound lemmas whose proofs were omitted from the conference version due to page limitations (Lemmas 8, 9, 10, and 12 in RTSS 2021, corresponding to Lemmas 7, 8, 9, and 11 in the present manuscript).
3. **Explicit finite-$n$ error analysis replacing unproved asymptotic arguments:** Throughout Section 5, we replace the qualitative $o(1)$ error terms of RTSS 2021 with explicit, uniform $O(1/n)$ finite-$n$ upper bounds (Lemmas 11–13) and prove Theorem 2 directly via the nearly increasing property of $\{\eta_n\}$ (Lemma 4). This completely eliminates the reliance on the unproved limit-convergence lemma (Lemma 14 in RTSS 2021).
4. **Analytical integral evaluation, verification code, and overall refinement:** We derive an exact closed-form analytical evaluation of the upper-bound integral in Lemma 13 in place of the numerical software (Mathematica) computation used in RTSS 2021, fix minor rounding/editorial issues from the conference version (including correcting the gap-reduction percentage from $33\%$ to over $36\%$ and tightening the rounding bound on $496/1875$ from $0.2645$ to $0.26454$), provide a self-contained Python verification script (`verify_witness.py`, linked in Theorem 1) allowing reviewers to independently verify all witness constructions and bounds in ~2 seconds, and refine the exposition, normalizing lemma presentation (Appendix A), and illustrations throughout.

## Submission Declarations

- This manuscript is an extended version of the aforementioned IEEE RTSS 2021 conference paper, which is properly cited and disclosed both on the title page and in the Introduction. It is not currently under consideration for publication elsewhere.
- All authors have reviewed and approved the final manuscript and agree to its submission to *Information and Computation*.

> **Authors to confirm before submission**
>
> 1. **Author list and order change relative to RTSS 2021:** RTSS 2021 listed (Xingwu Liu, Zizhao Chen, Xin Han [corr.], Zhenyu Sun, Zhishan Guo [corr.]), whereas this manuscript lists (Xin Han, Hanbin Yang, Zizhao Chen, Zhishan Guo, Xingwu Liu [corr.]). Add one brief sentence here explaining the change and confirming written consent from all authors involved, including Zhenyu Sun.
> 2. **Corresponding author(s), affiliations, and emails:** Confirm the corresponding author(s), current affiliations/postal codes (especially Aff2: Beijing `100077` vs. `100803`), and emails below.
> 3. **Declarations and funding:** Confirm final grant numbers / Acknowledgments, Declaration of competing interest, CRediT author roles, Data availability statement, and Elsevier's generative AI disclosure (if AI tools were used for language polishing).

Thank you for your time and consideration.

Sincerely,

Xingwu Liu (Corresponding Author)  
School of Mathematical Sciences, Dalian University of Technology  
Dalian, 116024, China  
Email: `liuxingwu@dlut.edu.cn`
