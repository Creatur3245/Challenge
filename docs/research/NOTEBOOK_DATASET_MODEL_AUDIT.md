# Geospatial notebook, dataset, and model audit

**Audited source:** PR #7 head `6a5940d1cc2275aeeb4e7641bcc4e546a58f18b8`  
**Disposition:** one hardened research-only screening notebook is present; legacy anomaly notebooks are disabled. No source datasets or trained models are committed.

| Artifact | Status | Boundary |
|---|---|---|
| `ms_strange_geospatial_screening_hardened.ipynb` | RESEARCH PROTOTYPE / NOT EXECUTED | Requires actual GEDI and deforestation GeoJSON inputs, declared source URLs/licenses, and validated CRS. Uses EPSG:6933 metric buffering and aggregate-only screening. |
| `ms_strange_geospatial_anomaly_quest (1).ipynb` | ARCHIVED / DO NOT EXECUTE | Legacy claims, model calls, and precise-site references are disabled or withdrawn. |
| `Ms_Strange_Sentinel_Spell_Checkpoint1 (1).ipynb` | LEGACY / REVIEW REQUIRED | Historical checkpoint; not assumed to be an active validated pipeline. |
| `ms-strange-openai-to-z-challenge.ipynb` | LEGACY / REVIEW REQUIRED | Historical challenge notebook; no current execution certification is implied. |
| GEDI/deforestation source data | NOT PRESENT | Must be supplied with exact source, version/date, license, CRS, and SHA-256. |
| Trained ML model | NOT PRESENT | Hardened notebook performs spatial screening; it does not train a predictive model. |

## Safety and reproducibility gates

- The hardened notebook fails closed when inputs, CRS, source URLs, or license declarations are missing.
- Buffering is performed in EPSG:6933 metres, not by adding decimal degrees.
- Earth Engine and AI description are disabled by default and require explicit configuration.
- AI output is descriptive only; it is not archaeological evidence or a scientific finding.
- Keep precise coordinates and raw geometries out of public summaries.
- Capture input hashes, runtime/library versions, exact Git SHA, output hashes, and logs before claiming a reproducible run.
- Validate source-data license and intended use independently; do not infer a license from a URL.

This is a source review only. It does not certify data provenance, field findings, model quality, or external integration.
