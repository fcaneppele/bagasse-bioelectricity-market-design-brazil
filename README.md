# Bagasse bioelectricity market design in Brazil: data and document log

Supporting material for the manuscript *"Firm-energy guarantee rules and biomass bioelectricity in Brazil's
electricity market: an exploratory market-design analysis"* (Guido, Fontana, Gimenes, Frigo and Caneppele),
submitted to *Utilities Policy*.

The primary source is the **CCEE open-data portal**. This repository holds the material **derived** by the study:
the monthly series behind Table 1, the scripts that build it, and the log of regulatory and judicial documents
reviewed. It does not replace the primary sources.

## Contents

| Path | Content |
|---|---|
| `data/raw/` | CCEE BIOMASSA_ACL CSV files, unmodified (CC BY 4.0, CCEE) |
| `data/derived/biomassa_acl_monthly.csv` | Monthly installed capacity (MW), physical guarantee (MW), generation (MWmed), guarantee-to-capacity ratio and month-on-month changes |
| `data/derived/COVERAGE.md` | Coverage, extraction date, missing values, SHA-256 of raw files, check against Table 1 |
| `data/derived/table1_abridged_as_published.csv` | The nine months printed in Table 1 of the manuscript |
| `data/derived/table1_check.csv` | Published vs. recomputed values |
| `data/derived/ccee_sum001_adjustments.csv` | Adjustments listed in the two CCEE SUM001 bulletins cited (June 2014: 12; March 2026: 5 + 5), extracted as factual fields; the CCEE PDFs/pages themselves are not redistributed |
| `data/derived/ccee_sources.csv` | Exact reference of each CCEE document cited: notice number, reference month, URL, Internet Archive copy, SHA-256 of the retrieved bytes |
| `scripts/extract_ccee_bulletins.py` | Retrieves the two bulletins from their Internet Archive copies, hashes them and writes the two files above |
| `DATA_LICENSE.md` | Origin, licence and collection date of each data file |
| `docs/document_log.csv` | Regulatory instruments, CCEE bulletins and STJ decisions reviewed, with URL, archived copy and verification status |
| `docs/source_documents/` | Copies of the official, institutional and judicial documents cited (see `SOURCES_MANIFEST.md`): Laws 10,848/2004 and 13,576/2017, Decree 5,177/2004, ANEEL REN nº 1.080/2023 (DOU pages), CNPE Resolution nº 3/2013, Portaria MME nº 564/2014, the four STJ decisions, EPE report EPE-DEE-RE-056/2023-r0, the three CCEE documents cited and Brazil's 2024 NDC |
| `SOURCES_MANIFEST.md` | For each deposited file: reference in the paper, source URL, archived copy, SHA-256 and legal or licence basis; list of cited documents not deposited and why |
| `scripts/build_monthly_series.py` | Builds the derived files from `data/raw/` |
| `scripts/make_figure1.py` | Draws Fig. 1 of the paper from the derived series |
| `figures/Figure_1.pdf`, `figures/Figure_1.png` | Fig. 1 (vector and 340-dpi raster) |

## Primary sources

- **CCEE Dados Abertos**, dataset BIOMASSA_ACL: https://dadosabertos.ccee.org.br/dataset/biomassa_acl
- **Ministério de Minas e Energia**, Portaria MME nº 564/2014 (firm-energy guarantee of zero-CVU biomass plants)
- **EPE**, report EPE-DEE-RE-056/2023-r0
- **CCEE**, Comunicado 952/23 and the bulletin "Ajustes relativos às ações judiciais do relatório SUM001"
- **STJ**, REsp 1.950.332/RJ (and its Embargos de Declaração) and REsp 1.945.210/RS
- **ANEEL**, Resolução Normativa nº 1.080/2023
- **CNPE**, Resolução nº 3/2013
- **Laws and decrees**: Lei nº 10.848/2004, Decreto nº 5.177/2004, Lei nº 13.576/2017

Full locations, including Internet Archive copies of the non-academic web sources, are in `docs/document_log.csv` and in the manuscript's reference list.

## Versions

- **v1.2.1** (2026-12-07): adds copies of the three CCEE documents cited (notices 432/14 and 952/23, March 2026 SUM001 bulletin) and of Brazil's NDC (November 2024). Data and scripts unchanged.
- **v1.2.0** (2026-12-04): adds copies of Laws 10,848/2004 and 13,576/2017, Decree 5,177/2004, ANEEL REN nº 1.080/2023 (DOU pages 58-59), CNPE Resolution nº 3/2013 and EPE report EPE-DEE-RE-056/2023-r0; adds `SOURCES_MANIFEST.md`, `DATA_LICENSE.md`, and structured extracts of the two CCEE SUM001 bulletins with their extraction script. BIOMASSA_ACL data and scripts unchanged.
- **v1.1.0** (2026-11-30): adds `docs/source_documents/` and archived-copy locators to the document log. Data and scripts unchanged.
- **v1.0.0** (2026-11-18): initial release.

## Reproducing the numbers in the paper

```bash
pip install -r requirements.txt
# 1. download the BIOMASSA_ACL CSV files from the CCEE portal into data/raw/
# 2. build the series (give the download date)
python scripts/build_monthly_series.py --extracted YYYY-MM-DD
# 3. draw Fig. 1
python scripts/make_figure1.py
```

The files in `data/raw/` were downloaded on 17 November 2026 and cover October 2023 to September 2026
(35 monthly records; March 2026 is absent from the CCEE files and is not imputed). CCEE publishes the
series as one aggregate record per month, so no plant-level analysis is possible from this dataset.

The script prints the detected columns. If detection fails, pass them explicitly
(`--month`, `--capacity`, `--guarantee`, `--generation`). It then writes the derived files and reports any
difference between the recomputed values and Table 1.

## Units and caveats

- Installed capacity and physical guarantee are in **MW**; the generation field is in **MWmed** (average MW
  over the reference period), not MWh.
- The dataset covers biomass as classified by CCEE; it has not been confirmed to be restricted to sugarcane bagasse.
- It has not been confirmed whether the guarantee field reports plant totals or the portion allocated to the ACL.
  The guarantee-to-capacity ratio is therefore descriptive only, and is not a capacity factor.
- No interrupted-time-series or causal analysis is performed.
- The systematic coding of the archive of CCEE judicial-actions bulletins has **not** been executed; the document log
  covers only the bounded corpus described in Section 3.2 of the paper.

## Licence

Code: MIT (see `LICENSE`). Derived data and documentation: CC BY 4.0. Raw CCEE data: CC BY 4.0, © CCEE.

Third-party documents in `docs/source_documents/` are redistributed unmodified for verification only, and no rights are claimed over them:

- Laws, decrees, regulatory resolutions, ministerial ordinances and court decisions are official acts, not protected by copyright in Brazil (Law 9,610/1998, art. 8, IV).
- EPE report EPE-DEE-RE-056/2023-r0: © EPE, CC BY 4.0, per the notice on https://www.epe.gov.br/pt ("Todo o conteúdo deste site está publicado sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)").
- CCEE notices and bulletin cited in the paper (from v1.2.1): © CCEE, no explicit reproduction licence; redistributed unmodified only so that the citations can be verified; rights remain with CCEE and the files will be removed on request. The facts used from the two SUM001 bulletins are also deposited as structured data with the extraction code (see `DATA_LICENSE.md`).
- Brazil's NDC (UNFCCC, 2024): official document of the Government of Brazil (Law 9,610/1998, art. 8, IV).

## Citation

See `CITATION.cff`. Archived on Zenodo: version 1.2.0, [10.5281/zenodo.24933289](https://doi.org/10.5281/zenodo.24933289)
(all versions: [10.5281/zenodo.24327806](https://doi.org/10.5281/zenodo.24327806)).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24327806.svg)](https://doi.org/10.5281/zenodo.24327806)
