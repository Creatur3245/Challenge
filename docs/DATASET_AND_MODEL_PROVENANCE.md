# Geospatial dataset and model provenance register

## Dataset inputs

The maintained notebook requires two operator-supplied local GeoJSON files:

| Logical dataset | Default path | Required provenance | Current evidence |
|---|---|---|---|
| GEDI sample | `data/gedi_sample.geojson` | Exact source URL, version/acquisition, SHA-256, license and permitted use | Not present in repository; not verified |
| Deforestation polygons | `data/deforestation_2022.geojson` | Exact source URL, version/acquisition, SHA-256, license and permitted use | Not present in repository; not verified |

Historical candidate endpoints in archived notebook code are not proof of dataset provenance or licensing:
- GEDI sample: `https://github.com/opengeos/NASA-GEDI/raw/main/data/gedi_sample.geojson`
- TerraBrasilis WFS: `https://geoserver-terra.apps.mma.gov.br/geoserver/terrabrasilis/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=terrabrasilis:legal_amazon_deforestation_2022&outputFormat=application/json`

The hardened notebook does not download these endpoints. The operator must independently verify the exact dataset version, license, attribution and terms before setting the source metadata environment variables.

## Model and AI use

- No trained geospatial/archaeological model is present or evaluated in this repository.
- Optional OpenAI image description is disabled by default and requires an explicit API model name, `OPENAI_API_KEY`, and `RUN_AI_ANALYSIS=1`.
- The model prompt is limited to visible land-cover/vegetation observations and forbids archaeological, cultural-heritage or human-activity conclusions.
- AI output is descriptive only and requires independent human review. It is not ground truth, a model score, or a competition submission.

## Coordinate handling and authorization

- `coordinate_verification.py` generates a coarse density plot from a local CSV and records a source/license/hash manifest.
- `COORDINATE_AUTHORIZATION_REFERENCE` is an operator-supplied audit reference, not cryptographic proof. The script explicitly reports `authorization_cryptographically_verified=false`.
- Exact coordinates are not written to the output manifest. The output image is coarse, but must still undergo disclosure review.
- The prior `site_distances_km.csv` was deleted from this remediation branch. Its distances could support triangulation and its provenance was not established. Git history still retains prior blobs; do not merge/release until the owner decides whether history rewriting is required.

## Submission and release

This repository is a preliminary research prototype. It has no verified Kaggle competition ID, official submission schema, or accepted submission record. Do not submit or publish as an archaeological finding. No fieldwork or excavation authorization is conveyed by this code.
