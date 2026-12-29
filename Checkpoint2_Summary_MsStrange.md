# Ms. Strange's Geospatial Anomaly Quest — Checkpoint 2

## Evidence status: candidate research, not a verified archaeological discovery

This checkpoint documents an exploratory geospatial workflow. The currently committed notebooks do **not** establish the specific coordinates, measurements, or historical interpretation previously attributed to “Anomaly #3.” Treat those claims as unverified until they are reproduced from retained source data and independently checked.

## Coordinate reconciliation

The prior summary listed Anomaly #3 at latitude -4.00, longitude -53.99 and Kuhikugu at latitude -10.43, longitude -53.20. Those values are not independently substantiated by the notebook cells currently committed in this repository.

The committed `coordinate_verification.py` instead plots these separate categories:

- Anomalies: (-54.3484, -4.4429) and (-54.3137, -4.2840), in longitude/latitude order.
- Kuhikugu Site: (-53.5, -10.2), in longitude/latitude order.
- Wind patterns, weather stations, and jaguar sightings: illustrative coordinate sets in the script, with no cited provenance.

These plotted values are not proof of site identity, archaeological significance, or measured proximity. The script is a visualization, not an independent coordinate-verification procedure.

## Notebook limitations

The committed notebooks show exploratory code, including:

- A Sentinel-2 scene identifier and thumbnail request through Google Earth Engine.
- A proposed GEDI/TerraBrasilis spatial join and random sample of candidate intersections.
- AI prompts intended to describe surface features.

The inspected notebook code does not preserve a reproducible, validated result for the claimed Anomaly #3. It also contains legacy OpenAI API usage and placeholder credentials. Do not insert secrets into notebooks or commit generated credentials.

The AI-generated “oral-map” wording previously quoted in this summary has no independently verified source, transcription, translation, or chain of custody. It is excluded as historical evidence.

## Map

![Checkpoint 2 exploratory map](Checkpoint2_FullOverlayMap.png)

The image is retained as an exploratory visualization. Its displayed layers and coordinate provenance still require source-by-source validation before they can support geographic or historical conclusions.

## Files included

- `Ms_Strange_Sentinel_Spell_Checkpoint1 (1).ipynb`
- `ms_strange_geospatial_anomaly_quest (1).ipynb`
- `ms-strange-openai-to-z-challenge.ipynb`
- `coordinate_verification.py`
- `site_distances_km.csv`
- `Checkpoint2_FullOverlayMap.png`

## Next verification requirements

1. Record exact source URLs, dataset versions, acquisition dates, coordinate reference systems, and licenses.
2. Preserve the raw feature IDs and geometries used to select every candidate.
3. Recompute distances with a suitable geodesic or projected-CRS method and document uncertainty.
4. Validate every coordinate against authoritative geographic sources.
5. Separate observed remote-sensing features from model-generated interpretation.
6. Treat any archaeological hypothesis as unconfirmed until supported by qualified, independently reviewed evidence.

*Exploration can generate hypotheses; reproducible evidence must decide which ones survive.*
