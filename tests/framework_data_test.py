from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
from urllib.parse import urlparse


REPOSITORY = "wellmanifest/www"


def _repo(index: int) -> dict[str, object]:
    name = f"repo-{index:03d}"
    return {
        "name": name,
        "default_branch": "main",
        "description": f"Framework module {name}",
        "html_url": f"https://github.com/wellmanifest/{name}",
        "stargazers_count": index,
        "forks_count": 0,
        "open_issues_count": 0,
        "language": "Python",
        "topics": ["framework", "module"],
        "archived": False,
        "private": False,
    }


class _Handler(BaseHTTPRequestHandler):
    repos: list[dict[str, object]] = []
    requests: list[str] = []

    def do_GET(self) -> None:  # noqa: N802 - BaseHTTPRequestHandler API
        parsed = urlparse(self.path)
        self.requests.append(self.path)
        query = {}
        for part in parsed.query.split("&"):
            if "=" in part:
                key, value = part.split("=", 1)
                query[key] = value
        if parsed.path == "/orgs/wellmanifest/repos":
            page = int(query.get("page", "1"))
            count = int(query.get("per_page", "100"))
            start = (page - 1) * count
            rows = self.repos[start : start + count]
            self._json(rows)
            return
        match = re.fullmatch(r"/raw/wellmanifest/([^/]+)/main/README.md", parsed.path)
        if match:
            name = match.group(1)
            if name == "repo-001":
                body = "# repo-001\n\nDepends on wellmanifest/repo-000 and a literal </script><script>alert(1)</script>."
            else:
                body = f"# {name}\n\nStandalone framework module."
            self._text(body)
            return
        self.send_error(404)

    def log_message(self, format: str, *args: object) -> None:
        return

    def _json(self, payload: object) -> None:
        data = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _text(self, text: str) -> None:
        data = text.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def _server() -> ThreadingHTTPServer:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def _embedded_data(html: str) -> dict[str, object]:
    match = re.search(r"const SERVER_DATA = (\{.*?\});", html, re.S)
    if not match:
        raise AssertionError("SERVER_DATA not found")
    return json.loads(match.group(1))


class FrameworkDataExportTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="wellmanifest-www-export-")
        self.root = Path(self.temp.name)
        shutil.copy2(
            Path(__file__).resolve().parents[1] / "index.php",
            self.root / "index.php",
        )
        _Handler.repos = [_repo(index) for index in range(103)] + [
            {**_repo(103), "name": "www"},
            {**_repo(104), "name": ".github"},
            {**_repo(105), "name": "private-incubator", "private": True},
            {**_repo(106), "name": "private-mcp", "private": True},
        ]
        _Handler.requests = []
        self.server = _server()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.temp.cleanup()

    def test_standalone_checkout_uses_paginated_github_api(self) -> None:
        env = {
            "GITHUB_REPOSITORY": REPOSITORY,
            "WEBORG_GITHUB_API_BASE": f"http://127.0.0.1:{self.server.server_port}",
            "WEBORG_GITHUB_RAW_BASE": f"http://127.0.0.1:{self.server.server_port}/raw",
        }
        result = subprocess.run(
            ["php", "index.php", "--export"],
            cwd=self.root,
            env={**os.environ, **env},
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        html = (self.root / "index.html").read_text(encoding="utf-8")
        data = _embedded_data(html)
        projects = data["projects"]
        self.assertEqual(103, data["total_projects"])
        self.assertEqual(103, len(projects))
        self.assertNotIn("www", projects)
        self.assertNotIn(".github", projects)
        self.assertNotIn("private-incubator", projects)
        self.assertNotIn("private-mcp", projects)
        self.assertIn("repo-000", projects)
        self.assertIn("repo-102", projects)
        self.assertEqual(["repo-000"], projects["repo-001"]["dependencies"])
        self.assertTrue(any("page=2" in path for path in _Handler.requests))
        self.assertFalse(any("/private-" in path for path in _Handler.requests))
        raw_data = html[html.index("const SERVER_DATA = ") :]
        raw_data = raw_data[: raw_data.index(";")]
        self.assertNotIn("</script>", raw_data)
        self.assertIn("repo-000", projects["repo-001"]["readme"])

    def test_committed_index_is_public_and_framework_complete(self) -> None:
        html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")
        data = _embedded_data(html)
        projects = data["projects"]
        self.assertGreaterEqual(len(projects), 80)
        self.assertEqual(len(projects), data["total_projects"])
        for required in ("new-project", "dsl", "portal", "worktrees"):
            self.assertIn(required, projects)
        for forbidden in ("www", ".github", "incubator", "mcp"):
            self.assertNotIn(forbidden, projects)
        for project in projects.values():
            self.assertNotIn(project["id"], project["dependencies"])
        raw_data = html[html.index("const SERVER_DATA = ") :]
        raw_data = raw_data[: raw_data.index(";")]
        self.assertNotIn("</script>", raw_data)


if __name__ == "__main__":
    unittest.main()
