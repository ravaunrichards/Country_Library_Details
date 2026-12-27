#!/usr/bin/env python3
"""Generate transparent starter records for every ISO-coded geographic area."""
import json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "01_GLOBAL_REGISTRIES/iso3166-geographic-area-registry.json"
OUT = ROOT / "02_COUNTRIES/ENTITIES"

def slugify(value):
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "unnamed"

data = json.loads(REGISTRY.read_text(encoding="utf-8"))
records = data["records"]
used = set()
for item in records:
    slug = slugify(item["canonical_name"])
    if slug in used:
        slug += "-" + item["iso_3166_1_alpha3"].lower()
    used.add(slug)
    folder = OUT / slug
    folder.mkdir(parents=True, exist_ok=True)
    # Preserve manually researched records and notes; generation is additive only.\n    if (folder / "country.json").exists():\n        continue\n    profile = {
        "schema_version": "1.0.0",
        "entity_id": item["entity_id"],
        "slug": slug,
        "names": {"official": None, "common": item["canonical_name"], "local": [], "aliases": []},
        "classification": {
            "entity_type": item["entity_type"],
            "political_status": item["political_status"],
            "note": "ISO 3166 inclusion does not establish sovereign-state status or UN membership."
        },
        "codes": {
            "iso_3166_1_alpha2": item["iso_3166_1_alpha2"],
            "iso_3166_1_alpha3": item["iso_3166_1_alpha3"],
            "iso_3166_1_numeric": item["iso_3166_1_numeric"]
        },
        "region": {"continent_or_region": item.get("region"), "sub_region": item.get("sub_region"), "capital": None},
        "national_identity": {
            "flag": {"status": "not_started", "source_ids": []},
            "anthem": {"status": "not_started", "source_ids": []},
            "pledge": {"status": "not_found", "note": "Only record if an authoritative source confirms one.", "source_ids": []}
        },
        "sections": {},
        "sources": [{"source_id": "src:iso3166-regional-codes-mirror", "url": "https://github.com/lukes/ISO-3166-Countries-with-Regional-Codes", "role": "seed identifiers and regional labels; third-party mirror"}],
        "coverage": {"overall_status": "starter_record_only", "last_reviewed": None, "review_notes": ["Not a completed country dossier. Political classification and all substantive sections require source-backed research."]},
        "record_metadata": {"created": "2026-12-27", "updated": "2026-12-27"}
    }
    (folder / "country.json").write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = f"""# {item['canonical_name']}

Starter entity record: `{item['entity_id']}`.

- ISO alpha-2: `{item['iso_3166_1_alpha2']}`
- ISO alpha-3: `{item['iso_3166_1_alpha3']}`
- ISO numeric: `{item['iso_3166_1_numeric']}`
- Regional label from seed dataset: {item.get('region') or 'not supplied'}
- Research status: **starter record only; not verified or complete**

Use the shared template and checklist in `../../COUNTRY_TEMPLATE/`. Research official identity, history, geography, population, communities, languages, religions, food, agriculture, biodiversity, infrastructure, economy, public services, heritage, maps and licensed 2D/3D references. Cite each claim. Do not infer sovereignty or UN membership from ISO inclusion.
"""
    (folder / "README.md").write_text(readme, encoding="utf-8")
print(f"Generated {len(records)} transparent starter entity directories.")
