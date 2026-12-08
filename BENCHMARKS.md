# Protocol benchmark evidence

## Workstation

The December 7 workstation experiment compared OpenMPCC with DOOM using a 90-coefficient mixer, revealed output, a loopback Unix channel, the portable Apple Silicon arm64 backend, Rust 1.96.0, and release builds with LTO. Figures are amortized per query. The table shows online costs. The CSV also gives preprocessing time, preprocessing communication, and total communication for each variant. One KB means 1,000 bytes. [All historical measurements](evidence/workstation.csv)

| Batch | OpenMPCC online bytes | DOOM online bytes | OpenMPCC online µs | DOOM online µs |
|---:|---:|---:|---:|---:|
| 1 | 801.0 | 705.0 | 1229.8 | 1240.5 |
| 4 | 356.5 | 320.5 | 1235.5 | 374.4 |
| 16 | 245.4 | 224.4 | 562.6 | 453.3 |
| 64 | 217.7 | 200.4 | 666.0 | 356.4 |
| 256 | 210.7 | 194.4 | 625.1 | 355.0 |
| 1024 | 209.0 | 192.9 | 544.3 | 298.5 |

Across those batches DOOM used 7.7%–12.0% fewer online bytes. At batch 1,024, online time fell 45.2% and preprocessing time fell 22.3%. At batch one, online time rose 0.9%. These are individual measurements. The source tables supply no timing distributions. The CSV transcribes Tables 2 and 3 of manuscript revision `508dc27e50289f001049459b74e37c54bd2ea51b`.

## Linux run

On December 8, 2026, GitHub Actions rebuilt both protocols from the locked dependencies and executed them on the same Ubuntu 24.04 x86-64 runner with Rust 1.96.0. All communication measurements agreed with the workstation tables at their displayed precision. At batch 1,024 the runner measured **242.2 versus 158.8 µs** per online query and **209.0 versus 192.9 bytes** for OpenMPCC and DOOM respectively. At batch one, DOOM was faster on this runner and slower on the workstation. These timings qualify comparisons on either host.

The driver warms up each variant at batch one, takes the larger of client and server times for each phase, and sums the bytes written by both parties. It checks the first DOOM output in each batch against a clear evaluation. The public copy of the driver shows the measurement boundaries. Its protocol crates live in the private implementation repository. [Benchmark driver](evidence/bench_head_to_head.rs) · [Unedited benchmark stdout](evidence/linux-run.txt) · [Public consistency checks](benchmark_checks.py)

The implementation CI run was `48069221621`, revision `6f57f834f5dfa8f4d59f47bfa2e3d12f412d559f`, with implementation sources from `f01f9023cc8800f480785d689760810d3bf300a1`. It executed `cargo run --locked --release --example bench_head_to_head` after the test suite. The public workflow independently parses both datasets, checks batch coverage and byte totals with rounding tolerance, and recomputes the comparisons. It does not time a fresh Rust build.

## Implementation tests

In the same run, `cargo test --locked --release mobius --lib` passed **10 tests**. They covered ordinary and secret-shared outputs, algebraic invariants, mixer construction and agreement between two mixer implementations, mask reuse, and rejection of inconsistent encodings or tampered openings. The exact test names and Rust harness summary are recorded below. The harness filtered out 35 unrelated tests. The tests exercise implementation behavior; the security claim and its assumptions are given in the simulation argument. [Rust test transcript](evidence/rust-tests.txt) · [Protocol theorem](PROTOCOL.md)
