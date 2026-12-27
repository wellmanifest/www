# Ticket 006: Publish JSON Schemas at their addresses

- **Status**: DONE

## Goal

Schemas name `https://wellmanifest.com/schemas/...` in `$id`, but the site answers 404.
Publish the schemas of `dsl`, `new-project`, `semver` and `uriprocess` at those addresses.
The owner approved preparing this pull request on 2026-12-24.

## Acceptance criteria

- [x] AC-01: Each `$id` on `wellmanifest.com` in the four repositories has a file at its path.
- [x] AC-02: Each file is a byte-for-byte copy with a recorded repository, revision and SHA-256.
- [x] AC-03: A test requests every address and compares `$id` and content.
- [ ] AC-04: After deployment the live addresses return the same content.

## Validation

```bash
php -l index.php
python3 tests/framework_data_test.py -v
python3 tests/schema_publication_test.py -v
```

## Not included

- Deployment to the server. The owner decides on it separately.
- Schemas of other repositories. Material prepared on 2026-12-17 for a wider set stays in
  the local `.subactor/recovery/schema-host-migration/`.
