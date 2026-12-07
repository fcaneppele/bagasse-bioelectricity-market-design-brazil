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
| `data/derived/ccee_sum001_adjustments.csv` | Adjustments listed in the two CCEE SUM001 bulletins cited (June 2014: 12; March 2026: 5 + 5), extracted as factual fields; copies of the bulletins themselves are in `docs/source_documents/` (from v1.2.1) |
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

Original locations, access dates and the copy of each document in this repository are listed in the next section.

## Sources cited in the paper: original locations and copies

The paper cites each regulatory, institutional and judicial document by its copy in this repository (Zenodo, https://doi.org/10.5281/zenodo.24327806), because several of the original websites are unstable or restrict access from outside Brazil. The original location of each document, and the date on which it was last accessed, are listed below. Hashes and the legal or licence basis for each copy are in `SOURCES_MANIFEST.md`.

| Reference in the paper | Document | Original location | Last accessed | Copy in this repository |
|---|---|---|---|---|
| ANEEL, 2023 | ANEEL Normative Resolution nº 1.080/2023 (DOU 19/12/2023, S1, pp. 58–59) | https://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=19/12/2023&jornal=515&pagina=58 | 7 December 2026 | `docs/source_documents/ANEEL_REN_1080_2023_DOU_2023-12-19.pdf` |
| Brazil, 2004a | Law nº 10.848/2004 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.848.htm | 7 December 2026 | `docs/source_documents/BR_Lei_10848_2004-03-15.pdf` |
| Brazil, 2004b | Decree nº 5.177/2004 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/decreto/d5177.htm | 7 December 2026 | `docs/source_documents/BR_Decreto_5177_2004-08-12.pdf` |
| Brazil, 2017 | Law nº 13.576/2017 (RenovaBio) | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13576.htm | 7 December 2026 | `docs/source_documents/BR_Lei_13576_2017-12-26.pdf` |
| Brazil, 2024 | Brazil's NDC (UNFCCC, November 2024) | https://unfccc.int/sites/default/files/2024-11/Brazil_Second%20Nationally%20Determined%20Contribution%20%28NDC%29_November2024.pdf | 30 November 2026 | `docs/source_documents/BR_NDC_2024-11.pdf` |
| CCEE, 2014 | CCEE Notice 432/14, SUM001 June 2014 | https://www.ccee.org.br/pt/web/guest/-/co-ajustes-relativos-as-acoes-judiciais-do-relatorio-sum001-sumario-jun-14 | 30 November 2026 | `docs/source_documents/CCEE_CO_432-14_SUM001_2014-07-29.pdf` |
| CCEE, 2023 | CCEE Notice 952/23 | https://www.ccee.org.br/web/guest/-/co-reformulacao-do-mecanismo-de-alocacao-de-energia-do-acl-para-o-acr | 30 November 2026 | `docs/source_documents/CCEE_CO_952-23_2023-12-11.pdf` |
| CCEE, 2026 | CCEE SUM001 bulletin, March 2026 | https://www.ccee.org.br/documents/80415/31124691/CO%20-%20Ajustes%20relativos%20%C3%A0s%20a%C3%A7%C3%B5es%20judiciais%20do%20relat%C3%B3rio%20SUM001%20-%20Mar%C3%A7o-2026.pdf/925c93d7-e74b-fcd6-f86a-88b784be405e | 30 November 2026 | `docs/source_documents/CCEE_SUM001_2026-03.pdf` |
| CCEE, n.d. | CCEE Dados Abertos, dataset BIOMASSA_ACL | https://dadosabertos.ccee.org.br/dataset/biomassa_acl | 30 November 2026 (files downloaded 17 November 2026) | `data/raw/` |
| CNPE, 2013 | CNPE Resolution nº 3/2013, Ministry of Mines and Energy text | https://www.gov.br/mme/pt-br/arquivos/resoluxo-cnpe-nx-3-2013-nr.pdf | 7 December 2026 | `docs/source_documents/CNPE_Resolucao_3_2013-03-06.pdf` |
| CNPE, 2013 | CNPE Resolution nº 3/2013, Diário Oficial da União 08/03/2013, Section 1, pp. 3–4 | https://pesquisa.in.gov.br/imprensa/jsp/visualiza/index.jsp?data=08/03/2013&jornal=1&pagina=3 (p. 4: same address with pagina=4) | 7 December 2026 | `docs/source_documents/CNPE_Resolucao_3_2013_DOU_2013-03-08.pdf` |
| EPE, 2023 | EPE report EPE-DEE-RE-056/2023-r0 | https://www.epe.gov.br/sites-pt/publicacoes-dados-abertos/publicacoes/PublicacoesArquivos/publicacao-523/topico-547/EPE_DEE_RE_056_2023_r0.pdf | 7 December 2026 | `docs/source_documents/EPE_DEE_RE_056_2023-09-04.pdf` |
| MME, 2014 | Portaria MME nº 564/2014 | https://www.gov.br/mme/pt-br/assuntos/secretarias/sntep/dpe/garantia-fisica-1/portarias/prt2014564mme.pdf | 7 December 2026 | `docs/source_documents/MME_Portaria_564_2014.pdf` |
| STJ, 2023 | STJ, REsp 1.950.332/RJ | https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?num_registro=202102280420&dt_publicacao=02/10/2023 | 7 December 2026 | `docs/source_documents/STJ_REsp_1950332_RJ_2023-10-02.pdf` |
| STJ, 2025a | STJ, EDcl no REsp 1.950.332/RJ | https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?num_registro=202102280420&dt_publicacao=01/04/2025 | 7 December 2026 | `docs/source_documents/STJ_EDcl_REsp_1950332_RJ_2025-04-01.pdf` |
| STJ, 2025b | STJ, EDcl nos EDcl no REsp 1.950.332/RJ | https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?num_registro=202102280420&dt_publicacao=25/06/2025 | 7 December 2026 | `docs/source_documents/STJ_EDcl_EDcl_REsp_1950332_RJ_2025-06-25.pdf` |
| STJ, 2025c | STJ, REsp 1.945.210/RS | https://scon.stj.jus.br/SCON/GetInteiroTeorDoAcordao?num_registro=202101918121&dt_publicacao=09/09/2025 | 7 December 2026 | `docs/source_documents/STJ_REsp_1945210_RS_2025-09-09.pdf` |

## Versions

- **v1.2.3** (2026-12-07): replaces the CNPE Resolution nº 3/2013 Diário Oficial copy with the official DOU pages 3–4 (the previous copy's crop box displayed a different act on the same page); corrects README statements on the CCEE copies and the CNPE locations; `ccee_sources.csv` records that the CCEE documents are deposited; document log period of BIOMASSA_ACL corrected. Data and figures unchanged.
- **v1.2.2** (2026-12-07): README lists the original location and last-access date of every document cited, which the paper now cites by its copy in this repository. No change to data, scripts or deposited files.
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

See `CITATION.cff`. Archived on Zenodo; all versions: [10.5281/zenodo.24327806](https://doi.org/10.5281/zenodo.24327806)
(the concept DOI always resolves to the latest version; each version's own DOI is shown on its Zenodo page).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24327806.svg)](https://doi.org/10.5281/zenodo.24327806)
