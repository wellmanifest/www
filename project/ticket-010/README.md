# Ticket 010: Adopt new-project 0.20.185

- **ID**: ticket-010
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-27

## Goal and scope

Install the published `wellmanifest/new-project` 0.20.185 package (`33d67ac9`).
The independent Validator waits for `governance / enforce` and
`governance / remote lifecycle`, which this repository did not run.

The package files are unchanged. `application` also owns the site, its schemas,
tools and documents. The package manages `AGENTS.md`, so the site rules that were
there are now in `README.md`, word for word.

The gate needs a status in every ticket and a `VERSION` file. The six earlier
tickets are merged, so each gets `Status: DONE`. `governance` also owns `VERSION`,
because this ticket creates it.

## Acceptance criteria

- [x] AC-01: `./project/governance-check.sh` passes on the adopted package.
- [x] AC-02: The site export test and the schema publication test pass unchanged.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 72/100 |
| Complexity | L |
| Estimated effort | 220 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
