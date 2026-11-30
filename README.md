# Global optimality of renewal resetting for fixed random targets: symmetric kernels, drift and dimensional thresholds

Jingkun Zhang (张景焜), Independent Researcher, ORCID [0009-0002-5055-2527](https://orcid.org/0009-0002-5055-2527). Astra/Codex supplied candidate results and kernel strategies; ChatGPT contributed mathematical rederivation, equality and uniqueness arguments, quantitative bounds, computational verification and manuscript preparation. Public research note v0.1, not peer reviewed; global novelty is not certified.

## Scope and main results

The target is drawn once and remains fixed; successive search attempts use independent identically distributed, target-independent renewal clocks. The paper develops a positive symmetric Green-kernel inequality and its equality condition. It credits the conjugate-target construction and zero-drift exponential example to Evans and Ray (2025), [DOI 10.1103/2wpq-gl2j](https://doi.org/10.1103/2wpq-gl2j).

- Global lower bound and equality classification over the stated iid policy class.
- Unique finite conjugate-optimal clock laws in dimensions one and three, with exact matched-distance Lomax optima and finite-mean thresholds (density tail exponents strictly above 3 and 4, respectively).
- A conservative explicit strictly positive gap above the relaxed bound for a half-Gaussian distance prior; no assertion of attaining or identifying the true optimum for that prior.
- A two-rate first-cycle example outside the iid class.
- Full constant-drift classification for a one-sided exponential target, including divergence, unique exponential resetting, and unique no-reset regimes when infinite clocks are allowed.

No general-potential, arbitrary-prior existence, or non-iid optimality claim. No field-data validation. Prior-art screening was bounded, not exhaustive.

## Files

- [Full research manuscript (PDF)](A02_A03_global_resetting_v0.1.pdf)
- [Full reproducibility archive (ZIP)](A02_A03_global_resetting_v0.1.zip), including editable LaTeX, figures, generation code, both verification programs, actual numerical output and SHA-256 manifest.
- [Global inequality and zero-drift proof](proof.md)
- [Constant-drift proof](proof_drift.md)
- [Zero-drift verification program](verify_resetting.py)
- [Drift verification program](verify_A03_drift.py)
- [Chinese summary](README_CN.md) · [Artifact registry](ARTIFACTS.md) · [Licensing](LICENSE.md)

## Reproduction

Run `python verify_resetting.py` (standard library) and `python verify_A03_drift.py` (SciPy). Recorded runs passed 9 + 42 + 5 = 56 numerical checks. Extract the reproducibility ZIP to rebuild the manuscript and figures using its instructions. Numerical tests are not formal proofs.

Both public binary files were retrieved and SHA-256 verified against the frozen originals. The historical private-draft wording inside the exact original files is preserved; publication and scoped licensing are authorized as of November 30, 2026. Version 0.1 is published on Zenodo: [10.5281/zenodo.24681723](https://doi.org/10.5281/zenodo.24681723). The integration and actual record pages confirm the version DOI, author/ORCID, title, publication date, open software classification, licensing and AI contribution disclosure. Zenodo lists a separate ZIP archive; independent verification of its downloaded bytes remains pending.
