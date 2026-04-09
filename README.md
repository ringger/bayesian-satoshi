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

## Method

The approach is a **Bayes factor analysis with Monte Carlo sensitivity analysis**. It uses the odds form of Bayes' theorem:

> posterior odds = prior odds × likelihood ratio

This is Bayesian reasoning stripped to its simplest form — no generative model, no parameter estimation, no MCMC. The hypothesis is binary (Satoshi or not), so the entire analysis reduces to assessing how strongly each category of evidence favors the hypothesis, then combining those assessments multiplicatively.

**What the likelihood ratios represent.** Each LR is a direct analyst judgment: "How much more likely is this evidence if the hypothesis is true than if it is false?" These are not derived from a statistical model — they are informed estimates, the same kind of reasoning a detective or intelligence analyst would use.

**What the Monte Carlo does.** Rather than committing to a single point estimate for each LR, the simulation draws each one from a log-uniform distribution over a plausible range. This propagates the analyst's *epistemic uncertainty about their own assessments* forward to the posterior. The result is not a single posterior probability but a distribution of posteriors, showing how sensitive the conclusion is to reasonable variation in the inputs.

This places the method in the tradition of **evidential Bayes factors** (cf. Kass & Raftery, 1995; Jaynes, 2003) combined with **probabilistic sensitivity analysis** from decision analysis. It is "robust Bayesian" in the informal sense: it checks whether the conclusion survives across a range of plausible assumptions rather than depending on any single set of inputs.

## Usage

Requires Python 3 and NumPy.

```bash
python satoshi_monte_carlo.py                # 1M draws, seed=42
python satoshi_monte_carlo.py --draws 500000 # fewer draws
python satoshi_monte_carlo.py --seed 99      # different seed
```

## License

MIT
