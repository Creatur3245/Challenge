# Notebook reproducibility, provenance, and platform policy

## Scope

This policy applies to the notebooks in this repository. A notebook is not certified merely because its JSON parses or a single cell executes. Separate evidence is required for syntax, dependency resolution, deterministic logic, data provenance, and platform-specific integrations.

## Runtime targets

### Local Jupyter

- Expected: Python kernel, local data paths, explicit credentials.
- Evidence: clean-kernel execution, dependency inventory, output manifest.

### Google Colab

- Expected: optional `google.colab.userdata`; Drive only when mounted explicitly.
- Evidence: fresh runtime execution and project/auth configuration.

### Kaggle Notebooks

- Expected: attached/versioned data sources, `/kaggle/input` read-only, `/kaggle/working` outputs.
- Evidence: Save & Run All version, attached input identifiers, internet/accelerator settings, and competition-rule review.

### GitHub Actions

- Expected: deterministic offline tests and syntax/dependency checks.
- Evidence: complete matrix logs and artifacts at exact PR head.

### Earth Engine

- Expected: authenticated Cloud project and authorized asset access.
- Evidence: project ID (not credentials), dataset asset metadata, request timestamp, and terms.

Kaggle's notebook documentation describes versioned runs, attached data sources, competition-rule acceptance, runtime settings, and /kaggle/working outputs: [https://www.kaggle.com/docs/notebooks](https://www.kaggle.com/docs/notebooks). A Kaggle workflow must not assume general internet access or interactive browser authentication. Google Colab userdata and Google Drive are optional integrations, not universal dependencies.

## Dependencies

The broad compatibility ranges are in requirements-notebooks.txt. For any published result, record exact resolved versions (for example python -m pip freeze) and the platform image/runtime version. A range file is not a lockfile and does not by itself prove reproducibility.

## Data provenance and licensing

Each external dataset must have a source URL, dataset/product identifier, version or acquisition date, retrieval date, CRS, attribution requirement, license/terms URL, and checksum where practical. A source's availability does not imply that it is public domain or licensed for redistribution.

The GEDI sample file and NASA GEDI product documentation are separate references:

- [https://github.com/opengeos/NASA-GEDI](https://github.com/opengeos/NASA-GEDI)
- [https://lpdaac.usgs.gov/products/gedi02_av002/](https://lpdaac.usgs.gov/products/gedi02_av002/)

TerraBrasilis portal and WFS are distinct endpoints:

- [http://terrabrasilis.dpi.inpe.br/en/](http://terrabrasilis.dpi.inpe.br/en/)
- [https://geoserver-terra.apps.mma.gov.br/geoserver/ows](https://geoserver-terra.apps.mma.gov.br/geoserver/ows)

The repository currently has no root LICENSE file. Notebook-local license statements such as "CC BY 4.0" are not treated as a repository-wide grant. Do not add a root license or relicense third-party material until ownership and permissions are established. Dataset/API terms remain separate from code licensing.

## Scientific integrity

- Distinguish observations, computed features, model-generated text, hypotheses, and verified findings.
- A spatial join, geometric intersection, random candidate sample, or LLM description is not an archaeological discovery.
- Record CRS and perform distance/area operations in an appropriate projected CRS; convert to WGS84 only for geographic export.
- Use explicit seeds and deterministic sorting before sampling.
- Preserve original source identifiers and transformations.
- State missingness, sampling limitations, uncertainty, and known failure modes.
- Do not publish sensitive cultural heritage coordinates without appropriate authorization.

## Credentials and network access

- No API keys, cookies, tokens, or private keys in notebook cells or outputs.
- Use Kaggle Secrets, Colab userdata, or environment variables. Do not print secret values.
- Network calls must be opt-in, use explicit timeouts, check HTTP status, and record the fetched source/version.
- Core geospatial screening should be runnable from local files without an API key.
- External model calls are optional and cannot substitute for scientific validation.

## CI certification gates

1. Validate notebook schema with nbformat.
2. Compile ordinary Python code cells; cells containing IPython magics require separate runtime validation.
3. Reject deprecated SDK interfaces and credential placeholders.
4. Resolve dependencies on each declared Python/OS combination.
5. Run offline unit/regression tests.
6. Execute notebooks from a clean kernel with declared inputs where feasible.
7. Record Kaggle, Colab, Earth Engine, and competition-specific checks separately. A generic GitHub Actions run does not certify those hosted platforms.
8. Preserve logs, dependency reports, notebook execution output, and the exact commit SHA.

A partial matrix, skipped platform, missing artifact, unavailable log, or stale-head result is not a pass.

## References

- Kaggle Notebooks: [https://www.kaggle.com/docs/notebooks](https://www.kaggle.com/docs/notebooks)
- Google Colab FAQ: [https://research.google.com/colaboratory/faq.html](https://research.google.com/colaboratory/faq.html)
- Jupyter Notebook documentation: [https://docs.jupyter.org/](https://docs.jupyter.org/)
- nbformat: [https://nbformat.readthedocs.io/](https://nbformat.readthedocs.io/)
- Earth Engine Python API: [https://developers.google.com/earth-engine/guides/python_install](https://developers.google.com/earth-engine/guides/python_install)
- Earth Engine authentication: [https://developers.google.com/earth-engine/guides/auth](https://developers.google.com/earth-engine/guides/auth)
- OpenAI Python SDK: [https://developers.openai.com/api/reference/python](https://developers.openai.com/api/reference/python)
- OpenAI Responses API: [https://developers.openai.com/api/reference/python/resources/responses/methods/create](https://developers.openai.com/api/reference/python/resources/responses/methods/create)
- Shapely: [https://shapely.readthedocs.io/](https://shapely.readthedocs.io/)
- GeoPandas: [https://geopandas.org/en/stable/](https://geopandas.org/en/stable/)

## OpenAI to Z Challenge — competition-specific rules

Competition rules: [https://www.kaggle.com/competitions/openai-to-z-challenge/rules](https://www.kaggle.com/competitions/openai-to-z-challenge/rules) (checked 2026-12-27).

The rules page states that the challenge is intended to use OpenAI o3/o4-mini and GPT-4.1 models to help identify possibly hidden archaeological sites. It also states:

- No competition data is provided by the sponsor for this challenge.
- External data may be used when it is publicly available and equally accessible to all participants at no cost, or otherwise meets the rules' reasonableness criteria.
- Publicly shared competition code must be shared on the Kaggle competition discussion forum or notebooks associated with that competition.
- Publicly shared competition code must be licensed under an OSI-approved license that does not limit commercial use.
- The winning submission and source code used to generate it must be licensed under CC0, subject to the specific rules and third-party license exceptions.
- Submissions must not contain security vulnerabilities, hard-coded credentials, plaintext passwords, or prohibited personally identifiable information.

**Practical consequence:** the prior notebook's local "CC BY 4.0" statement is not treated as satisfying the competition's OSI-approved-code-license requirement. This repository has no root LICENSE file, so no license is implied or granted by the notebook. Do not publish competition code as a public Kaggle competition contribution until the owner has selected an OSI-approved license and verified rights in all included third-party code. Dataset/API licenses remain independent.

The competition page must be rechecked before any submission or public sharing. These notes do not establish that a particular API/model usage, external dataset, paid service, or model endpoint is eligible; confirm the exact competition rules, model availability, and cost/access reasonableness for the intended use.
