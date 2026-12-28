"""Coarse local coordinate-density preview.

The operator-supplied authorization reference is an audit label only. This
script does not authenticate the owner, verify a grant, or authorize fieldwork.
It suppresses exact coordinates in outputs and records input provenance.
"""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

INPUT = Path(os.environ.get("COORDINATES_CSV", "data/authorized_coordinates.csv"))
OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "artifacts/geospatial_screening"))
MAX_BYTES = 10_000_000
MAX_ROWS = 5_000
SOURCE_URL = os.environ.get("COORDINATE_SOURCE_URL", "").strip()
LICENSE = os.environ.get("COORDINATE_LICENSE", "").strip()
AUTHORIZATION_REFERENCE = os.environ.get("COORDINATE_AUTHORIZATION_REFERENCE", "").strip()

if not SOURCE_URL or not LICENSE:
    raise PermissionError("Set COORDINATE_SOURCE_URL and COORDINATE_LICENSE after reviewing source terms.")
if not AUTHORIZATION_REFERENCE:
    raise PermissionError("Set COORDINATE_AUTHORIZATION_REFERENCE to the external approval record.")

if not INPUT.is_file():
    raise FileNotFoundError(
        f"Missing {INPUT}. Supply an authorized local CSV with longitude, latitude, "
        "category, and authorization_reference columns."
    )
if INPUT.stat().st_size > MAX_BYTES:
    raise ValueError("Coordinate input exceeds the 10 MB safety limit.")

input_sha256 = hashlib.sha256(INPUT.read_bytes()).hexdigest()
data = pd.read_csv(INPUT)
required = {"longitude", "latitude", "category", "authorization_reference"}
missing = required - set(data.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if data.empty or len(data) > MAX_ROWS:
    raise ValueError(f"Input must contain between 1 and {MAX_ROWS} rows.")
if data[["longitude", "latitude"]].isna().any().any():
    raise ValueError("Coordinates cannot be null.")
if not data["longitude"].between(-180, 180).all():
    raise ValueError("Longitude values are outside WGS84 bounds.")
if not data["latitude"].between(-90, 90).all():
    raise ValueError("Latitude values are outside WGS84 bounds.")
if data["authorization_reference"].astype(str).str.strip().eq("").any():
    raise PermissionError("Every record requires an authorization reference.")
references = data["authorization_reference"].astype(str).str.strip().unique().tolist()
if references != [AUTHORIZATION_REFERENCE]:
    raise PermissionError(
        "Every row's authorization_reference must match the operator-supplied "
        "COORDINATE_AUTHORIZATION_REFERENCE audit label."
    )

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
fig, ax = plt.subplots(figsize=(8, 6))
ax.hexbin(
    data["longitude"],
    data["latitude"],
    gridsize=12,
    mincnt=1,
)
ax.set_title("Authorized data — coarse spatial density only")
ax.set_xlabel("")
ax.set_ylabel("")
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect("auto")
fig.tight_layout()
output = OUTPUT_DIR / "coarse_coordinate_density.png"
fig.savefig(output, dpi=160, bbox_inches="tight")
plt.close(fig)

manifest = {
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "input": {
        "filename": INPUT.name,
        "sha256": input_sha256,
        "source_url": SOURCE_URL,
        "license": LICENSE,
        "records": int(len(data)),
    },
    "authorization_reference_present": True,
    "authorization_cryptographically_verified": False,
    "authorization_reference_value_logged": False,
    "exact_coordinates_printed_or_written_to_manifest": False,
    "output": output.name,
    "interpretation": "coarse density only; no site, archaeological, or fieldwork inference",
}
manifest_path = OUTPUT_DIR / "coordinate_density_manifest.json"
manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

print({
    "records": int(len(data)),
    "categories": int(data["category"].nunique()),
    "input_sha256": input_sha256,
    "output": str(output),
    "manifest": str(manifest_path),
    "authorization_reference_present": True,
    "authorization_cryptographically_verified": False,
    "exact_coordinates_printed": False,
    "interpretation": manifest["interpretation"],
})
