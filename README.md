# Country Library Details

A source-attributed, structured global country reference repository covering sovereign states, dependent territories, geography, national identity, people, cultures, history, environment, infrastructure, economy, and visual references.

## Mission

Build a continuously maintained reference library for every country and territory. Records must be evidence-based, dated, attributable, culturally respectful, and explicit about uncertainty and coverage gaps. This repository is a structured index and data project—not a claim that every fact or image in the world has already been collected.

## Repository map

- `00_GOVERNANCE/` — scope, methodology, naming, licensing, editorial and safety rules.
- `01_GLOBAL_REGISTRIES/` — country, territory, continent, language, currency and category registries.
- `02_COUNTRIES/` — country-by-country records, each following the standard country template.
- `03_CROSS_COUNTRY_CATALOGS/` — shared indexes for flags, anthems, food, languages, cultures, religions, species, landmarks and infrastructure.
- `04_GEOGRAPHY_AND_MAPS/` — administrative boundaries, physical geography, hydrography, roads and geospatial metadata.
- `05_PEOPLE_AND_CULTURE/` — demographic, cultural, linguistic, historical and religious references.
- `06_NATURE_AND_BIODIVERSITY/` — animals, plants, fungi, ecosystems and conservation.
- `07_SOCIETY_AND_INFRASTRUCTURE/` — homes, transport, public services, commerce, education, healthcare and employment.
- `08_MEDIA_AND_3D_ASSETS/` — 2D/3D asset catalogs, provenance, licenses and attribution.
- `09_SPACE_REFERENCE/` — solar system, planets, moons, stars, galaxies and missions.
- `10_DATA_SCHEMAS_AND_VALIDATION/` — JSON schemas, controlled vocabularies and validation.
- `11_SOURCE_CATALOG/` — approved source register and collection notes.
- `12_PROJECT_ROADMAP/` — coverage tracker, backlog and release notes.

## Coverage model

Start with the 193 UN Member States and the two UN Observer States as a clearly labeled 195-entry baseline. Maintain dependent territories, special administrative regions, disputed territories, and other geographic entities in separate, explicitly classified registries. Do not silently equate political recognition, sovereignty, and geographic presence.

## Data rules

1. Every factual record should include source URLs, access date, publication/update date when available, and confidence/verification status.
2. Distinguish official national symbols from unofficial, historical, regional, and community symbols.
3. Record an anthem's title, official status, adoption details, language and authoritative source; do not redistribute copyrighted recordings or lyrics without permission.
4. A national pledge is recorded only when an authoritative source establishes one. Use `not_applicable`, `not_found`, or `needs_verification` rather than inventing one.
5. Ethnicity, race, religion, and identity are context-dependent social classifications. Never infer an individual's identity or present groups as biologically homogeneous.
6. Do not publish personal or sensitive identifying information about private individuals.
7. Geospatial and imagery records must retain provider, attribution, license, resolution, capture date, coverage, and permitted-use notes. Google Earth/Maps content is not presumed reusable; follow Google's terms and applicable licensing.
8. 3D assets must record format, scale/units, coordinate reference system where relevant, source, license, and whether they are scanned, authored, procedural, or AI-generated.
9. Never use generated imagery as documentary evidence. Label it clearly as illustrative.
10. Track missing data openly. Completeness means reviewed against the defined checklist, not that all knowledge on Earth has been captured.

## Getting started

See `00_GOVERNANCE/RESEARCH_AND_DATA_STANDARDS.md`, `02_COUNTRIES/COUNTRY_TEMPLATE/README.md`, and `12_PROJECT_ROADMAP/COVERAGE_TRACKER.md`.

## License

Repository code, schemas and original documentation should have an explicit license. Third-party datasets and media retain their own licenses; see `00_GOVERNANCE/LICENSING_AND_ATTRIBUTION.md`. Do not imply that the repository license overrides source-provider terms.


## Registry and country dossier generation

The repository contains an initial 249-entry ISO-coded geographic-area seed registry. This is broader than a sovereign-country list and intentionally does not infer political status. See `01_GLOBAL_REGISTRIES/REGISTRY_SOURCE_NOTE.md`.

Run `python scripts/generate_country_records.py` to generate individual starter dossiers under `02_COUNTRIES/ENTITIES/`, then run `python scripts/validate_repository.py`. Starter dossiers are not completed research records.
