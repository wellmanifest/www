# Ticket 003: Validate site data and keep the public hub public

- **Status**: DONE

## Goal

Add PR validation for the framework export and fix the public hub so private
GitHub repositories can never be embedded, even when the exporter runs with a
privileged token.

## Acceptance criteria

- [ ] AC-01: A PR workflow lints `index.php` and runs the fixture export plus
      the framework-data regression.
- [ ] AC-02: The fixture includes private repositories and proves they are
      absent from `SERVER_DATA` while all public repositories remain.
- [ ] AC-03: The committed `index.html` is checked for the public framework
      shape, required projects, self-dependencies and script-safe JSON.
- [ ] AC-04: The live release is rebuilt public-only; HTTPS readback excludes
      `incubator` and `mcp` while retaining the public framework.
- [ ] AC-05: PHP lint and both tests pass locally.

## Validation

```bash
php -l index.php
python3 tests/framework_data_test.py -v
```

## Tracking

Planfile: `wellmanifest/www` `PLF-001` (validation) and `PLF-003`
(private-repository exclusion).
