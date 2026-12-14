#!/usr/bin/env python3
"""Pull the latest posts from the Naver blog RSS into data/posts.json.

Run at build time (GitHub Actions, a few times a day) so the static homepage
always shows fresh 학원 소식 / 합격 소식 / 실용음악 칼럼 without any server.
"""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

RSS = "https://rss.blog.naver.com/pishon_music.xml"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "posts.json")

COLUMN = {"보컬", "드럼", "기타/베이스", "작곡/미디", "장비"}
PASS = {"★입시 합격 소식"}
NEWS = {"학원소식", "레슨 영상", "수강 신청", "수강 과목", "학원 소개", "공지사항"}


def clean(url):
    if not url:
        return ""
    url = url.replace("http://", "https://").replace("blogthumb.pstatic.net", "postfiles.pstatic.net")
    return re.sub(r"\?type=\w+", "", url) + "?type=w580"


def main():
    req = urllib.request.Request(RSS, headers={"User-Agent": "Mozilla/5.0"})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
    out = {"column": [], "pass": [], "news": []}
    for it in root.iter("item"):
        cat = (it.findtext("category") or "").strip()
        desc = it.findtext("description") or ""
        img = re.search(r'<img[^>]+src="([^"]+)"', desc)
        text = re.sub(r"<[^>]+>", " ", desc)
        text = re.sub(r"\s+", " ", text).strip()
        link = (it.findtext("link") or "").split("?")[0]
        d = parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y.%m.%d")
        p = {"title": (it.findtext("title") or "").strip(), "cat": cat, "link": link,
             "date": d, "img": clean(img.group(1)) if img else "", "summary": text[:90]}
        key = "column" if cat in COLUMN else "pass" if cat in PASS else "news" if cat in NEWS else None
        if key:
            out[key].append(p)
    out = {"column": out["column"][:6], "pass": out["pass"][:8], "news": out["news"][:6]}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in out.items()})


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # keep the previous posts.json if the feed is down
        print("fetch failed, keeping old data:", e, file=sys.stderr)
