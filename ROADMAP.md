# Roadmap / Дорожная карта

This is the maintainer's working backlog, not a promise of dates, deployments
or an indication that an institution has adopted Journal. Feature completion
must be supported by code/tests or a documented pilot result.

## Implemented foundation

- [x] API and role-based accounts, TOTP and audit.
- [x] Groups/courses, scheduling, attendance, assessment and reports.
- [x] Student and parent views, fee records, Russian/Uzbek localization.
- [x] Web PWA, Capacitor Android source and automated CI.
- [x] Local synthetic demo dataset and deployment/backup documentation.

## Near-term priorities (help wanted)

- [ ] Run the documented fresh-clone demo on Windows and Linux; record exact
  environment, commands, errors and result.
- [ ] Add or update UI screenshots from synthetic data (no live institution).
- [ ] Resolve CI dependency upgrade failures without bypassing audits; test
  Gradle separately before merging the wrapper upgrade.
- [ ] Test role isolation, offline reconnection and keyboard/mobile accessibility
  during an independent pilot; add regression tests for problems.
- [ ] Review translations with Russian and Uzbek speakers.
- [ ] Prepare a tagged release after reproducible build and acceptance checks,
  with release notes and exact source commit.
- [ ] Find volunteer education-center evaluators and collect opt-in feedback
  without publishing identifying data or claiming adoption before it occurs.

## How to contribute / Как помочь

See [CONTRIBUTING.md](CONTRIBUTING.md). Choose a focused task from the list
or open an issue. Real users, independent feedback and reproducible fixes are
more valuable than inflated stars or artificial activity.
