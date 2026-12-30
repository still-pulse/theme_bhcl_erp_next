# AGENTS.md — bhcl_theme

Instructions for coding agents and developers in this repository.

## Before any change: read pulse_platform

**In every session, before changing anything in this repository (code, documentation, CI, patches), read
[pulse_platform/docs/START-HERE.md](https://github.com/still-pulse/pulse_platform/blob/develop/docs/START-HERE.md)
and what it lists.** The private repository `still-pulse/pulse_platform` is the only home of the state, schedule,
decisions, plans, name maps and common conventions of all apps.

- Read it from the remote `develop`, never from `main`, an old clone or a copy:
  `gh api -H "Accept: application/vnd.github.raw" "repos/still-pulse/pulse_platform/contents/docs/START-HERE.md?ref=develop"`
- **No access? Stop and tell the owner.** Do not continue from memory or from this repository alone.
- Record state, plans and decisions there, not here. This repository is public: nothing from a private repository goes
  into it.

## Versions, tags, branches and language

Common rules, the same for every app:
[repository-workflow.md](https://github.com/still-pulse/pulse_platform/blob/develop/docs/standards/repository-workflow.md),
[naming-conventions.md](https://github.com/still-pulse/pulse_platform/blob/develop/docs/standards/naming-conventions.md).

## This app

- Frappe v15 app with the Desk theme (CSS and JS), the custom `/login` page and the pt-BR translations. It has no
  DocTypes and no patches; `required_apps` is Frappe only. See [README.md](README.md).
- When you change a CSS or JS file, change the `?v=` cache buster of the includes in `bhcl_theme/hooks.py`.
- `translations/pt-BR.csv` and `translations/pt.csv` are identical: edit both.
- User-facing text stays in pt-BR.

## Tests and lint

- Server tests live in `bhcl_theme/tests/`.
- The commands are in `ci/ci.sh` (identical in every app, do not edit it here) and `ci/app.sh`. Run them offline with
  `tools/ci-local/ci-local run <path to this clone>` from `pulse_platform`.
