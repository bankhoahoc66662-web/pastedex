#!/usr/bin/env python3
"""Brings article changes made on the admin page (www.pastedex.workers.dev/admin) into this
repository, for the GitHub Action in .github/workflows/publish.yml. Python 3, no packages.

    python3 tools/sync.py fetch          write waiting changes into the repository
    python3 tools/sync.py report         tell the admin page they are published
    python3 tools/sync.py fail <step>    tell it what went wrong (step: build, save or deploy)

Needs SYNC_TOKEN (and optionally SYNC_URL) in the environment. Only article files and article
images can be written: content/articles/<lang>/... and assets/articles/...
"""
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = os.environ.get("SYNC_URL", "https://www.pastedex.workers.dev/admin/sync").rstrip("/")
STATE = os.path.join(os.environ.get("RUNNER_TEMP") or "/tmp", "pastedex-sync.json")
BUILD_LOG = os.path.join(os.environ.get("RUNNER_TEMP") or "/tmp", "pastedex-build.log")
ARTICLE = re.compile(r"^content/articles/(vi|en|zh)/((?:(?:guides|help)/)?[a-z0-9]+(?:-[a-z0-9]+)*)\.html$")
IMAGE = re.compile(r"^assets/articles/[a-z0-9]+(?:-[a-z0-9]+)*\.(png|jpg|gif|webp)$")
MAGIC = {"png": b"\x89PNG\r\n\x1a\n", "jpg": b"\xff\xd8\xff", "gif": b"GIF8", "webp": b"RIFF"}


def call(method, path, body=None):
    token = os.environ.get("SYNC_TOKEN", "")
    if len(token) < 32:
        sys.exit("SYNC_TOKEN is not set: add it under Settings > Secrets and variables > Actions.")
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(URL + path, data=data, method=method, headers={
        "Authorization": "Bearer " + token, "Content-Type": "application/json", "User-Agent": "pastedex-sync"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code < 500 or attempt == 2:
                sys.exit(f"{method} {path}: HTTP {error.code} {error.read()[:300]!r}")
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt == 2:
                sys.exit(f"{method} {path}: {error}")
        time.sleep(5 * (attempt + 1))


def output(**values):
    target = os.environ.get("GITHUB_OUTPUT")
    lines = "".join(f"{k}={v}\n" for k, v in values.items())
    if target:
        with open(target, "a", encoding="utf-8") as f:
            f.write(lines)
    print(lines, end="")


def apply(change):
    """Writes one change into the repository; returns an error message, or None."""
    kind, path, content = change.get("kind"), change.get("path") or "", change.get("content")
    full = os.path.join(HERE, *path.split("/"))
    if kind in ("write", "delete") and not ARTICLE.match(path):
        return f"refused path {path!r}"
    if kind == "image":
        match = IMAGE.match(path)
        if not match:
            return f"refused path {path!r}"
        try:
            data = base64.b64decode(content or "", validate=True)
        except ValueError:
            return "image is not valid base64"
        if not data.startswith(MAGIC[match.group(1)]) or len(data) > 2_000_000:
            return "not an image of the expected type, or too large"
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as f:
            f.write(data)
        return None
    if kind == "write":
        if not isinstance(content, str) or not content.lstrip().startswith("<!--") or len(content) > 500_000:
            return "article file is not in the expected format"
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        return None
    if kind == "delete":
        if os.path.exists(full):
            os.remove(full)
            folder = os.path.dirname(full)
            while folder != os.path.join(HERE, "content", "articles") and not os.listdir(folder):
                os.rmdir(folder)
                folder = os.path.dirname(folder)
        return None
    return f"unknown change {kind!r}"


def articles():
    root = os.path.join(HERE, "content", "articles")
    found = []
    for folder, _, files in os.walk(root):
        for name in sorted(files):
            path = os.path.relpath(os.path.join(folder, name), HERE).replace(os.sep, "/")
            match = ARTICLE.match(path)
            if match:
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    found.append({"lang": match.group(1), "key": match.group(2), "source": f.read()})
    return found


def fetch():
    answer = call("GET", "/pending")
    applied, refused = [], []
    for change in answer.get("changes", []):
        problem = apply(change)
        (refused if problem else applied).append(change["id"])
        print(("refused" if problem else "applied"), change.get("kind"), change.get("path"), problem or "")
    if refused:
        call("POST", "/done", {"applied": [], "failed": refused, "ok": True, "error": "Thay đổi không hợp lệ, đã bỏ qua."})
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump({"applied": applied}, f)
    event = os.environ.get("GITHUB_EVENT_NAME", "")
    work = bool(applied) or answer.get("redeploy") or event not in ("schedule", "")
    output(count=len(applied), work="true" if work else "false")


def applied_ids():
    try:
        with open(STATE, encoding="utf-8") as f:
            return json.load(f).get("applied", [])
    except (OSError, ValueError):
        return []


def commit():
    result = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    return result.stdout.strip()


def report():
    call("POST", "/done", {"applied": applied_ids(), "ok": True, "commit": commit(), "articles": articles()})
    print("reported", len(applied_ids()), "changes,", len(articles()), "articles")


def fail(step):
    ids = applied_ids()
    if step == "deploy":
        # Saved to GitHub but not on Cloudflare: the changes are in; the next check deploys again.
        call("POST", "/done", {"applied": ids, "ok": False, "commit": commit(), "articles": articles(),
                               "error": "Đã lưu lên GitHub nhưng chưa đưa được lên Cloudflare. Sẽ thử lại sau ít phút."})
        return
    detail = ""
    if step == "build" and os.path.exists(BUILD_LOG):
        with open(BUILD_LOG, encoding="utf-8", errors="replace") as f:
            detail = " ".join(line.strip() for line in f.read().strip().splitlines()[-4:])
    message = {"build": "Trang web không dựng được với thay đổi này. ", "save": "Chưa lưu được lên GitHub. "}.get(step, "")
    call("POST", "/done", {"applied": [], "failed": ids, "ok": False, "error": (message + detail).strip()})


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "fetch":
        fetch()
    elif command == "report":
        report()
    elif command == "fail":
        fail(sys.argv[2] if len(sys.argv) > 2 else "")
    else:
        sys.exit(__doc__)
