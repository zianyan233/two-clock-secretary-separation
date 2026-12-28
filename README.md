# Two Clocks Separate Chosen and Random Order in the Secretary Problem with Predictions

[Zenodo DOI](https://doi.org/10.5281/zenodo.25707060)

**Independent AI-assisted preprint · 2026-12-28** · [Yuanhongde Wang](https://orcid.org/0009-0002-0915-1481) · [PDF](paper/main.pdf) · [LaTeX](paper/main.tex)

Scheduling only the predicted winner at one of two times guarantees 0.308 with smooth consistency for all sizes. Perfectly consistent random order cannot guarantee 0.307. This separates the models without determining the chosen order optimum.

**Problem source:** [Helia Karisani, Mohammadreza Daneshvaramoli, Hedyeh Beyhaghi, Mohammad Hajiesmaili and Cameron Musco, ITCS 2026, Section 1.3, page 86:7, unnumbered separation question.](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.86/LIPIcs.ITCS.2026.86.pdf). This is follow-up work, not a publication at the source venue.

## Verification

Lean checks 250 cleared integer inequalities for the finite large stream cases and an induction for the ordinary tail. Python uses exact fractions and integers for the finite minima, tail constants, 28 independent small order checks and a Bellman upper sum. The probability model, survival identities, reduction to integer tests, analytic tail arguments, ordinal reduction and coupling are proved on paper. This is not a full Lean formalization.

Not peer reviewed or formalized end to end. [Lean output](lean/axioms.log) · [Finite checks](verification/verify.log).

~~~sh
shasum -a 256 -c SHA256SUMS
./lean/verify.sh
python3 -I -B verification/verify.py
(cd paper && tectonic main.tex)
~~~

Copyright © 2026 Yuanhongde Wang (zianyan233). [All rights reserved; see terms](LICENSE).
