#!/usr/bin/env python3
"""Create local-only configuration from the committed development template."""

import base64
import os
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / ".env.example"
DESTINATION = ROOT / ".env"


def render(template: str) -> str:
    redis_password = secrets.token_urlsafe(32)
    values = {
        "DJANGO_SECRET_KEY": secrets.token_urlsafe(50),
        "TOTP_ENCRYPTION_KEYS": base64.urlsafe_b64encode(secrets.token_bytes(32)).decode("ascii"),
        "DB_PASSWORD": secrets.token_urlsafe(32),
        "POSTGRES_PASSWORD": secrets.token_urlsafe(32),
        "REDIS_PASSWORD": redis_password,
        "REDIS_URL": f"redis://:{redis_password}@redis:6379/0",
    }
    seen = set()
    result = ["# Generated for local development only. Do not commit or share this file."]
    for line in template.splitlines():
        key, _, _ = line.partition("=")
        if key in values:
            if key in seen:
                raise ValueError(f"duplicate setting in template: {key}")
            result.append(f"{key}={values[key]}")
            seen.add(key)
        else:
            result.append(line)
    if seen != set(values):
        raise ValueError(f"missing template settings: {', '.join(sorted(set(values) - seen))}")
    return "\n".join(result) + "\n"


def create(template: Path, destination: Path) -> None:
    content = render(template.read_text(encoding="utf-8"))
    # Exclusive create: never overwrite an existing configuration, even on a race.
    fd = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
        file.write(content)


def main() -> int:
    try:
        create(TEMPLATE, DESTINATION)
    except FileExistsError:
        print(".env already exists; no changes made.")
        return 1
    except (OSError, ValueError) as exc:
        print(f"Could not create .env: {exc}")
        return 1
    print("Created .env for the local demo. No secrets were printed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
