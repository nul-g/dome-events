#!/usr/bin/env python3
"""
福岡ソフトバンクホークス公式サイトのイベント日程ページから
みずほPayPayドーム福岡の予定を取得し、events.json を更新するスクリプト。
"""
import datetime
import html
import json
import re
import urllib.request

JST = datetime.timezone(datetime.timedelta(hours=9))
NOW = datetime.datetime.now(JST)


def fetch_text(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; EventCalendarUpdater/1.0)"
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def strip_tags(raw: str) -> str:
    text = re.sub(r"<[^>]+>", "\n", raw)
    return html.unescape(text)


def scrape_dome_events(years: list[int]) -> list[dict]:
    events = []
    seen = set()
    date_re = re.compile(r"(\d{4})/(\d{1,2})/(\d{1,2})")

    for yr in years:
        url = f"https://www.softbankhawks.co.jp/stadium/event_schedule/{yr}/"
        try:
            page = fetch_text(url)
        except Exception as exc:
            print(f"Skip {url}: {exc}")
            continue

        for m in date_re.finditer(page):
            iso = f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
            chunk = strip_tags(page[m.start() : m.start() + 600])
            lines = [
                line.strip()
                for line in chunk.splitlines()
                if line.strip()
                and line.strip() not in ("イベント", "開演時間", "お問い合わせ")
            ]
            if len(lines) < 2:
                continue
            title = lines[1]
            if len(title) < 2 or title.startswith("202"):
                continue
            key = (iso, title)
            if key in seen:
                continue
            seen.add(key)
            events.append(
                {
                    "id": f"auto-{iso}-{abs(hash(title)) % 100000}",
                    "date": iso,
                    "title": title,
                    "category": "live",
                    "time": "時間未定",
                    "note": "公式サイトより自動取得",
                    "url": url,
                }
            )
    return events


def main() -> None:
    years = [NOW.year, NOW.year + 1]
    events = scrape_dome_events(years)
    payload = {
        "updatedAt": NOW.isoformat(),
        "events": events,
    }
    with open("events.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(events)} events to events.json")


if __name__ == "__main__":
    main()
