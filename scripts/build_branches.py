#!/usr/bin/env python3
"""Generate the per-branch landing pages (title/description/LocalBusiness JSON-LD),
sitemap.xml and robots.txt. Edit BRANCHES below, then run:  python3 scripts/build_branches.py
NAP (name/address/phone) must match the Naver Place / Google listing exactly."""
import json, os, datetime

BASE = "https://seokbeom851106-collab.github.io/pishon/"
ROOT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date.today().isoformat()

# Opening hours are intentionally NOT in JSON-LD: SmartPlace hours differ per branch
# (명덕 24h, 인동 10-22) and the Naver booking slots differ again. Add them once the owner
# confirms one set of hours so Naver / Google / homepage all match.
HOURS_TEXT = "레슨 가능 시간은 네이버 예약에서 실시간으로 확인할 수 있어요"
KAKAO = "https://pf.kakao.com/_FtxksG"
BLOG = "https://blog.naver.com/pishon_music"
SAME_AS_COMMON = [BLOG, "https://www.instagram.com/pishon.music/", KAKAO]

BRANCHES = [
    {
        "slug": "daegu-myeongdeok",
        "name": "비손실용음악학원 대구 명덕점",
        "short": "대구 명덕점",
        "city": "대구",
        "title": "대구 실용음악학원 비손 명덕점 | 대구 보컬·기타·드럼 1:1 레슨",
        "desc": "대구 중구 명덕역 인근 비손실용음악학원 명덕점. 대구에서 보컬학원·기타학원·드럼학원을 찾는 분께 1:1 맞춤 레슨, 실용음악 입시·취미·축가, 녹음 부스와 연습실을 안내합니다. 1회 무료체험.",
        "street": "중앙대로 268, 4층", "locality": "중구", "region": "대구광역시", "postal": "",
        "addr_text": "대구 중구 중앙대로 268, 4층 (남산동)", "near": "명덕역 인근, 남산동·대명동·봉덕동에서 가까워요",
        "tel": "053-716-7123", "tel_intl": "+82-53-716-7123",
        "naver_place": "https://m.place.naver.com/place/1703900922/home",
        "booking": "https://booking.naver.com/booking/12/bizes/1801028",
        "img": "img/br_myeongdeok.jpg",
        "geo": None,
        "areas": "대구 중구·남구·달서구",
    },
    {
        "slug": "gumi-indong",
        "name": "비손실용음악학원 구미 인동점",
        "short": "구미 인동점",
        "city": "구미",
        "title": "구미 실용음악학원 비손 인동점 | 구미 보컬·기타·드럼 1:1 레슨",
        "desc": "구미 인동(인의동) 비손실용음악학원 인동점. 구미에서 보컬학원·기타학원·드럼학원을 찾는 분께 1:1 맞춤 레슨, 실용음악 입시·취미·축가, 24시간 연습실과 녹음 부스를 안내합니다. 1회 무료체험.",
        "street": "여헌로7길 48, 2층", "locality": "구미시", "region": "경상북도", "postal": "",
        "addr_text": "경북 구미시 여헌로7길 48, 2층 (인의동)", "near": "인동·진평·황상동 생활권, 바로 옆 구미 연습실(여헌로7길 46)",
        "tel": "054-474-7123", "tel_intl": "+82-54-474-7123",
        "naver_place": "https://m.place.naver.com/place/1300912216/home",
        "booking": "https://booking.naver.com/booking/6/bizes/1784618",
        "img": "img/br_indong.jpg",
        "geo": None,
        "areas": "구미 인동·진평·옥계·양포",
    },
    {
        "slug": "chilgok-seokjeok",
        "name": "비손실용음악학원 칠곡 석적점",
        "short": "칠곡 석적점",
        "city": "칠곡",
        "title": "칠곡 석적 실용음악학원 비손 석적점 | 보컬·기타·드럼 1:1 레슨",
        "desc": "칠곡군 석적읍 비손실용음악학원 석적점. 구미 인동과 맞닿은 석적·중리에서 보컬·기타·드럼·실용음악 1:1 레슨, 입시·취미·축가 수업을 안내합니다. 1회 무료체험.",
        "street": "석적읍 유학로 61, 2층", "locality": "칠곡군", "region": "경상북도", "postal": "",
        "addr_text": "경북 칠곡군 석적읍 유학로 61, 2층", "near": "석적·중리 생활권, 구미 인동에서 차로 가까워요",
        "tel": "054-971-7123", "tel_intl": "+82-54-971-7123",
        "naver_place": "https://m.place.naver.com/place/742633306/home",
        "booking": "https://booking.naver.com/booking/6/bizes/1802847",
        "img": "img/br_seokjeok.jpg",
        "geo": None,
        "areas": "칠곡 석적·북삼, 구미 인동 인근",
    },
]


def subjects(b):
    c = b["city"]
    return [
        ("vocal", "보컬", "img/sub_vocal.jpg",
         f"{c}에서 보컬 레슨을 찾는다면, 호흡·발성부터 시작해 내 음색에 맞는 곡 해석까지 1:1로 지도합니다. "
         "레슨 곡은 녹음 부스에서 직접 녹음해 듣고 고치는 방식이라 변화가 눈에 보여요. 취미, 축가, 오디션, 실용음악과 입시 모두 가능합니다."),
        ("guitar", "기타 · 베이스", "img/sub_guitar.jpg",
         f"통기타 코드 반주부터 일렉기타 솔로, 베이스 그루브까지 {b['short']}에서 배울 수 있어요. "
         "처음 기타를 잡는 성인 취미반부터 밴드 합주, 입시 실기 준비까지 수준에 맞춰 진도를 정합니다."),
        ("drum", "드럼", "img/sub_drum.jpg",
         f"{c} 드럼 레슨은 기본 스트로크와 리듬 패턴부터 좋아하는 곡 카피, 합주까지 단계별로 진행합니다. "
         "어린이·학생·성인 모두 1:1로 수업하고, 수강생은 연습실에서 자유롭게 연습할 수 있어요."),
        ("practical", "실용음악 입시 · 취미", "img/sub_exam.jpg",
         f"보컬·기타·베이스·드럼·피아노·작곡/미디까지, {b['short']}은 실용음악 전 과목을 한 곳에서 배울 수 있는 실용음악학원입니다. "
         "실용음악과·예고 입시반은 모의 테스트와 레슨 기록으로 약점을 관리하고, 취미반은 퇴근 후 1시간으로 시작할 수 있어요."),
    ]


def jsonld(b):
    d = {
        "@context": "https://schema.org",
        "@type": ["MusicSchool", "LocalBusiness"],
        "@id": BASE + b["slug"] + "/#school",
        "name": b["name"],
        "url": BASE + b["slug"] + "/",
        "image": BASE + b["img"],
        "logo": BASE + "img/logo.png",
        "telephone": b["tel_intl"],
        "address": {"@type": "PostalAddress", "streetAddress": b["street"], "addressLocality": b["locality"],
                    "addressRegion": b["region"], "addressCountry": "KR"},
        "areaServed": b["areas"],
        "sameAs": [b["naver_place"]] + SAME_AS_COMMON,
        "parentOrganization": {"@type": "Organization", "name": "비손실용음악학원", "url": BASE},
        "potentialAction": {"@type": "ReserveAction", "target": b["booking"]},
    }
    if b["postal"]:
        d["address"]["postalCode"] = b["postal"]
    if b["geo"]:
        d["geo"] = {"@type": "GeoCoordinates", "latitude": b["geo"][0], "longitude": b["geo"][1]}
    return json.dumps(d, ensure_ascii=False, indent=1)


def page(b):
    others = [o for o in BRANCHES if o is not b]
    subj = "\n".join(
        f'''      <article id="{k}" class="bsub"><img src="../{img}" alt="{b['short']} {t} 레슨" loading="lazy"><div><h3>{b['city']} {t} 레슨</h3><p>{txt}</p></div></article>'''
        for k, t, img, txt in subjects(b))
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{b['title']}</title>
<meta name="description" content="{b['desc']}">
<link rel="canonical" href="{BASE}{b['slug']}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{b['title']}">
<meta property="og:description" content="{b['desc']}">
<meta property="og:image" content="{BASE}{b['img']}">
<meta property="og:url" content="{BASE}{b['slug']}/">
<link rel="icon" href="../img/logo.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="../assets/style.css">
<script type="application/ld+json">
{jsonld(b)}
</script>
</head>
<body>
<header class="hd">
  <div class="wrap">
    <a href="../" class="logo"><img src="../img/logo.png" alt=""><span><b>비손</b>실용음악학원<small>PISHON PRACTICAL MUSIC ACADEMY</small></span></a>
    <nav class="gnb">
      <a href="#vocal">보컬</a><a href="#guitar">기타</a><a href="#drum">드럼</a><a href="#practical">실용음악</a><a href="#info">오시는 길</a>
    </nav>
    <a class="btn-gold" href="{b['booking']}" target="_blank" rel="noopener">무료체험 예약</a>
    <button class="menu" aria-label="메뉴 열기"><i></i><i></i><i></i></button>
  </div>
</header>

<section class="bhero" style="background-image:url(../{b['img']})">
  <div class="wrap">
    <p class="eyebrow">PISHON · {b['short'].upper()}</p>
    <h1>{b['name']}</h1>
    <p class="sub">{b['city']} 보컬 · 기타 · 드럼 · 실용음악 1:1 맞춤 레슨<br>{b['addr_text']}</p>
    <div class="cta"><a class="btn-gold" href="{b['booking']}" target="_blank" rel="noopener">1회 무료체험 예약</a><a class="btn-line" href="tel:{b['tel']}">{b['tel']}</a></div>
  </div>
</section>

<section class="sec cream">
  <div class="wrap">
    <div class="sec-hd"><p class="eyebrow">LESSONS</p><h2>{b['short']}에서 배울 수 있는 수업</h2></div>
    <div class="bsubs">
{subj}
    </div>
  </div>
</section>

<section id="info" class="sec">
  <div class="wrap binfo">
    <div>
      <div class="sec-hd"><p class="eyebrow">LOCATION</p><h2>오시는 길 · 상담</h2></div>
      <dl>
        <dt>주소</dt><dd>{b['addr_text']}<br><small>{b['near']}</small></dd>
        <dt>전화</dt><dd><a href="tel:{b['tel']}">{b['tel']}</a></dd>
        <dt>레슨 시간</dt><dd>{HOURS_TEXT}</dd>
        <dt>시설</dt><dd>1:1 레슨실 · 방음 녹음 부스(아이맥·로직프로) · 수강생 연습실</dd>
      </dl>
      <div class="cta"><a class="btn-gold sm" href="{b['booking']}" target="_blank" rel="noopener">네이버 예약</a> <a class="btn-dark sm" href="{b['naver_place']}" target="_blank" rel="noopener">네이버 플레이스</a> <a class="btn-dark sm" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
    </div>
    <div class="others">
      <p class="eyebrow">OTHER BRANCHES</p>
      {''.join(f'<a href="../{o["slug"]}/"><b>{o["short"]}</b><span>{o["addr_text"]} · {o["tel"]}</span></a>' for o in others)}
      <a href="{BLOG}" target="_blank" rel="noopener"><b>블로그</b><span>레슨 후기 · 실용음악 칼럼 · 합격 소식</span></a>
    </div>
  </div>
</section>

<footer class="ft">
  <div class="wrap">
    <div>
      <p class="name">{b['name']}</p>
      <p>{b['addr_text']} · {b['tel']}</p>
      <p class="copy">Copyright © 2026 비손실용음악학원. All Rights Reserved.</p>
    </div>
    <nav><a href="../">홈</a><a href="{BLOG}" target="_blank" rel="noopener">블로그</a><a href="{KAKAO}" target="_blank" rel="noopener">카카오톡</a></nav>
  </div>
</footer>
<a class="float-kakao" href="{KAKAO}" target="_blank" rel="noopener" aria-label="카카오톡 상담">💬 카톡 상담</a>
<script>document.querySelector('.menu').onclick=function(){{document.querySelector('.gnb').classList.toggle('open')}};</script>
</body>
</html>
'''


def main():
    for b in BRANCHES:
        d = os.path.join(ROOT, b["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(page(b))
    urls = [BASE] + [BASE + b["slug"] + "/" for b in BRANCHES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    main()
