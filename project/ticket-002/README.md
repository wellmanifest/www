# Ticket 002: Refresh framework data on www.wellmanifest.com

## Goal

The live hub rendered only the `docs` and `schemas` directories of the www
checkout because a standalone deployment reused `$currentDir` as the
organization root. Replace that fallback with the paginated GitHub
organization API and refresh the embedded framework data.

## Acceptance criteria

- [ ] AC-01: A standalone checkout uses the GitHub organization API, never the
      www checkout itself, as the project source.
- [ ] AC-02: GitHub organization pagination is followed, so the hub is not
      limited to the first 100 repositories.
- [ ] AC-03: `index.html` embeds the current wellmanifest framework projects
      (excluding `www` and `.github`) with descriptions, topics and explicit
      `wellmanifest/<repo>` dependency edges.
- [ ] AC-04: Embedded data cannot break out of the script element.
- [ ] AC-05: PHP lint, the export flow and `tests/framework_data_test.py`
      pass.

## Validation

```bash
php -l index.php
GITHUB_TOKEN="$(gh auth token)" php index.php --export
python3 tests/framework_data_test.py -v
```
