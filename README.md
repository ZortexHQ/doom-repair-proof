# DOOM repair proofs and protocol evidence

DOOM changes the input encoding of a mixed-moduli oblivious pseudorandom function (OPRF). The encoding results are mathematical statements. Protocol security additionally depends on ideal resources and a candidate PRF assumption. Performance figures come from two head-to-head runs.

| Claim | Where to verify it |
|---|---|
| The encoding bijects onto the punctured norm-one group, whose distinct unordered pairs have unique sums | [Image proof](PROOF.md#image-of-the-encoding) · [Zero-square proof](PROOF.md#uniqueness-of-pair-sums) |
| The encoding has maximal Boolean degree and bounded linear character sums | [Degree proof](PROOF.md#maximal-boolean-degree) · [Character-sum proof](PROOF.md#linear-character-sums-of-the-encoding) |
| Random dense and compact mixers satisfy the three rank probability bounds | [Dense proof](PROOF.md#rank-separation-for-a-uniformly-random-basis) · [Torus order and compact sampler](PROOF.md#torus-order-and-compact-sampler) |
| Six-point even weights have distinct nonconstant residues modulo three | [Argument and scope of the historical rank observation](PROOF.md#six-point-observation) |
| The protocol correctly evaluates the specified function | [Target and assumptions](PROTOCOL.md#statement-and-assumptions) · [Encoding, tag conversion, and mask correctness](PROTOCOL.md#correctness) |
| In the stated hybrid model the protocol realizes non-verifiable evaluation against static malicious corruption | [Corrupted-client simulation](PROTOCOL.md#corrupted-client) · [Corrupted-server simulation](PROTOCOL.md#corrupted-server) |
| The concrete implementation passed the protocol tests in the measured build | [Test record and scope](BENCHMARKS.md#implementation-tests) |
| Online communication fell across all six measured workstation batches; timing depended on batch size | [Measurements, conditions, and limitations](BENCHMARKS.md#workstation) · [Independent Linux run](BENCHMARKS.md#linux-run) |

## Reproduce the public checks

From the repository root, run these commands with Python 3.8 or later. They use the standard library and bundled evidence.

```sh
python3 verify.py
python3 protocol_checks.py
python3 benchmark_checks.py
```

The first checks the image, pair sums and degree at field sizes 8, 16, 32, 64 and 256, enumerates all linear masks up to size 64, and evaluates the setup bounds with exact arithmetic. The second exhausts small-field protocol identities. The third recalculates the reported comparisons from the two measurement records. [Public CI runs](https://github.com/ZortexHQ/doom-repair-proof/actions/workflows/verify.yml) include the tested commit and transcript.

The finite-field run produces these results. The character columns give the largest absolute character sums across zero and nonzero input masks, respectively.

| Field size | Encoded elements | Distinct unordered pair sums | Boolean degree | Character maxima |
|---:|---:|---:|---:|---|
| 8 | 8 | 36 | 3 | 6, 8 |
| 16 | 16 | 136 | 4 | 8, 12 |
| 32 | 32 | 528 | 5 | 12, 20 |
| 64 | 64 | 2,080 | 6 | 16, 28 |
| 256 | 256 | 32,896 | 8 | Outside the mask enumeration |

The historical development workflow recorded six passes and one failure before this proof edition was created. The new implementation benchmark has its own run record below. [Benchmark provenance](BENCHMARKS.md#linux-run)

## License

This repository is licensed under the [MIT License](LICENSE).

