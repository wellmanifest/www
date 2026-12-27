# Ticket 008: Remove the duplicate Pages deployment

- **Status**: DONE

## Goal

The daily export workflow fails on every run at its last step, `actions/deploy-pages`, because the job
names no environment. The step is not needed: GitHub Pages is set to build from the root of `main`,
and each export commit already starts that build. Remove the unused steps so a red run means that the
export itself failed.

The data test also fails on `main` since the export of 2026-12-25: it expects `incubator` and `mcp`
to be private, but both are public now, so the exporter lists them. Remove the two names from the test.

The owner approved the workflow change on 2026-12-26. The test correction was added while preparing it,
because every pull request here fails without it.

## Acceptance criteria

- [x] AC-01: The workflow exports the page and pushes it, and does not deploy a second time.
- [x] AC-02: The workflow no longer holds the `pages` and `id-token` write permissions.
- [x] AC-03: The data test accepts the public `incubator` and `mcp`; private repositories stay excluded by the
  exporter, which the fixture test covers.
- [ ] AC-04: After the merge the workflow run on `main` is green and the site shows the pushed export.

## Validation

```bash
python3 tests/framework_data_test.py -v
python3 -B tests/schema_publication_test.py -v
```

## Not included

- The Pages source setting, which stays on the `main` branch.
