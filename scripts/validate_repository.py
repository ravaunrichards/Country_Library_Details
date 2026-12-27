#!/usr/bin/env python3
"""Validate registry records, generated entity dossiers, and required docs."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
errors=[]
def load(rel):
    try: return json.loads((ROOT/rel).read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{rel}: {exc}")
        return None
registry=load("01_GLOBAL_REGISTRIES/iso3166-geographic-area-registry.json")
for rel in ["02_COUNTRIES/COUNTRY_TEMPLATE/country-profile.template.json","01_GLOBAL_REGISTRIES/COUNTRY_REGISTRY_SCHEMA.json","08_MEDIA_AND_3D_ASSETS/ASSET_METADATA_SCHEMA.json"]:
    if load(rel) is None: pass
if registry:
    rows=registry.get("records",[])
    if len(rows)!=registry.get("record_count"): errors.append("registry record_count mismatch")
    for key in ["entity_id","iso_3166_1_alpha2","iso_3166_1_alpha3"]:
        vals=[r.get(key) for r in rows]
        if None in vals or len(vals)!=len(set(vals)): errors.append(f"missing or duplicate {key}")
    dossiers=list((ROOT/"02_COUNTRIES/ENTITIES").glob("*/country.json"))
    if len(dossiers)!=len(rows): errors.append(f"expected {len(rows)} dossiers, found {len(dossiers)}")
    for path in dossiers:
        item=load(str(path.relative_to(ROOT)))
        if item and item.get("coverage",{}).get("overall_status") not in {"starter_record_only", "partially_researched", "verified", "not_applicable", "needs_review"}:
            errors.append(f"{path}: invalid coverage status")
required=["README.md","00_GOVERNANCE/RESEARCH_AND_DATA_STANDARDS.md","00_GOVERNANCE/LICENSING_AND_ATTRIBUTION.md","02_COUNTRIES/COUNTRY_TEMPLATE/COUNTRY_CONTENT_CHECKLIST.md","12_PROJECT_ROADMAP/COVERAGE_TRACKER.md"]
for rel in required:
    if not (ROOT/rel).is_file(): errors.append(f"missing {rel}")
if errors:
    print("\n".join("ERROR: "+e for e in errors)); sys.exit(1)
print(f"PASS: {len(registry['records'])} ISO-coded geographic-area records and all generated dossiers validated.")
print("NOTE: political classification and detailed research remain unverified.")
