from __future__ import annotations

import hashlib
import json
import sys
import threading
import unittest
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sync_schemas  # noqa: E402


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


class SchemaPublicationTest(unittest.TestCase):
    def test_published_files_match_the_index(self):
        self.assertEqual(sync_schemas.problems(), [])

    def test_every_published_file_is_in_the_index(self):
        listed = {entry["path"] for entry in sync_schemas.load_index()}
        own = {"schemas/index.json", "schemas/page.home.json", "schemas/.htaccess"}
        present = {
            path.relative_to(ROOT).as_posix()
            for folder in ("schemas", "new-project", "uriprocess")
            for path in (ROOT / folder).rglob("*") if path.is_file()
        }
        self.assertEqual(present - own, listed)

    def test_each_address_serves_its_schema(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        for entry in sync_schemas.load_index():
            route = entry["id"].removeprefix("https://wellmanifest.com")
            with self.subTest(route):
                with urllib.request.urlopen(f"http://127.0.0.1:{server.server_port}{route}", timeout=10) as response:
                    body = response.read()
                self.assertEqual(json.loads(body)["$id"], entry["id"])
                self.assertEqual(hashlib.sha256(body).hexdigest(), entry["sha256"])

    def test_addresses_outside_the_published_folders_are_refused(self):
        for schema_id in (
            "https://wellmanifest.dev/schemas/a/v1",
            "https://wellmanifest.com/schemas/../index.php",
            "https://wellmanifest.com/index.php",
            "https://wellmanifest.com/schemas/index.json",
            "https://wellmanifest.com/schemas/.htaccess",
        ):
            with self.subTest(schema_id), self.assertRaises(ValueError):
                sync_schemas.route_of(schema_id)


if __name__ == "__main__":
    unittest.main()
