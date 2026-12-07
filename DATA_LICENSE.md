# Data licence and provenance

| Material | Origin | Licence | Collected |
|---|---|---|---|
| `data/raw/biomassa_acl_*.csv` | CCEE, Dados Abertos, dataset BIOMASSA_ACL (https://dadosabertos.ccee.org.br/dataset/biomassa_acl), unmodified | CC BY 4.0, © CCEE | 2026-11-17 |
| `data/derived/biomassa_acl_monthly.csv` and other `biomassa_acl`/`table1` files | Derived from the raw files above by `scripts/build_monthly_series.py` | CC BY 4.0 (attribution: CCEE, Dados Abertos; and this repository) | 2026-11-17 |
| `data/derived/ccee_sum001_adjustments.csv` | Factual fields (adjustment name, case numbers, annex, impacted agents) extracted by `scripts/extract_ccee_bulletins.py` from two CCEE bulletins "Ajustes relativos às ações judiciais do relatório SUM001" (June 2014, notice 432/14; March 2026). From v1.2.1 the original CCEE documents are also deposited (see below) | Extracted data: CC BY 4.0, citing CCEE as source. Original documents: © CCEE, not licensed for redistribution | 2026-12-04 (from Internet Archive copies of 2026-11-30) |
| `data/derived/ccee_sources.csv` | Exact reference of each CCEE document cited (notice number, reference month, URL, Internet Archive copy, SHA-256 of the bytes retrieved, retrieval date) | CC BY 4.0 | 2026-12-04 |
| `docs/source_documents/` (official acts and court decisions) | Brazilian official acts | Not protected by copyright (Law 9,610/1998, art. 8, IV) | see `SOURCES_MANIFEST.md` |
| `docs/source_documents/CCEE_*.pdf` (from v1.2.1) | CCEE notices 432/14 and 952/23 (web pages rendered to PDF) and the March 2026 SUM001 bulletin, from Internet Archive captures of 2026-11-30 | © CCEE. No explicit reproduction licence; redistributed unmodified only to allow verification of the citations; rights remain with CCEE; removal on request | 2026-12-07 |
| `docs/source_documents/BR_NDC_2024-11.pdf` (from v1.2.1) | Brazil's NDC submitted to the UNFCCC, unmodified | Official document of the Government of Brazil (Law 9,610/1998, art. 8, IV) | 2026-12-07 |
| `docs/source_documents/EPE_DEE_RE_056_2023-09-04.pdf` | EPE, unmodified | CC BY 4.0, © EPE (site notice at https://www.epe.gov.br/pt) | 2026-12-04 |

Code (`scripts/`) is MIT-licensed (see `LICENSE`). No rights are claimed over third-party documents or data.
