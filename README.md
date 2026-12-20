# Adjusted discriminants of unions of powered conjugates

**\*\*Musa Hyder · Independent Researcher · Paper 3 · private review draft**

[Read the 11-page PDF](paper3.pdf) · [LaTeX source](paper3.tex) · [Fixed-sample checker](checks/review.py) · [Data guide](data/README.md)

Theorem 1 concerns the adjusted polynomial discriminant of distinct positive powers of one nontorsion unit. Its asymptotic hypothesis is vanishing **total** log measure. Growth of the exponents can invalidate that hypothesis even when the original measure tends to one. No resolution of Lehmer's conjecture or priority claim is made.

## Rebuild and check

Tested with CPython 3.12 and SymPy 1.14.0. Use a clean virtual environment. The replay runs offline once dependencies are present.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
./verify.sh
```

Run `./build.sh` separately with pdfLaTeX, Latin Modern, microtype, AMS, geometry, fancyhdr, xcolor, booktabs and hyperref. It writes intermediates under build/ and replaces the local PDF. Check the distributed manifest before rebuilding, as different TeX distributions may produce different bytes.

## Review priorities

1. Check the ordered fibre quotient and divisibility direction in Lemma 2, including equal-size fibres and repeated prime ratios.
2. Check the assignment of repeated levels by maximum weight and the discarded nonnegative terms in Section 4.
3. Check the error estimates before each limit in Section 5. Only the first limit fixes both the integer weight and the prime-window exponent.
4. Compare prior arguments for reducible unions with unequal fibres. The references identify overlap, without claiming that every published implication has been excluded.
5. Distinguish the empirical strict crossing and mathematical weak threshold. The table counts input-set records once across paths.

## Release status

Private. No DOI, public license, publication or submission. Before a public deposit, obtain author sign-off, review the references and priority, confirm appropriate disclosure of all previous assistance and third-party data terms, and remove private review markings only from a separately approved release. Keep the source, PDF, checks and fixed evidence together. Git history, credentials, working notes and raw research conversations are outside the deposit payload.
