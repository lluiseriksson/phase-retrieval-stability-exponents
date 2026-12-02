# Phase-Retrieval Stability Exponents (`phase-retrieval-stability-exponents`)

Standalone Lean 4.36.0 formalization and AST-pure zero-float Python verification suite accompanying:

> **Exact Entropic Stability Exponents, Catalan–Clausen Circular Rearrangement, Paley–Seidel Conference ETF Dichotomy, and Grassmannian Plücker–Ptolemy Obstructions for Real Phase Retrieval**  
> Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Core Results
1. **Complete Exact Resolution of Bandeira's Open Problem 21 (*Randomstrasse101 2025*, Apr 2026):** For i.i.d. standard Gaussian $A \in \mathbb{R}^{N \times M}$ with $N = \lfloor \alpha M \rfloor$ ($\alpha > 1$), $\lim_{M \to \infty} \omega_M(A)^{1/M} = (\alpha - 1)^{\alpha - 1} / \alpha^\alpha$ in probability; at the real phase-retrieval threshold $N = 2M - 1$ ($\alpha = 2$), $\beta_{\mathrm{Gaussian}} = 1/4$ exact!
2. **Exact Catalan–Clausen Circular Rearrangement Theorem for Real Harmonic Tight Frames:** For all $M \ge 2$ and $N \ge M + 1$, exact two-sided Lagrange-polynomial circular rearrangement yields $\lim_{M \to \infty} \omega_M(A_{\mathrm{harm}}^{(M, \lfloor \alpha M \rfloor)})^{1/M} = \exp\bigl(-\frac{\alpha}{\pi}[\mathrm{Cl}_2(\pi/\alpha) + \mathrm{Cl}_2(\pi - \pi/\alpha)]\bigr)$, specializing at $N = 2M - 1$ to $e^{-4G/\pi} \approx 0.311535$ (Catalan's constant $G$), strictly beating i.i.d. Gaussian matrices for every $\alpha > 1$ with ratio rising monotonically to $\pi/2$.
3. **Exact Paley–Seidel Conference ETF Prime vs. Square-Prime-Power Dichotomy:** Every prime $q \equiv 1 \pmod 4$ yields a full-spark real ETF via Chebotarev's theorem with $\omega(A_{\mathrm{Paley}}^{(q)})^2 = 1 - q^{-1/2}\max_{|S|=M}\lambda_{\max}(C_q[S])$ (certified zero-float at $q = 5, 13, 17$ across all $10$, $1{,}716$, and $24{,}310$ subsets, beating Harmonic by $8\times$ at $M=7$ and $17.6\times$ at $M=9$), whereas every odd square prime power $q = s^2 = p^{2r}$ collapses to $\omega(A_{\mathrm{Paley}}^{(q)}) = 0$ via an explicit $(-\sqrt{q})$-eigenvector $v = \mathbf{1}_{L_\alpha^*} - \mathbf{1}_{L_\beta^*}$ on $2\sqrt{q} - 2 \le M$ vertices.
4. **Universal Deterministic Bounds & Grassmannian Plücker–Ptolemy Obstructions (Balan–Wang Conjecture 20):** Exact $M=2$ Mercedes–Benz optimum ($1/\sqrt{2}$), universal 2D-projection bound $\omega(A) \le \sqrt{2}\sin(\pi/(2M+2))\max_k \|A_k\|_2$, universal ordered-domain Plücker–Ptolemy golden-ratio bound $\min|p_S|/\max|p_S| \le \phi^{-1}$ on $\mathrm{Gr}_{\mathbb{R}}(3, 5)$, and the Max-Volume Completely-Bounded-Minor Reduction.

## Quick Verification
```bash
python scripts/verify_phase_retrieval_stability.py
pytest -v
cd lean && lean -DwarningAsError=true PhaseRetrievalStabilityCore.lean
```
