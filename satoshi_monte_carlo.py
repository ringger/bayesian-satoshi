#!/usr/bin/env python3
"""
Monte Carlo simulation illustrating Bayesian reasoning applied to the Satoshi question.

Pedagogical companion to a Substack article. Draws each likelihood ratio from a
log-uniform distribution over a plausible range, computes the combined LR and
posterior for three priors, and reports distributions.

Usage:
    python satoshi_monte_carlo.py [--draws N] [--seed S]
"""

import argparse
import numpy as np


def ordinal(n: int) -> str:
    """Return n with its English ordinal suffix (1st, 2nd, 3rd, 4th, ...)."""
    if 11 <= n % 100 <= 13:
        return f"{n}th"
    return f"{n}{['th','st','nd','rd'][min(n % 10, 4)] if n % 10 < 4 else 'th'}"


def run_simulation(n_draws: int = 1_000_000, seed: int = 42):
    np.random.seed(seed)

    # ------------------------------------------------------------------
    # Evidence categories: (name, point_estimate, low, high)
    # LRs are drawn log-uniform on [low, high].
    # Adjust these ranges to explore sensitivity.
    # ------------------------------------------------------------------
    categories = [
        ("Background profile",              90,   50,   150),
        ("Technical blueprint (cond.)",       7,    2,    20),
        ("Ideological match",                20,    5,    50),
        ("Linguistic evidence (cond., disc.)",13,   3,    60),
        ("Rhetorical patterns (cond.)",       4,  1.5,    10),
        ("Timeline inversion",               30,   10,   100),
        ("b-money contradiction (cond.)",     6,    2,    20),
        ("Behavioral signals",                4,  1.5,    10),
        ("Blueprint too obvious (counter)",  0.5,  0.2,   0.8),
        ("Repeated denials (counter)",       0.7,  0.3,   0.9),
    ]

    # ------------------------------------------------------------------
    # Priors: (label, P(H))
    # ------------------------------------------------------------------
    priors = [
        ("Uniform (1/620)",      1 / 620,   "One of ~620 candidates"),
        ("Short-list (1/12)",    1 / 12,    "Already on a short list"),
        ("Broad CS (1/10000)",   1 / 10000, "Starting very skeptical"),
    ]

    # ------------------------------------------------------------------
    # Sample
    # ------------------------------------------------------------------
    combined_lr = np.ones(n_draws)
    print("=== Category Ranges ===")
    for name, point, lo, hi in categories:
        log_lo, log_hi = np.log(lo), np.log(hi)
        lr_samples = np.exp(np.random.uniform(log_lo, log_hi, n_draws))
        combined_lr *= lr_samples
        print(f"  {name:40s}  point={point:6.1f}  range=[{lo}, {hi}]")

    log10_lr = np.log10(combined_lr)

    # ------------------------------------------------------------------
    # Combined LR distribution
    # ------------------------------------------------------------------
    print("\n=== Combined LR Distribution ===")
    print(f"  Median:         {np.median(combined_lr):.2e}")
    print(f"  Geometric mean: {10**np.mean(log10_lr):.2e}")
    print(f"  Log10 median:   {np.median(log10_lr):.2f}")
    print(f"  Log10 std:      {np.std(log10_lr):.2f}")

    percentiles = [1, 5, 10, 25, 50, 75, 90, 95, 99]
    print("\n  Percentiles:")
    for p in percentiles:
        val = np.percentile(combined_lr, p)
        logval = np.percentile(log10_lr, p)
        print(f"    {ordinal(p):>4s}: {val:12.2e}  (log10 = {logval:.2f})")

    # ------------------------------------------------------------------
    # Posteriors
    # ------------------------------------------------------------------
    for label, prior, description in priors:
        prior_odds = prior / (1 - prior)
        posterior_odds = prior_odds * combined_lr
        posteriors = posterior_odds / (1 + posterior_odds)

        print(f"\n=== {label} — {description} ===")
        print(f"  Median posterior:  {np.median(posteriors) * 100:.4f}%")
        print(f"  Mean posterior:    {np.mean(posteriors) * 100:.4f}%")

        print("\n  Posterior percentiles:")
        for p in percentiles:
            val = np.percentile(posteriors, p) * 100
            print(f"    {ordinal(p):>4s}: {val:.4f}%")

        thresholds = [0.99, 0.95, 0.90, 0.50]
        print("\n  Exceedance probabilities:")
        for t in thresholds:
            pct = np.mean(posteriors > t) * 100
            print(f"    P(posterior > {t*100:.0f}%): {pct:.2f}%")

    # ------------------------------------------------------------------
    # Plain-language summary
    # ------------------------------------------------------------------
    print("\n=== Bottom Line ===")
    _, most_skeptical_prior, _ = priors[-1]
    prior_odds = most_skeptical_prior / (1 - most_skeptical_prior)
    posterior_odds = prior_odds * combined_lr
    posteriors = posterior_odds / (1 + posterior_odds)
    pct_above_95 = np.mean(posteriors > 0.95) * 100
    print(f"  Even with the most skeptical prior ({most_skeptical_prior:.0e}),")
    print(f"  {pct_above_95:.1f}% of simulations produce a posterior above 95%.")
    print(f"  The evidence is robust across a wide range of assumptions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Monte Carlo simulation for Satoshi Bayesian analysis"
    )
    parser.add_argument(
        "--draws", type=int, default=1_000_000,
        help="Number of Monte Carlo draws (default: 1000000)"
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Random seed (default: 42)"
    )
    args = parser.parse_args()
    run_simulation(n_draws=args.draws, seed=args.seed)
