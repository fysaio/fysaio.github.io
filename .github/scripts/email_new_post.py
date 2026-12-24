import datetime
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API_BASE = "https://api.kit.com/v4"
SITE_URL = "https://fysaio.github.io"
LAGOS_TZ = datetime.timezone(datetime.timedelta(hours=1))


def parse_front_matter(text):
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return {}
    meta = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.strip().startswith("#"):
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        meta[key] = val
    return meta


def build_post_url(filename, date_str):
    base = os.path.basename(filename)
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-(.+)\.(md|markdown)$", base)
    if not m:
        raise ValueError(f"Unexpected post filename format: {filename}")
    year, month, day, slug = m.group(1), m.group(2), m.group(3), m.group(4)
    if date_str:
        dm = re.match(r"^(\d{4})-(\d{2})-(\d{2})", date_str.strip())
        if dm:
            year, month, day = dm.group(1), dm.group(2), dm.group(3)
    return f"{SITE_URL}/{year}/{month}/{day}/{slug}.html", f"{year}-{month}-{day}"


def is_future_date(date_ymd):
    post_date = datetime.date.fromisoformat(date_ymd)
    today_lagos = datetime.datetime.now(LAGOS_TZ).date()
    return post_date > today_lagos


def build_email_html(description, post_url):
    safe_desc = html.escape(description.strip())
    safe_url = html.escape(post_url, quote=True)
    return (
        f"<p>{safe_desc}</p>"
        f'<p style="margin:24px 0;">'
        f'<a href="{safe_url}" style="display:inline-block;padding:12px 22px;'
        f'background:#17141C;color:#F3ECD9;text-decoration:none;'
        f'font-weight:700;border-radius:6px;">Read the essay</a>'
        f"</p>"
        f"<p>Praise</p>"
    )


def kit_request(method, path, api_key, payload=None):
    url = f"{API_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "X-Kit-Api-Key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "fysaio-github-actions/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as err:
        err_body = err.read().decode("utf-8", errors="replace")
        print(f"Kit API error: HTTP {err.code} on {method} {path}: {err_body}", file=sys.stderr)
        if err.code in (401, 403):
            print("Stopping: Kit API returned 401/403 (check KIT_API_KEY or plan API access).", file=sys.stderr)
        sys.exit(1)


def broadcast_exists(api_key, post_url):
    _, data = kit_request("GET", "/broadcasts", api_key)
    for b in data.get("broadcasts", []):
        content = b.get("content") or ""
        if post_url in content:
            return True
    return False


def wait_for_live_url(post_url, timeout_seconds=900, interval_seconds=30):
    deadline = time.monotonic() + timeout_seconds
    while True:
        try:
            req = urllib.request.Request(post_url, method="GET", headers={"User-Agent": "fysaio-github-actions/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                if resp.status == 200:
                    print(f"Live URL confirmed 200 OK: {post_url}")
                    return
        except Exception as exc:
            print(f"Waiting for {post_url} ({exc})")
        if time.monotonic() >= deadline:
            print(f"Timed out waiting for {post_url} to return HTTP 200.", file=sys.stderr)
            sys.exit(1)
        time.sleep(interval_seconds)


def process_post(filepath, mode, api_key):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    meta = parse_front_matter(text)
    if str(meta.get("email", "")).strip().lower() == "false":
        print(f"Skipping {filepath}: email: false")
        return

    title = meta.get("title", "").strip()
    description = meta.get("description", "").strip()
    if not title or not description:
        print(f"Skipping {filepath}: missing title or description")
        return

    post_url, date_ymd = build_post_url(filepath, meta.get("date", ""))
    if is_future_date(date_ymd):
        print(f"Skipping {filepath}: future date {date_ymd}")
        return

    if broadcast_exists(api_key, post_url):
        print(f"Skipping {filepath}: broadcast already exists for {post_url}")
        return

    payload = {
        "subject": title,
        "preview_text": description,
        "content": build_email_html(description, post_url),
        "public": False,
    }

    if mode == "schedule":
        wait_for_live_url(post_url)
        send_time = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=10)
        payload["send_at"] = send_time.strftime("%Y-%m-%dT%H:%M:%SZ")

    status, resp = kit_request("POST", "/broadcasts", api_key, payload)
    bid = resp.get("broadcast", {}).get("id") or resp.get("id")
    print(f"Created Kit broadcast (mode={mode}, status={status}, id={bid}) for {post_url}")


def main():
    mode = os.environ.get("KIT_SEND_MODE", "draft").strip().lower() or "draft"
    if mode == "off":
        print("KIT_SEND_MODE is off. Exiting.")
        return
    if mode not in ("draft", "schedule"):
        print(f"Invalid KIT_SEND_MODE: {mode}. Use 'draft', 'schedule', or 'off'.", file=sys.stderr)
        sys.exit(1)

    api_key = os.environ.get("KIT_API_KEY", "").strip()
    if not api_key:
        print("Missing KIT_API_KEY environment variable.", file=sys.stderr)
        sys.exit(1)

    files = [p.strip() for p in sys.argv[1:] if p.strip()]
    if not files:
        print("No newly added posts to process.")
        return

    for filepath in files:
        if os.path.isfile(filepath):
            process_post(filepath, mode, api_key)


if __name__ == "__main__":
    main()
