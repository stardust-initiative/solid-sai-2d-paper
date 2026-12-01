# Digested figure data — submitted revision 3

This folder provides the numerical series, maps and table values behind the
submitted figures. It is a figure-data release, not an exact rendering or
simulation-reproduction package. It does not contain manuscript artwork, raw
campaign archives, upstream monthly inputs, or plotting/reconstruction machinery.

`manifest.json` maps all 34 figures to their data and submitted PDF pages,
records the submitted PDF hashes, and includes data-file checksums and array
shapes/NetCDF dimensions. `data/Table_S1.csv` contains the digested Table S1 values.
No manuscript text or figures have been changed by this packaging step.

CSV headers and NetCDF coordinates/attributes define fields and units. NPZ files
contain named NumPy arrays (read with `numpy.load(..., allow_pickle=False)`).
Injection pressures are in hPa, latitude in degrees north, forcing in W m-2,
residence time in years, and particle diameter in micrometres unless the field
name states otherwise. Efficiency epsilon is signed net SARF per Tg/year;
heating cost eta is temperature change per cooling magnitude. NaNs/missing
entries remain missing. Arrays are not filled or cosmetically smoothed here.
The forcing products retain their submitted paired aerosol-minus-zero convention
where applicable; daily IRF benchmark and LBLRTM validation data are distinct.

The data selections follow the submitted figure scripts. Seasonal averages and
plotted diagnostic combinations have already been performed. Internal baseline
comparisons, unplotted kernel/configuration data and verification-only fields
are omitted. Monthly series are retained only where they are themselves plotted
(e.g. burden convergence).

B2 observed fractions are recovered from the submitted image, with digitisation
uncertainty; they are not original IRIS spectra. B3 curves are digested from the
recovered original Mie cache. Figure 1 supplies the model/Lagranto curves; its
literature background is Figure 10 of Garny et al. (2024), identified in the
manuscript, rather than a bundled copy of that paper.

Optional integrity check (Python standard library only):

```bash
python figures/check_data.py
```

## Figure/data map

| Figure | PDF page (1-based) | Data | Definition / selection |
|---|---|---|---|
| 01 | main_revised.pdf p. 6 | [curves.csv](data/Figure_01/curves.csv) | Age-of-air curves for the 2-D model and Lagranto. The comparison background is Figure 10 of Garny et al. (2024); the third-party paper/artwork is not bundled. |
| 02 | main_revised.pdf p. 8 | [mass_fractions.json](data/Figure_02/mass_fractions.json) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| 03 | main_revised.pdf p. 10 | [forcing.csv](data/Figure_03/forcing.csv) | Daily SW IRF in W m-2; latitude in degrees north. Missing entries are retained. Figure 3: uniform-layer day 91. B1: tropical and symmetric transported cases, days 80 (MAM) and 172 (JJA). |
| 04 | main_revised.pdf p. 11 | [bars_perband_forcing_silica.csv](data/Figure_04/bars_perband_forcing_silica.csv)<br>[bars_perband_forcing_calcite.csv](data/Figure_04/bars_perband_forcing_calcite.csv)<br>[profiles_heating_silica.csv](data/Figure_04/profiles_heating_silica.csv)<br>[profiles_heating_calcite.csv](data/Figure_04/profiles_heating_calcite.csv) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| 05 | main_revised.pdf p. 14 | [burden_ratio.nc](data/Figure_05/burden_ratio.nc) | Global burden ratio, simultaneous pressure-matched source / Lagranto; continuous 10 Tg/year, year-five mean. Only the plotted pressure-matched series is included. |
| 06 | main_revised.pdf p. 15 | [data.nc](data/Figure_06/data.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| 07 | main_revised.pdf p. 16 | [Figure_7_tropopause.csv](data/Figure_07/Figure_7_tropopause.csv)<br>[Figure_7_values.csv](data/Figure_07/Figure_7_values.csv) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| 08 | main_revised.pdf p. 17 | [plotted_arrays.npz](data/Figure_08/plotted_arrays.npz) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| 09 | main_revised.pdf p. 18 | [ratios.npz](data/Figure_09/ratios.npz) | Net SARF ratio for 300/500 nm. ratio axes: case, injection pressure, injection latitude. tp_* describes the tropopause overlay. |
| 10 | main_revised.pdf p. 19 | [ratios.npz](data/Figure_10/ratios.npz) | Seasonally alternating / continuous symmetric ratios. Array axes: rate, injection pressure, injection latitude; both cases have coagulation. |
| 11 | main_revised.pdf p. 21 | [values.csv](data/Figure_11/values.csv) | Signed net forcing efficiency and raw tropical temperature-maximum heating cost; figure cooling-efficiency curves plot minus the signed efficiency. |
| 12 | main_revised.pdf p. 22 | [paired_SW_LW_maps.npz](data/Figure_12/paired_SW_LW_maps.npz) | SW and LW SARF in W m-2; array axes: material (silica, calcite), injection pressure, latitude magnitude. 500 nm particles. Tropopause overlay is a hemisphere mean. |
| 13 | main_revised.pdf p. 23 | [maps.npz](data/Figure_13/maps.npz) | Continuous symmetric coagulating 500 nm particles. Map axes: material, injection pressure, injection latitude. Epsilon: W m-2 per Tg yr-1; eta: K per W m-2. |
| A1 | main_revised.pdf p. 32 | [seasonal_maps.nc](data/Figure_A1/seasonal_maps.nc) | Saved seasonal means on the native plotted grids; monthly reconstruction inputs omitted. Kyy is displayed in units of 1e5 m2/s; Kyp in m Pa/s; Kpp in Pa2/s. |
| A2 | main_revised.pdf p. 32 | [seasonal_maps.nc](data/Figure_A2/seasonal_maps.nc) | Saved seasonal means on the native plotted grids; monthly reconstruction inputs omitted. Kyy is displayed in units of 1e5 m2/s; Kyp in m Pa/s; Kpp in Pa2/s. |
| A3 | main_revised.pdf p. 33 | [seasonal_maps.nc](data/Figure_A3/seasonal_maps.nc) | Saved seasonal means on the native plotted grids; monthly reconstruction inputs omitted. Kyy is displayed in units of 1e5 m2/s; Kyp in m Pa/s; Kpp in Pa2/s. |
| A4 | main_revised.pdf p. 34 | [seasonal_streamfunction.nc](data/Figure_A4/seasonal_streamfunction.nc) | Plotted seasonal TEM residual streamfunction (equal-month 2008–2017 climatology); exact poles remain masked, 10–100 hPa. No monthly input archive included. |
| B1 | main_revised.pdf p. 39 | [forcing.csv](data/Figure_B1/forcing.csv)<br>[burden.csv](data/Figure_B1/burden.csv) | Daily SW IRF in W m-2; latitude in degrees north. Missing entries are retained. Figure 3: uniform-layer day 91. B1: tropical and symmetric transported cases, days 80 (MAM) and 172 (JJA). |
| B2 | main_revised.pdf p. 40 | [bar_values.csv](data/Figure_B2/bar_values.csv) | Observed fractions digitised from the submitted figure (one-pixel uncertainty included); model fractions from the four-window Planck weighting. Not an original IRIS spectral archive. |
| B3 | main_revised.pdf p. 42 | [curves.npz](data/Figure_B3/curves.npz) | Digested original Mie cache: backscatter/volume and absorption/volume in inverse micrometres, wavelength in micrometres, plus displayed spectral weighting functions. No Mie calculation or spectral coefficient cache is required. |
| B4 | main_revised.pdf p. 46 | [aggregate_points.csv](data/Figure_B4/aggregate_points.csv)<br>[sphere_curves.csv](data/Figure_B4/sphere_curves.csv)<br>[monomer_markers.csv](data/Figure_B4/monomer_markers.csv) | B is backscatter/volume in inverse micrometres, D is effective aggregate diameter in nm. Sphere curves and 22-wavelength monomer markers are supplied as plotted values; resolution-check points are excluded. |
| S1 | supplement.pdf p. 1 | [data.nc](data/Figure_S1/data.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S2 | supplement.pdf p. 3 | [mass_fractions.csv](data/Figure_S2/mass_fractions.csv) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S3 | supplement.pdf p. 4 | [figure_S3.nc](data/Figure_S3/figure_S3.nc)<br>[tropopause.nc](data/Figure_S3/tropopause.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S4 | supplement.pdf p. 5 | [forcing.nc](data/Figure_S4/forcing.nc)<br>[tropopause.nc](data/Figure_S4/tropopause.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S5 | supplement.pdf p. 6 | [heating_cost.nc](data/Figure_S5/heating_cost.nc)<br>[tropopause.nc](data/Figure_S5/tropopause.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S6 | supplement.pdf p. 7 | [curves.nc](data/Figure_S6/curves.nc) | Column-density means and envelopes use year 5 for climatological winds, years 4–10 for sequential winds. Burden time series are the plotted monthly curves. |
| S7 | supplement.pdf p. 8 | [compare_sulfates_visioni23_figure_data.nc](data/Figure_S7/compare_sulfates_visioni23_figure_data.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S8 | supplement.pdf p. 9 | [curves.nc](data/Figure_S8/curves.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S9 | supplement.pdf p. 10 | [data.nc](data/Figure_S9/data.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S10 | supplement.pdf p. 11 | [data.nc](data/Figure_S10/data.nc) | Saved numerical figure data; coordinates and field names are retained from the plotted products. |
| S11 | supplement.pdf p. 12 | [mass_fractions.csv](data/Figure_S11/mass_fractions.csv) | Final (365-day) mass fractions for the three schemes. Normalisation uses all nine bins; only the plotted bins N<=64 are supplied. Kernels, model configuration and integration histories are omitted. |
| S12 | supplement.pdf p. 13 | [burden_curves.csv](data/Figure_S12/burden_curves.csv) | Monthly total-burden curves by physical scenario; internal job identifiers and convergence-audit summaries omitted. |
| S13 | supplement.pdf p. 14 | [figure_S13_values.csv](data/Figure_S13/figure_S13_values.csv) | lat (degrees north), p (hPa), eta (heating cost), etac (tropopause-level heating cost); both costs in K per W m-2. The common tropopause overlay is in Figure 13 maps.npz. |
