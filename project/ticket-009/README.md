# Ticket 009: Publish the schemas of four newer repositories

- **Status**: DONE

## Goal

Schemas of `atlas-agent`, `complementarity`, `conversation-atlas` and `oql` name an address on `wellmanifest.com` that
answers 404. Publish them. Scope task `wellmanifest/www/schema-sync-01`.

## Acceptance criteria

- [x] AC-01: The five addresses have a byte-for-byte copy, 127 in total.
- [x] AC-02: The 122 published addresses and their content stay the same.
- [x] AC-03: `oql/` serves files without an extension as `application/schema+json`, like `schemas/`.
- [ ] AC-04: After deployment the live addresses return the same content and media type.

## Validation

```bash
python3 tests/framework_data_test.py -v
python3 tests/schema_publication_test.py -v
```

## Not included

- Deployment, which follows the merge.
- Schemas that still name `wellmanifest.dev`.
