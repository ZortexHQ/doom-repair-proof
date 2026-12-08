# DOOM repair proof

The DOOM input encoding maps a binary field into a set where no four distinct elements sum to zero. This repository gives the algebraic proof for every field size covered by the theorem and an independent, exhaustive computation for three small fields.

[Read the proof](PROOF.md) · [Inspect the checker](verify.py) · [View verification runs](https://github.com/ZortexHQ/doom-repair-proof/actions/workflows/verify.yml)

## Reproduce the finite checks

Run `python3 verify.py` with Python 3.8 or later. The checker constructs each extension field, verifies a full multiplicative cycle, enumerates the image of the encoding, and checks every unordered pair of distinct norm-one elements.

| Base field size | Encoded elements | Distinct unordered pair sums |
|---:|---:|---:|
| 16 | 16 | 136 |
| 64 | 64 | 2,080 |
| 256 | 256 | 32,896 |

On GitHub, select a verification run to see the tested commit and the three measured counts. The same transcript is attached to the run. These checks exercise finite instances. The proof covers the protocol choice of base field size 2¹²⁸. The claim here concerns the encoding geometry alone.
