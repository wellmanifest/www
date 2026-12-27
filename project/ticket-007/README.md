# Ticket 007: Publish the remaining JSON Schemas at their addresses

- **Status**: DONE

## Goal

Ticket 006 published the schemas of four repositories. After the move from `wellmanifest.dev`
to `wellmanifest.com`, schemas in 37 more public repositories name an address on this site
that answers 404. Publish them. The owner approved preparing this change on 2026-12-24.

## Acceptance criteria

- [x] AC-01: Each `$id` on `wellmanifest.com` in the listed repositories has a file at its path.
- [x] AC-02: Published addresses stay; changed content is reported by `--update`.
- [x] AC-03: A vendored copy is accepted only when it equals its owner's file.
- [x] AC-04: The existing test requests every address and compares `$id` and content.
- [ ] AC-05: After deployment the live addresses return the same content.

## Validation

```bash
python3 tests/framework_data_test.py -v
python3 tests/schema_publication_test.py -v
```

## Not included

- Deployment, which follows the merge.
- `wellman`: three schemas under `/wellman/`. The rest of its schemas are bundled copies,
  and five of them differ from their owner's file.
- `saas-lifecycle`, `skills` and `poa`, which still use `wellmanifest.dev`.
