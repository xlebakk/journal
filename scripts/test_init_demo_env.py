import base64
import os
import stat
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit

from init_demo_env import TEMPLATE, create, render


def parse(content):
    return dict(line.split("=", 1) for line in content.splitlines()
                if line and not line.startswith("#") and "=" in line)


class DemoConfigTests(unittest.TestCase):
    def test_random_valid_config(self):
        original = TEMPLATE.read_text(encoding="utf-8")
        first = parse(render(original))
        second = parse(render(original))
        for key in ("DJANGO_SECRET_KEY", "DB_PASSWORD", "POSTGRES_PASSWORD", "REDIS_PASSWORD",
                    "TOTP_ENCRYPTION_KEYS"):
            self.assertNotEqual(first[key], second[key])
            self.assertNotIn("change-me", first[key])
        self.assertEqual(len(base64.urlsafe_b64decode(first["TOTP_ENCRYPTION_KEYS"])), 32)
        self.assertNotEqual(first["DB_PASSWORD"], first["POSTGRES_PASSWORD"])
        redis = urlsplit(first["REDIS_URL"])
        self.assertEqual(redis.password, first["REDIS_PASSWORD"])
        self.assertEqual(redis.hostname, "redis")
        self.assertEqual(first["DB_HOST"], "localhost")

    def test_never_overwrites_existing_file(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / ".env"
            create(TEMPLATE, destination)
            before = destination.read_bytes()
            with self.assertRaises(FileExistsError):
                create(TEMPLATE, destination)
            self.assertEqual(before, destination.read_bytes())
            if os.name == "posix":
                self.assertEqual(stat.S_IMODE(destination.stat().st_mode), 0o600)

    def test_malformed_template_refuses(self):
        with self.assertRaises(ValueError):
            render("DJANGO_SECRET_KEY=change-me\n")
        template = TEMPLATE.read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            render(template + "\nDB_PASSWORD=duplicate\n")


if __name__ == "__main__":
    unittest.main()
