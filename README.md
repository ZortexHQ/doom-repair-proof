# DOOM repair proof

The DOOM encoding maps a binary field into a norm-one set where no four distinct elements sum to zero. The proof also establishes maximal Boolean degree, bounds linear character sums, and gives rank separation probabilities for a uniformly random binary basis at the protocol field size.

[Read the proofs](PROOF.md) · [Inspect the checker](verify.py) · [View verification runs](https://github.com/ZortexHQ/doom-repair-proof/actions/workflows/verify.yml)

## Reproduce the checks

Run `python3 verify.py` with Python 3.8 or later. The checker validates the field constructions and exhaustively checks all unordered pairs in each norm-one group. It also checks the top Boolean coefficient at each size and enumerates all nonzero output masks at the two indicated sizes.

| Base field size | Encoded elements | Distinct unordered pair sums | Boolean degree | Maximum absolute character sums with zero and nonzero input masks |
|---:|---:|---:|---:|---:|
| 16 | 16 | 136 | 4 | 8, 12 |
| 64 | 64 | 2,080 | 6 | 16, 28 |
| 256 | 256 | 32,896 | 8 | |

The same script evaluates the rank failure bounds for a 256-dimensional basis with exact rational arithmetic. Each GitHub Actions run records the tested commit and attaches the script transcript. The historical repository had seven GitHub Actions runs, six passing and one failing, under a different workflow. This repository has its own proof-checking workflow. Its scope covers the encoding and uniform-basis results above.
