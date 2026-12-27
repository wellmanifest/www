# wellmanifest — Projects Hub

Org hub for [www.wellmanifest.com](https://www.wellmanifest.com/).
Single-file PHP facade. Standards live in adopted packs, not in this engine.

| Field | Value |
| --- | --- |
| home | `wellmanifest` |
| shape | `domain_pack` |
| adopt | `wellmanifest/webpage`, `wellmanifest/gui`, `wellmanifest/brand` |

See [Site rules](#site-rules), [docs/ADOPT.md](docs/ADOPT.md) and, for tickets and
delivery, [AGENTS.md](AGENTS.md).

## Quickstart

```bash
php -S 127.0.0.1:8099 -t .
```

- `/` — hub
- `/sitemap.xml`, `/robots.txt` — webpage adopt (static)
- `/?org=wellmanifest` — org selector

## Published schemas

The site serves the JSON Schemas of the repositories listed in `tools/sync_schemas.py`
at the address in their `$id`, for example
`https://wellmanifest.com/schemas/dsl-manifest/v1`. `schemas/index.json` records the
repository, revision, path and SHA-256 of each copy.

Change a schema in its own repository, then refresh the copies here:

```bash
python3 tools/sync_schemas.py --update --source-root ..
python3 tests/schema_publication_test.py
```

## Site rules

These rules apply to people and agents that change this site.

`wellmanifest/www` is the org hub at `www.wellmanifest.com`.
It is **not** a second webpage SSOT and **not** a wellmanifest daemon.

| Field | Value |
| --- | --- |
| home | `wellmanifest` |
| shape | `domain_pack` |
| runtimeOwner | `wellmanifest` |
| adopt | `wellmanifest/webpage`, `wellmanifest/gui`, `wellmanifest/brand` |

`shape=runtime_service` must not use `home=wellmanifest`. This checkout is a
static/PHP facade over those packs. Product runtimes (e.g.
`subactor/www-sub-actor`) stay `home=subactor`.

### Rules

1. ADOPT `webpage` for sitemap, robots, and site-audit. Do not invent a
   parallel site-UX standard here.
2. ADOPT `gui` `page/v1` for kind, landmarks and visual budgets. Record the
   page in `schemas/page.home.json`.
3. ADOPT `brand` as a pointer: product tokens HOME in `subactor/brand`.
   Do not add a second palette in a new ticket unless an integration
   workstream re-pins the brand profile.
4. Do not grow `index.php` into another engine. New public routes belong in
   static files (`sitemap.xml`, `robots.txt`) or a dedicated include, not
   more inline discovery logic.
5. No wellmanifest-hosted overlap daemon. Use the adopted
   `worktree-guard` from `wellmanifest/new-project`.
