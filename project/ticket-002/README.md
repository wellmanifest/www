# Ticket 002: Refresh framework data on www.wellmanifest.com

- **Status**: DONE

## Goal

The live hub rendered only the `docs` and `schemas` directories of the www
checkout because a standalone deployment reused `$currentDir` as the
organization root. Replace that fallback with the paginated GitHub
organization API and refresh the embedded framework data.

## Acceptance criteria

- [x] AC-01: A standalone checkout uses the GitHub organization API, never the
      www checkout itself, as the project source.
- [x] AC-02: GitHub organization pagination is followed, so the hub is not
      limited to the first 100 repositories.
- [x] AC-03: `index.html` embeds the current wellmanifest framework projects
      (excluding `www` and `.github`) with descriptions, topics and explicit
      `wellmanifest/<repo>` dependency edges.
- [x] AC-04: Embedded data cannot break out of the script element.
- [x] AC-05: PHP lint, the export flow and `tests/framework_data_test.py`
      pass.

## Validation

```bash
php -l index.php
GITHUB_TOKEN="$(gh auth token)" php index.php --export
python3 tests/framework_data_test.py -v
```

## Publication

- Live release `0.1.1` is served from
  `wellmanifest-release/releases/0.1.1/site`; HTTPS readback reports 83
  projects and 155 dependency edges.
- GitHub PR: https://github.com/wellmanifest/www/pull/1
- OneDev PR: http://127.0.0.1:6610/wellmanifest/www/~pulls/2
