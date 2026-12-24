# wellmanifest — Projects Hub

Org hub for [www.wellmanifest.com](https://www.wellmanifest.com/).
Single-file PHP facade. Standards live in adopted packs, not in this engine.

| Field | Value |
| --- | --- |
| home | `wellmanifest` |
| shape | `domain_pack` |
| adopt | `wellmanifest/webpage`, `wellmanifest/gui`, `wellmanifest/brand` |

See [AGENTS.md](AGENTS.md) and [docs/ADOPT.md](docs/ADOPT.md).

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
