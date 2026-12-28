# Ms. Strange's Geospatial Screening — Checkpoint 2

## Status: preliminary, unverified research prototype

This checkpoint has been corrected to remove unsupported archaeological claims and exact candidate-site coordinates from the narrative.

### What the earlier draft claimed
The earlier draft described a deforestation anomaly as a potential archaeological dig zone, compared it to a named archaeological site, and included a purported oral-map quotation attributed to GPT. Those claims were not supported by independently verifiable field evidence, source provenance, or a reproducible analysis record.

**The purported quotation is withdrawn.** It must not be cited as an oral-history source or attributed to a community, translator, or historical record. A language model cannot authenticate oral tradition.

### What can currently be stated
- The project is a preliminary geospatial/land-cover screening exercise.
- Spatial overlap, vegetation patterns, LiDAR metrics, and satellite imagery do not establish archaeological remains, settlement, cultural heritage, or human activity.
- The existing distance table and overlay are not independently validated and must not be used for navigation, excavation, or fieldwork planning.
- No field survey, archaeological review, Indigenous/community consultation, or ground-truthing has been documented in this repository.
- No model has been independently evaluated for archaeological detection.

### Current supported workflow
Use `ms_strange_geospatial_screening_hardened.ipynb`. It requires real local inputs, records file hashes, uses metre-based projected geometry for buffers, suppresses exact coordinates in outputs, and disables Earth Engine/OpenAI calls by default. If AI description is explicitly enabled, the actual satellite thumbnail is sent as an image; the prompt permits only descriptive land-cover observations and forbids archaeological conclusions.

### Required before any stronger claim
1. Record the exact dataset version, acquisition date, source URL, hash, license, and permitted use.
2. Validate coordinate reference systems and transformations.
3. Reproduce the analysis with deterministic settings and independent code review.
4. Obtain qualified archaeological and conservation review, plus appropriate Indigenous/community consultation where relevant.
5. Ground-truth any scientific claim through authorized, non-invasive methods.
6. Do not publish precise locations of potentially sensitive heritage sites without authorization and a documented disclosure review.

### Repository evidence
- `site_distances_km.csv`: removed from this remediation branch because its provenance and disclosure safety could not be established. Deletion does not erase the file from earlier Git commits; review branch history before any release.
- `coordinate_verification.py`: now reads an authorized local input and produces only a coarse density plot; no coordinates are hardcoded.
- `Checkpoint2_FullOverlayMap.png`: removed from this remediation branch because its coordinate disclosure and provenance could not be verified.

**Decision:** not an archaeological finding, not a fieldwork recommendation, not a deployable or certified model.
