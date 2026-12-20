# Evidence guide

The primary records are UTF-8 JSON or newline-delimited JSON. Use arbitrary-precision integers. The decimal display strings are for inspection only.

- inputs.json maps sample labels to integer coefficient vectors in ascending exponent order.
- edges.jsonl records [coefficients, a, b, working absolute resultant, Smith diagonal, prime records]. A prime record is [prime, positive elementary-divisor valuations, power exponent, discriminant exponent, residual exponent]. The full resultant is the working value raised to k. The stored Smith diagonal is supporting evidence. The standalone checker recomputes the full resultant and checks the determinant product, without rebuilding each Smith form.
- sets.jsonl stores 3,653 distinct cases. I is the sorted exponent set. D denotes the product of individual absolute discriminants, den is N^N and num is D times the residual product raised to 2k. The signed comparison uses exact integers. The field essential alone is insufficient to classify a first crossing unless all proper subsets are checked. The standalone checker reconstructs the classification directly.
- scores.jsonl lists 159 selected prefixes on 27 paths. Only the 15 two-element rows with nonzero old identify the selected earlier witnesses. The earlier screen is selection context, outside the standalone replay.
- ledger.md and ledger.tex are stamped prefix tables. In these exports the C column denotes residual credit, distinct from the reserve in the proof. The F column includes inherited credit moved out of C. The D column is the excluded discriminant-related part of edge resultants.
- protocol.txt records the input design. high.txt is a separate high-degree spot check. archive-replay.txt and mutations.txt are historical receipts. The standalone checker does not rerun high-degree controls, search for inputs, certify log-measure selection ceilings, replicate every mutation, or verify the analytic proof.

## Historical provenance

These source revisions identify the earlier calculations. The standalone checker needs none of the original repositories.

* Flicker audit 886787b5ff91eb6f1978d9534554b3a1dc94b89b
* Vault archive 9c338bde5c7547f8058066078c4eaaa39f602481
* Source inputs 3188e262c4be06631557029cb03732239ba1a581 and 8d797ba06948f4bc052c39227942994ee621d759

The three core JSONL files match the archived output digests. The checker uses the declared paths and coefficients, recomputes the power polynomials, discriminants, full resultants, clean prime assignments and inherited exclusions, then enumerates subset relationships. The archived FLINT pipeline removed matched factors successively. The standalone SymPy implementation uses a fixed modulus and polynomial least common multiples.

## External inputs

The auxiliary high-degree check in high.txt uses four polynomial records at degrees 40, 80, 120 and 160 from the ancillary data for Chervonyi, Gukov and Luong, [arXiv:2610.30277v2](https://arxiv.org/abs/2610.30277v2), Section 6. The source table SHA-256 is `a16b3f688505f61d5669b0eb32cfd2b15cfe35eb7d908b2513c0d050bb2f39cf`. These records are cited as inputs, with no claim of ownership or global minimality. The source table and third-party papers are not distributed here.
