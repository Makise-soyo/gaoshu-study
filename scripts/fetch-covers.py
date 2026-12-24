#!/usr/bin/env python3
"""下载一高数视频封面到 dist/assets/videos/，供站内离线加载缩略图。
用法：python scripts/fetch-covers.py
已存在且大于 2KB 的封面会跳过；失败的会在末尾汇总。
"""
import json
import os
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(ROOT, "scripts", "video-meta.json")
OUT = os.path.join(ROOT, "dist", "assets", "videos")
SUFFIX = "@480w_270h_1c.webp"
MIN_BYTES = 2048


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Referer": "https://www.bilibili.com/",
    })
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = json.load(open(META, encoding="utf-8"))
    failed = []
    for v in meta:
        bvid, src = v["bvid"], v["pic"]
        dest = os.path.join(OUT, bvid + ".webp")
        if os.path.exists(dest) and os.path.getsize(dest) >= MIN_BYTES:
            continue
        ok, err = False, ""
        for attempt in range(3):
            try:
                data = fetch(src + SUFFIX)
                if len(data) >= MIN_BYTES:
                    with open(dest, "wb") as f:
                        f.write(data)
                    ok = True
                    break
                err = f"too small ({len(data)} bytes)"
            except Exception as e:  # noqa: BLE001
                err = str(e)
            time.sleep(1.2 * (attempt + 1))
        if not ok:
            failed.append((bvid, err))
        time.sleep(0.25)
    total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT) if f.endswith(".webp"))
    print(f"covers ready: {len(os.listdir(OUT))} files, {total/1024:.0f} KB")
    if failed:
        print("FAILED:", failed)
        raise SystemExit(1)


if __name__ == "__main__":
    main()