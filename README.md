# Ms. Strange Geospatial Research

This repository contains exploratory geospatial notebooks and a hardened, fail-closed screening workflow.

## Canonical notebook
- `ms_strange_geospatial_screening_hardened.ipynb` — current supported prototype. Requires real, authorized local GEDI and deforestation GeoJSON inputs. No synthetic fallback, no automatic dataset download, no coordinates in the public evidence manifest, and optional Earth Engine/OpenAI calls disabled by default.

## Archived / unverified notebooks
- `Ms_Strange_Sentinel_Spell_Checkpoint1 (1).ipynb`
- `ms-strange-openai-to-z-challenge.ipynb`
- `ms_strange_geospatial_anomaly_quest (1).ipynb`

These contain legacy exploratory code and unverified claims. They are guarded against accidental Run-All execution. Do not treat historical outputs or model-generated descriptions as evidence.

## Data and execution
Set `GEDI_GEOJSON_PATH` and `DEFORESTATION_GEOJSON_PATH` to local inputs. Before running, set `GEDI_SOURCE_URL`, `GEDI_LICENSE`, `DEFORESTATION_SOURCE_URL`, and `DEFORESTATION_LICENSE` only after independently verifying the exact source and permitted use. The notebook records input hashes and these provenance fields; it does not fetch datasets automatically. Earth Engine requires an authorized `EE_PROJECT_ID`; optional OpenAI image description requires `OPENAI_API_KEY`, `RUN_AI_ANALYSIS=1`, and an explicit `OPENAI_MODEL` supported by the account. The coordinate-density script additionally requires `COORDINATE_SOURCE_URL`, `COORDINATE_LICENSE`, and `COORDINATE_AUTHORIZATION_REFERENCE`. That reference is an audit label, not cryptographic proof. No credentials belong in notebooks or Git.

## Interpretation boundary
This project screens land-cover patterns. It does not identify archaeological sites, prove human activity, validate oral history, or recommend excavation. Any cultural-heritage claim requires independent expert review, appropriate community consultation, and authorized ground-truthing. Exact candidate-site coordinates should not be published without a disclosure review.

## License
No repository license was present in the reviewed tree. Until the owner adds a license, treat original project materials as all-rights-reserved. Third-party data and code retain their own licenses. The historical `site_distances_km.csv` was removed from this remediation branch because its provenance and disclosure safety could not be established.
