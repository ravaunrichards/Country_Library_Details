#!/usr/bin/env python3
"""Generate non-destructive starter dossiers and standard research subfolders."""
import json, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "01_GLOBAL_REGISTRIES/iso3166-geographic-area-registry.json"
OUT = ROOT / "02_COUNTRIES/ENTITIES"

SECTIONS = {
 "01_PROFILE": "Official names, codes, capital, government, administrative structure, currency, time zone and key facts.",
 "02_NATIONAL_IDENTITY": "Flag, coat of arms, national anthem, pledge where officially documented, motto, national days and emblems.",
 "03_HISTORY": "Indigenous history, archaeology, historical periods, colonial history, independence, major events and archival references.",
 "04_GEOGRAPHY": "Location, boundaries, landforms, mountains, valleys, deserts, caves, geology, climate and natural hazards.",
 "05_MAPS_AND_GEOSPATIAL": "Political and administrative maps, parish/province boundaries, roads, rivers, lakes, coastlines, elevation, land cover and GIS metadata.",
 "06_POPULATION_AND_SOCIETY": "Census, population estimates, age groups, households, migration, urban/rural distribution and social indicators.",
 "07_ETHNICITIES_AND_COMMUNITIES": "Ethnic and cultural communities, Indigenous peoples, diaspora and community histories with source-specific terminology.",
 "08_LANGUAGES_AND_SCRIPTS": "Official languages, spoken languages, dialects, sign languages, scripts and language vitality.",
 "09_RELIGIONS_AND_BELIEFS": "Religions, denominations, Indigenous belief traditions, non-religion and historical context; avoid assumptions about individuals.",
 "10_FOOD_AND_CUISINE": "National/regional dishes, ingredients, foodways, beverages, food safety, culinary history and local variation.",
 "11_CLOTHING_ARTS_AND_CULTURE": "Traditional and contemporary dress, music, dance, visual arts, crafts, festivals, sport and cultural heritage.",
 "12_ANIMALS_AND_BIODIVERSITY": "Native, endemic, introduced and invasive species, habitats, conservation status and ecological datasets.",
 "13_PLANTS_TREES_AND_HERBS": "Native and endemic flora, trees, crops, medicinal/ethnobotanical plants, toxicity and conservation evidence.",
 "14_AGRICULTURE_AND_FOOD_SYSTEMS": "Farms, crops, livestock, fisheries, forestry, food production, irrigation and agricultural employment.",
 "15_HOUSING_AND_ARCHITECTURE": "Housing types, settlements, vernacular architecture, heritage buildings and urban/rural built form.",
 "16_TRANSPORT_AND_INFRASTRUCTURE": "Roads, bridges, rail, airports, seaports, public transit, utilities and telecommunications using public non-sensitive data.",
 "17_PUBLIC_SERVICES_AND_INSTITUTIONS": "Schools, universities, hospitals, clinics, pharmacies, police, fire, emergency services and government institutions; no sensitive operational data.",
 "18_ECONOMY_BUSINESSES_AND_WORK": "Industries, shops, markets, gas stations, tourism, occupations, labor force, employed, unemployed and self-employed populations.",
 "19_LANDMARKS_AND_HERITAGE": "Natural and cultural landmarks, protected areas, UNESCO sites, museums, parks and tourism references.",
 "20_2D_3D_MEDIA_AND_ASSETS": "Licensed documentary photos, maps, satellite layers, 3D terrain/buildings/models, videos, audio, attribution and provenance.",
 "21_SOURCES_AND_VALIDATION": "Source register, citations, review notes, licensing, data-quality checks, update history and outstanding coverage."
}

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
    profile_path = folder / "country.json"
    if not profile_path.exists():
        profile = {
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
        profile_path.write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme_path = folder / "README.md"
    if not readme_path.exists():
        readme_path.write_text(
            f"# {item['canonical_name']}\n\nStarter entity record: `{item['entity_id']}`.\n\n"
            f"- ISO alpha-2: `{item['iso_3166_1_alpha2']}`\n- ISO alpha-3: `{item['iso_3166_1_alpha3']}`\n"
            f"- ISO numeric: `{item['iso_3166_1_numeric']}`\n- Regional label: {item.get('region') or 'not supplied'}\n"
            "- Research status: **starter record only; not verified or complete**\n\n"
            "Each numbered subfolder is a research domain. Populate it with source-backed records and preserve license/provenance metadata. "
            "ISO inclusion does not imply sovereignty or UN membership.\n", encoding="utf-8")
    for section, description in SECTIONS.items():
        section_dir = folder / section
        section_dir.mkdir(exist_ok=True)
        section_readme = section_dir / "README.md"
        if not section_readme.exists():
            section_readme.write_text(
                f"# {item['canonical_name']} — {section.replace('_', ' ').title()}\n\n"
                f"**Scope:** {description}\n\n**Status:** not_started.\n\n"
                "Add only researched, attributable information. Record source URLs, publisher, publication/reference date, access date, license where applicable, confidence and review status. "
                "Do not invent missing facts. Distinguish official, historical, regional, contested and community-specific information.\n",
                encoding="utf-8")
print(f"Generated or checked {len(records)} geographic-area dossiers with {len(SECTIONS)} research subfolders each.")
