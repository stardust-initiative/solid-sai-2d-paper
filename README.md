# Solid-particle stratospheric aerosol injection — a 2-D modeling exploration of the design space

Companion repository for the paper *"Solid-particle stratospheric aerosol
injection: a 2-D modeling exploration of the design space"* (Lederer et al.,
submitted to *Atmospheric Chemistry and Physics*, 2026). This umbrella
repository links the paper, its figure materials, and the public simulation
libraries and input-data engine. The component repositories provide the
machinery for related transport and radiation experiments; figure materials
and driver protocols are versioned separately from those libraries.

## Status

This package accompanies the submitted third revision. It contains the digested data behind 34
submitted figures, plus the Table S1 values. Figure numbering follows that submission. Older packages remain
available through Git history and immutable release tags; `v1.0` is reserved
for paper acceptance.

| Public component | Version |
|---|---|
| Climate runner | [`v0.2.2`](https://github.com/stardust-initiative/stardust-climate/tree/v0.2.2) |
| climlab extension | [`v0.2.1`](https://github.com/stardust-initiative/climlab-stardust-extension/tree/v0.2.1) |
| RRTMG bindings | [`v0.5.1`](https://github.com/stardust-initiative/climlab-rrtmg_stardust/tree/v0.5.1) |
| Convection bindings | [`v0.3.0`](https://github.com/stardust-initiative/climlab-sbm-convection_stardust/tree/v0.3.0) |
| Input-data engine | [`v0.2.1`](https://github.com/stardust-initiative/stardust-2d-inputs/tree/v0.2.1) |
| Input dataset | [`v0.3.0`, DOI 10.5281/zenodo.24318521](https://doi.org/10.5281/zenodo.24318521) |

Software and dataset versions are distinct: input-engine `v0.2.1` selects
input-dataset `v0.3.0`.

## Paper

> Yoav Lederer, Nahliel Wygoda, Dorri Halbertal, and Brian E. J. Rose.
> **Solid-particle stratospheric aerosol injection: a 2-D modeling exploration
> of the design space.** Submitted to *Atmospheric Chemistry and Physics*,
> 2026.
>
> Preprint DOI: [`10.5194/egusphere-2026-2772`](https://doi.org/10.5194/egusphere-2026-2772)

Author affiliations:
- Yoav Lederer (corresponding) — Stardust Labs ltd, Ness Ziona, Israel
- Nahliel Wygoda — Stardust Labs ltd, Ness Ziona, Israel
- Dorri Halbertal — Stardust Labs ltd, Ness Ziona, Israel
- Brian E. J. Rose — University at Albany, State University of New York, USA

## Repository layout

- [`figures/data/`](figures/data/): digested figure and Table S1 values.
- [`figures/manifest.json`](figures/manifest.json): figure-to-data mapping,
  submitted PDF pages, field dimensions and checksums.
- [`figures/README.md`](figures/README.md): data definitions and provenance.
- `scripts/`: historical model drivers; current generic examples are provided
  by the public runner linked below.

| Component | Role |
|---|---|
| [`stardust-climate`](https://github.com/stardust-initiative/stardust-climate) | Climate-model runner library — the model-factory, reference-model, post-processing primitives the pipeline scripts here import. |
| [`climlab-stardust-extension`](https://github.com/stardust-initiative/climlab-stardust-extension) | Extension of `climlab` providing the aerosol-layer radiation coupling, the modified convection, the 2-D meridional diffusion–advection transport, and aerosol optical-depth tables. |
| [`climlab-rrtmg_stardust`](https://github.com/stardust-initiative/climlab-rrtmg_stardust) | Stardust fork of `climlab`'s RRTMG bindings — OpenMP column parallelization, ensemble cloud sampling, spectral SW flux exposure, aerosol-layer (`r_mu`/`t_mu`/`r_bar`/`t_bar`) hooks. |
| [`climlab-sbm-convection_stardust`](https://github.com/stardust-initiative/climlab-sbm-convection_stardust) | Stardust fork of the Simplified Betts–Miller convection scheme, with the explicit surface-pressure variant (`betts_miller_pstar`) needed for the 2-D model's non-uniform pressure grid. |
| [`stardust-2d-inputs`](https://github.com/stardust-initiative/stardust-2d-inputs) | Input-data engine — lean runtime loader + provenance registry, Zenodo-backed for the public release set. |

## Using the current public model

The public runner pins the component versions above. Install in a fresh
conda environment, with a Fortran compiler available for the RRTMG and
convection bindings:

```bash
conda create -n stardust_env python=3.11 -y
conda activate stardust_env
conda install -c conda-forge climlab compilers meson meson-python -y
pip install git+https://github.com/stardust-initiative/stardust-climate.git@v0.2.2
python -m examples.climatic_response_annual_avg --help
```

The input engine downloads the versioned Zenodo files on demand and verifies
their SHA-256 hashes. No private credentials are required. See the
[runner's versioned usage guide](https://github.com/stardust-initiative/stardust-climate/blob/v0.2.2/README.md#running-simulations)
for reference-state and idealized aerosol-layer examples. These examples
illustrate the model machinery; they are not a specification of every
manuscript scenario or a promise of bit-for-bit reproduction.

## Figure data

The [figure-data guide](figures/README.md) accounts for all 34 submitted
main, appendix and supplementary figures. The package supplies digested values
for independent plotting and analysis; it does not prescribe exact typography,
layout or a bit-for-bit simulation workflow. No model or rendering environment
is required to download the data. A standard-library integrity check is available:

```bash
python figures/check_data.py
```

Historical drivers remain under `scripts/`. For current model examples use the
public runner linked above. Earlier figure materials and instructions remain
available in the [v0.2.0 release](https://github.com/stardust-initiative/solid-sai-2d-paper/tree/v0.2.0).

## Data availability

The reference atmospheric state files (ERA5-derived zonal-mean climatologies),
the 2-D transport drivers (TEM-decomposed residual circulation + eddy
diffusivity, isentropic-derived diffusivity and tropopause climatology), and the RRTMG-banded aerosol
optical-property tables ship via the public **Zenodo deposit**:

> **Stardust climate-model input database, v0.3.0.**
> DOI: [`10.5281/zenodo.24318521`](https://doi.org/10.5281/zenodo.24318521)
> (concept DOI: [`10.5281/zenodo.20271741`](https://doi.org/10.5281/zenodo.20271741))

The deposit's README + `deposit_manifest.json` list every file with its
SHA-256 hash, upstream source, and the generator that produced it. The
`stardust-2d-inputs` engine pulls from this deposit on demand and verifies
each file against its hash.

## Contact

- **Scientific / paper correspondence** — corresponding author **Yoav
  Lederer**, [y.lederer@stardust-initiative.com](mailto:y.lederer@stardust-initiative.com)
  (Stardust Labs ltd, Ness Ziona, Israel).
- **Code / repository correspondence** — repository maintainer **Dorri
  Halbertal**, [d.halbertal@stardust-initiative.com](mailto:d.halbertal@stardust-initiative.com)
  (Stardust Labs ltd).

For routine bug reports, documentation problems, or reproducibility
questions, please open a GitHub issue on this repository rather than
emailing directly. For matters that should be reported privately, see
[`SECURITY.md`](SECURITY.md).

## License

This umbrella repository's content (driver scripts, figure code + data,
documentation, citation metadata) is released under the MIT License — see
[`LICENSE`](LICENSE). The individual component repositories carry their own
licenses; please refer to each component for details.

## Citation

If you use any of the materials linked from this repository, please cite the
paper (see [`CITATION.cff`](CITATION.cff) or use the "Cite this repository"
button on GitHub) and, where appropriate, the Zenodo deposit. Final citation
details (ACP DOI, paper volume/page numbers) will land here on acceptance.
