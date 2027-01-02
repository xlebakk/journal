# Local demo / Локальное демо

Use a fresh clone, an empty development database and synthetic data only.
No real student, teacher or payment data is needed to evaluate Journal.

1. Follow the [English quick start](../README.en.md#quick-start) or
   [Russian quick start](../README.md#быстрый-запуск).
2. Ensure `docker compose -f infra/docker-compose.dev.yml ps` shows the services.
   Wait for the API to start and the frontend dependency install to finish.
3. Seed the empty database once with `docker compose -f infra/docker-compose.dev.yml exec api python manage.py seed_demo`.
   The CLI deliberately prints randomly generated demo credentials for local use.
4. At <http://localhost:5173>, use a generated administrator login. Open the
   schedule and try moving a lesson to a conflicting slot (the server should reject it).
5. Sign out. Use a generated teacher account; mark attendance and enter a grade.
   With the page open, use DevTools Offline, edit a mark, reconnect and check it syncs.
6. With a generated student account, check the diary and grades. With a generated
   parent account, confirm that the child's records are read-only.
7. Switch Russian/Uzbek on the login screen; try both desktop and mobile widths.
8. Stop containers with `docker compose -f infra/docker-compose.dev.yml down`.
   Demo data is retained in local volumes.

## Troubleshooting

- If the frontend is still installing packages:
  `docker compose -f infra/docker-compose.dev.yml logs --tail=100 frontend`.
- If the API has not started:
  `docker compose -f infra/docker-compose.dev.yml logs --tail=100 api`.
- An existing `.env` is never replaced by the setup helper. If you manually
  configured Redis, the password in REDIS_PASSWORD must match REDIS_URL.
  The TOTP encryption key is a URL-safe base64 encoding of 32 random bytes.
- On a previously seeded database the seed command intentionally refuses to run.
  Use the original credentials or use a *new* isolated demo stack; do not delete
  existing volumes to make the command pass.
- Do not share printed login credentials, environment files, private URLs,
  operational logs or personal records in a GitHub issue.

The walkthrough is an acceptance checklist, not a claim that it was run on a
particular machine or that every deployment is compliant. The existing CI and
backend/frontend tests cover many of these paths with isolated data.

For a real deployment, read [deploy.md](deploy.md) and [security.md](security.md)
first. Configure TLS, role permissions, independent credentials, backups and a
restore test; obtain any required data protection approvals.
