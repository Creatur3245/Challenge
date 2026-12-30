# OpenAI to Z remediation status

Audit date: 2026-12-29
Repository: `Creatur3245/Challenge`
Base branch: `main`
Remediation branch: `audit/openai-to-z-remediation-2026-12-29`

## Scope and evidence

This remediation changes three existing notebooks. It does not claim that every repository, external dataset, Kaggle kernel, or historical branch has been audited. The official OpenAI to Z rules state that the sponsor supplies no competition dataset; all external assets therefore require their own source registry, license/access review, checksum, CRS, acquisition date, and provenance record.

## Changes made on this branch

### 1. `ms_strange_geospatial_anomaly_quest (1).ipynb`

- Replaced legacy `openai.ChatCompletion.create` / module-global API key use with `OpenAI` client and `client.responses.create`.
- Set explicit requested model ID to `gpt-4.1`; records requested and returned model names.
- Removed the false implication that the model visually inspected remote sensing data when only coordinates and metadata were supplied.
- Added environment/Kaggle Secrets key retrieval; no embedded API key.
- Added deterministic `DataFrame.sample(random_state=seed)`.
- Added source CRS checks and CRS alignment before spatial join.
- Replaced fixed degree offsets with a 100-metre buffer in a locally selected UTM CRS.
- Added stable candidate IDs, source-row linkage, CRS metadata, seed, and explicit screening-only interpretation status.
- Fails closed when required sources are empty, CRS is missing, no intersection exists, or fewer than five candidates are available.

### 2. `Ms_Strange_Sentinel_Spell_Checkpoint1 (1).ipynb`

- Replaced incorrect model alias `gpt-4-0125-preview` with `gpt-4.1`.
- Replaced legacy SDK invocation with the current OpenAI client and Responses API.
- Removed placeholder API key; uses Kaggle Secrets or environment variable.
- Passes the actual Earth Engine RGB thumbnail to the model as image input rather than asking it to infer visual characteristics from a scene ID alone.
- Verifies that the Earth Engine asset is accessible before analysis.
- Logs model ID, scene ID, date, location description, and UTC run timestamp.
- Adds explicit limitations: observed patterns are not archaeological confirmation.

### 3. `ms-strange-openai-to-z-challenge.ipynb`

- Reclassified the notebook-generation Python snippet that was embedded in Markdown as a historical, non-executable note.
- Removed unsupported checkpoint completion claims that had no saved execution evidence.
- Points readers to the corrected geospatial notebook and records the correct GPT-4.1 model identifier.

## Data and schema contract to use

The competition does not provide an official train/test schema. The project must maintain a versioned external-source registry. At minimum:

| Field | Type | Meaning |
|---|---|---|
| `source_id` | string | Stable source registry key |
| `dataset_id` | string | Provider-native dataset/tile/scene identifier |
| `asset_id` | string | Unique downloaded asset identifier |
| `source_url` | URI | Exact source URL |
| `license` | string | Verified license/terms |
| `accessed_at_utc` | datetime | Retrieval timestamp |
| `sha256` | hex string | Asset integrity hash |
| `crs` | string | Declared coordinate reference system |
| `acquisition_date` | date/datetime | Observation date, where applicable |
| `feature_id` | string | Stable derived-feature key |
| `candidate_id` | string | Stable candidate key |
| `geometry` | geometry | Spatial feature geometry |
| `area_m2` | float64 | Area calculated in a metric CRS |
| `evidence_type` | category | LiDAR, satellite, terrain, historical, etc. |
| `alternative_explanation` | string | Plausible non-archaeological explanation |
| `verification_status` | enum | NOT_ASSESSED / SCREENING / CORROBORATED / EXPERT_REVIEWED / REJECTED |

Do not mix Orbitrap/MS/MS spectra fields or `ingest_lib` into this geospatial schema. Those belong to the separate CASMI molecular-identification project.

## Required tests before certification

- [ ] JSON parse and notebook schema validation for all notebooks in the repository.
- [ ] Syntax validation of every executable code cell, accounting for IPython magics.
- [ ] Clean Kaggle kernel execution of all three notebooks.
- [ ] Verify GEDI and TerraBrasilis endpoints return non-empty, valid layers.
- [ ] Verify both spatial layers have declared CRS and that joins occur after alignment.
- [ ] Verify metric buffers measure 100 metres and transform back to EPSG:4326 correctly.
- [ ] Run candidate generation twice with the same inputs and seed; compare candidate IDs and geometries.
- [ ] Verify at least five candidates; if source coverage cannot support five, report failure rather than fabricate candidates.
- [ ] Verify Kaggle Secrets and OpenAI API integration without exposing credentials.
- [ ] Verify Sentinel thumbnail URL is accepted by the model request and that the response records the actual model.
- [ ] Confirm outputs distinguish observations, hypotheses, and archaeological verification.
- [ ] Save source manifest, checksums, run logs, model request metadata, and output hashes.

## Status vocabulary

- `STATIC_CHECKED`: notebook JSON and static source checks passed.
- `EXECUTED`: clean-kernel run completed.
- `TESTED`: required assertions passed.
- `REPRODUCED`: independent rerun matched within declared tolerances.
- `VERIFIED`: all evidence and acceptance requirements reviewed.
- `ACCEPTED`: competition/project-specific acceptance criteria passed.

Current branch status: source edits committed; runtime execution and certification remain pending.
