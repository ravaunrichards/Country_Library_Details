# Contributing

## Before submitting
- Read the research, entity-classification and licensing policies in `00_GOVERNANCE/`.
- Use the country template and checklist.
- Cite every factual claim with a source URL and access date.
- Preserve source terminology and explain classification differences.
- Never infer sovereignty, ethnicity, race, religion or an individual's identity.
- Do not add third-party media without verified license and attribution.
- Mark missing or contested data honestly.

## Data changes
- Preserve stable entity IDs and ISO identifiers.
- Include dates and source metadata.
- Do not overwrite researched records with generated starter content.
- Run `python scripts/generate_country_records.py` and `python scripts/validate_repository.py`.
- Include the validation result in the pull request.

## Media
Submit metadata first. Large files should be stored in an approved external dataset or asset store when practical. Never commit credentials, private records or restricted geospatial data.
