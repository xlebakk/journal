# Contributing to Journal / Участие в разработке

Thank you for helping evaluate and improve Journal. The project welcomes
well-scoped changes, bug reports, accessibility feedback and language fixes.
Russian, Uzbek and English reports are welcome.

## Before opening a pull request

1. Browse the [roadmap](ROADMAP.md) and existing issues. For a substantial
   change, describe the problem and proposed approach first.
2. Fork or branch from the current `main`. Start from a local environment with
   [synthetic demo data](docs/demo.md). Never use a real school's records, keys
   or backups to reproduce a problem.
3. Keep the change focused and preserve existing roles, localization, database
   migrations and compatibility. Update both `ru.json` and `uz.json` for new UI text.
4. Make tests reproducible, include the commands/results in your PR, and label
   any checks you did not run.
5. Open a pull request with the behavior before/after, relevant issue,
   verification, limitations and synthetic screenshots if applicable.

## Local checks

Use the configuration from the quick start. Backend commands need a local
PostgreSQL test environment, Python 3.13 and uv; frontend needs Node 22+
(the CI currently uses Node 24). See the detailed
[development and E2E instructions](README.md#проверки).

From the repo root:

```sh
python -m unittest discover -s scripts -p "test_*.py"
cd backend
uv sync --frozen
uv run ruff check .
uv run ruff format --check .
uv run mypy .
uv run pytest
cd ../frontend
npm ci
npm run lint
npm run typecheck
npm test
npm run build
npm run check:pwa
```

For API changes regenerate the OpenAPI schema and frontend types as described
in the README. For Android changes follow [mobile/README.md](mobile/README.md).
Do not weaken or bypass a test or security audit to make CI pass.

## Good starting points

- Report a repeatable installation issue using the public issue template.
- Improve the Russian/Uzbek translation or identify a keyboard navigation issue.
- Add a synthetic regression case for a schedule conflict or isolated role.
- Improve the installation or pilot documentation with tested steps.

Discuss security reports privately using [SECURITY.md](SECURITY.md), and follow
the [community rules](CODE_OF_CONDUCT.md). Contributions must be your own work
or provided with compatible permissions; by intentionally submitting a patch,
you agree that your contribution is distributed under the project's
[AGPL-3.0-only](LICENSE) terms. Preserve third-party notices.

---

**По-русски:** создайте ветку или форк, опишите проблему, воспроизведите её на
синтетических данных, сделайте небольшой PR с результатами тестов. Не
публикуйте данные учеников, логины, токены или рабочие конфигурации. Локализация
и доступность особенно приветствуются.
