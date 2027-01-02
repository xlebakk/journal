# Security policy / Сообщение об уязвимостях

Journal processes potentially sensitive education records when deployed.
This is an early-stage project, not a certified or independently audited service.
Security reports about the current `main` and reproducible development builds
are welcome; no guaranteed support time or SLA is offered.

Please do not report exploitable vulnerabilities, credentials, student
information or production logs in public issues. Use GitHub's private
vulnerability reporting from the repository's Security tab if available. If
it is not available, use a generic issue asking the maintainer for a private
reporting channel; do not include the sensitive details in that issue.

Include the affected commit, environment and minimal reproduction on your own
isolated synthetic demo, impact and optional proposed fix. Never test another
organization's installation without permission.

See [docs/security.md](docs/security.md) for the documented permissions model,
[docs/deploy.md](docs/deploy.md) for deployment and [docs/demo.md](docs/demo.md)
for a safe local setup. Keep signing keys and backup identities separate from
Git. Security features do not replace a deployment-specific privacy assessment,
backup restore check and independent review.

---

Сообщайте о существенных проблемах безопасности конфиденциально. Не
прикладывайте реальные персональные данные, токены, пароли или рабочие
резервные копии. Проверки выполняйте только в собственном демо с вымышленными
данными.
