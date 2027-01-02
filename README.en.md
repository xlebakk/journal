# Journal — self-hosted learning center journal

[Русский](README.md) · [Try the demo](docs/demo.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)

[![CI](https://github.com/xlebakk/journal/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/xlebakk/journal/actions/workflows/ci.yml)
[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)](LICENSE)

Journal is a self-hostable education management project for small learning
centers. Its goal is to make day-to-day attendance, grading, scheduling and
student/parent access easier, without requiring a proprietary hosted service.

**Current status:** early development / available for pilot evaluation, not a
validated production deployment. There are no known institutional users yet.
The repository includes a synthetic demo dataset and automated checks. Feedback,
translations and code contributions are welcome. Please use fictional data
until your organization has completed its own security, privacy and operational
review.

## What is implemented

| Area | Capabilities |
| --- | --- |
| Teaching | Scheduling with conflict checks, attendance, grades, topics, feedback, tests; limited offline editing and sync |
| Students & parents | Personal diary, results, attendance, read-only parent view and payment balance |
| Administration | Group/course management, permissions, imports, reports, audit log and fee recording |
| Access | Role-based accounts, optional or policy-required TOTP, session management |
| Clients | Responsive React web/PWA and Capacitor Android; Russian and Uzbek (Latin) |
| Self-hosting | Django REST API, PostgreSQL, Redis, Docker Compose and documented backup/restore workflow |

The application records fee balances/payments; it is not a payment processor.
Feature implementation is not evidence of real-world adoption or a security
certification.

## Quick start

Prerequisites: Git, Python 3.10+, Docker with Compose v2 (Docker Desktop on
Windows/macOS is fine).

```sh
git clone https://github.com/xlebakk/journal.git
cd journal
python scripts/init_demo_env.py
docker compose -f infra/docker-compose.dev.yml up -d --build
docker compose -f infra/docker-compose.dev.yml logs -f api
```

Wait until Django finishes migrations and starts its development server, then
exit the log viewer with Ctrl+C (containers remain running).

```sh
docker compose -f infra/docker-compose.dev.yml exec api python manage.py seed_demo
```

Open <http://localhost:5173> and sign in using the credentials printed by the
seed command. It only works on an empty development database. Replace
`python` with `python3` or `py -3` as needed. The helper never overwrites an
existing `.env`; it generates random local settings without printing secrets.

To stop the development stack while retaining demo data:

```sh
docker compose -f infra/docker-compose.dev.yml down
```

See the [demo walkthrough](docs/demo.md) for checks and troubleshooting.
For a more detailed feature guide and development commands, see
[README.md (Russian)](README.md).

## Repository map

- `backend/` — Django REST API, permissions, models, tests, seed commands.
- `frontend/` — React/TypeScript, PWA, localization, UI and browser tests.
- `mobile/` — Android Capacitor shell; [build guide](mobile/README.md).
- `infra/` — local/production Compose, PostgreSQL, Caddy, backup utilities.
- `docs/` — [design decisions](docs/decisions.md), [security](docs/security.md),
  [deployment](docs/deploy.md) and [admin guide](docs/admin-guide.md).
- `scripts/` — development setup tools.

## Contribute

Start with the [contribution guide](CONTRIBUTING.md), [roadmap](ROADMAP.md)
and [security reporting policy](SECURITY.md).
Open a GitHub issue for reproducible, non-sensitive problems or an improvement.
Pilot feedback is particularly useful: installation blockers, accessibility,
Russian/Uzbek localization and the teacher/parent workflows.

## License

Original Journal code is distributed under [AGPL-3.0-only](LICENSE). See the
[third-party notice](NOTICE.md). If you deploy a modified network service,
provide its interacting users access to the corresponding source as required
by the license. Commercial use is allowed under its terms.
