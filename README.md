# bayesian-satoshi

A pedagogical Monte Carlo simulation illustrating how Bayesian reasoning can be applied to a real-world question: evaluating a prominent case for the identity of Satoshi Nakamoto.

Companion code for the Substack article.

## Purpose

This script is a teaching tool for several concepts:

- **Bayesian updating** — combining a prior with multiple pieces of evidence via likelihood ratios
- **Sensitivity analysis** — exploring how uncertainty in individual likelihood ratios propagates to the posterior
- **Monte Carlo simulation** — using random sampling (log-uniform draws) to characterize a distribution rather than relying on point estimates
- **Prior sensitivity** — seeing how different starting assumptions affect conclusions

## What it does

The script evaluates ten categories of evidence (eight supporting, two counter-evidence), each with a likelihood ratio drawn from a log-uniform distribution over a plausible range. It combines them into an overall likelihood ratio and computes posterior probabilities under three different priors:

| Prior | P(H) |
|---|---|
| Uniform over candidates | 1/620 |
| Short-list | 1/12 |
| Broad CS population | 1/10,000 |

For each prior it reports posterior percentiles and exceedance probabilities (e.g., P(posterior > 95%)).

Readers are encouraged to adjust the likelihood ratio ranges in the script to explore how the conclusions change.

## Usage

Requires Python 3 and NumPy.

```bash
python satoshi_monte_carlo.py                # 1M draws, seed=42
python satoshi_monte_carlo.py --draws 500000 # fewer draws
python satoshi_monte_carlo.py --seed 99      # different seed
```

## License

MIT
