"""Build the Chan & Co concept site (no dependencies).

    python3 _build/pages.py && python3 _build/fonts.py

English at /, Traditional Chinese (Hong Kong wording) at /zh/.
Every string is written as L(english, chinese). Facts and their sources: README.md.
"""
import json
import os

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
V = "6"  # cache-bust: bump on every CSS/JS change

LANG = "en"


def L(en, zh):
    return en if LANG == "en" else zh


# ------------------------------------------------------------------ facts (sources in README)
NAME = "Chan &amp; Co"
PHONE = "020 7438 2021"
TEL = "+442074382021"
EMAIL = "john@chanandco.com"
OFFICIAL = "https://www.chanandco.com/"
UXC = "https://ux-circles.com/professionals"
BASE = "https://uxcircles.github.io/chanandco/"
AUDIT_REG = "https://www.auditregister.org.uk/"
HOME = [-0.12610, 51.50830]  # Golden Cross House, 8 Duncannon Street (OpenStreetMap)
ROUTES = json.load(open(os.path.join(BUILD, "routes.json")))

LANGS = [("en", "", "English", "en-GB"), ("zh", "zh/", "繁體中文", "zh-Hant-HK")]
HTML_LANG = {"en": "en-GB", "zh": "zh-Hant-HK"}


def wedge(cls="wedge", label=None):
    """The signature: Golden Cross House, the stone wedge between the Strand and Duncannon Street."""
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 100 64" {aria}><path d="M2 32 98 3v58Z"/></svg>'


def address(br=False):
    sep = "<br>" if br else ", "
    return L(f"Golden Cross House{sep}8 Duncannon Street{sep}London WC2N 4JF",
             f"London WC2N 4JF{sep}8 Duncannon Street{sep}Golden Cross House")


def img(name, alt, w, h, cls="", lazy=True, prefix="", sizes=None):
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{prefix}assets/img/{name}.webp" alt="{alt}" width="{w}" height="{h}"{load}>'


# ------------------------------------------------------------------ shared pieces
def head(prefix, slug, title, desc):
    s = "" if slug == "index.html" else slug
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{d}{s}">\n' for _, d, _, h in LANGS)
    zh_pre = ""
    if LANG == "zh":
        zh_pre = f'<link rel="preload" href="{prefix}assets/fonts/noto-serif-tc-700.woff2" as="font" type="font/woff2" crossorigin>\n'
    return f'''<!doctype html>
<html lang="{HTML_LANG[LANG]}" class="l-{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
{alts}<link rel="alternate" hreflang="x-default" href="{BASE}{s}">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#1f3d36">
<link rel="preload" href="{prefix}assets/fonts/marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/source-sans-3.woff2" as="font" type="font/woff2" crossorigin>
{zh_pre}<link rel="stylesheet" href="{prefix}assets/site.css?v={V}">
<script defer src="{prefix}assets/site.js?v={V}"></script>
</head>
'''


def nav_items():
    return [
        ("services.html", L("Services", "服務")),
        ("index.html#estimate", L("Sole trader or Ltd?", "自僱定開公司？")),
        ("contact.html", L("Visit &amp; contact", "到訪及聯絡")),
    ]


def lang_links(prefix, slug, cls):
    target = "" if slug == "index.html" else slug
    out = []
    for code, d, label, h in LANGS:
        cur = ' aria-current="true"' if code == LANG else ""
        out.append(f'<a href="{prefix}{d}{target}" lang="{h}" hreflang="{h}"{cur}>{label}</a>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def concept_bar():
    if LANG == "en":
        return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">Concept</span><span class="concept-long">Redesign concept. Not the <a href="{OFFICIAL}" target="_blank" rel="noopener">official {NAME} website</a>.</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''
    return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念設計展示，並非<a href="{OFFICIAL}" target="_blank" rel="noopener">{NAME}官方網站</a>。</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">設計：</span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''


def concept_note():
    if LANG == "en":
        return f'<p class="concept-note">Unofficial redesign concept by <a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    return f'<p class="concept-note">非官方概念設計：<a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'


def header(prefix, pg, slug):
    links = "".join(
        f'<a href="{pg}{h}"{" aria-current=page" if h == slug else ""}>{t}</a>' for h, t in nav_items()
    )
    return f'''<body>
<a class="skip" href="#main">{L("Skip to content", "跳至內容")}</a>
{concept_bar()}
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{pg}index.html" aria-label="{L('Chan &amp; Co, home', 'Chan &amp; Co 主頁')}">
      {wedge("brand-mark")}
      <span class="brand-name">Chan <span class="amp">&amp;</span> Co</span>
    </a>
    <nav class="nav" aria-label="{L('Main', '主選單')}">{links}</nav>
    {lang_links(prefix, slug, "langs")}
    <a class="head-call" href="tel:{TEL}"><span class="sr">{L("Call", "致電")} </span>{PHONE}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{L("Menu", "選單")}</button>
  </div>
  <div class="menu" id="menu" hidden>
    <nav class="wrap" aria-label="{L('Menu', '選單')}">
      {links}
      <a href="tel:{TEL}">{L("Call", "致電")} {PHONE}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      {lang_links(prefix, slug, "menu-langs")}
    </nav>
  </div>
</header>
<main id="main">
'''


def footer(prefix, pg, slug):
    return f'''</main>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-name">{wedge("foot-mark")} Chan &amp; Co</p>
      <p>{L("Chartered Certified Accountants and Statutory Auditors", "特許公認會計師及法定核數師")}<br>{address(True)}</p>
      <p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <p>{L('John Chan FCCA is a statutory auditor registered through ACCA. Check the <a href="' + AUDIT_REG + '" target="_blank" rel="noopener">public audit register</a>.',
            'John Chan FCCA 為經 ACCA 註冊的法定核數師，可在<a href="' + AUDIT_REG + '" target="_blank" rel="noopener">公開核數師名冊</a>查閱。')}</p>
      <p>{L("Figures on this site are general estimates, not tax advice.", "本網站的數字只屬一般估算，並非稅務意見。")}</p>
      <p>{L("Photos: David Howard, Robert Lamb, N Chadwick, Chris Downer, Robin Sones (geograph.org.uk) and Freepenguin (Wikimedia Commons), CC BY-SA.", "相片：David Howard、Robert Lamb、N Chadwick、Chris Downer、Robin Sones（geograph.org.uk）及 Freepenguin（Wikimedia Commons），CC BY-SA 授權。")}</p>
    </div>
    <div class="foot-links">
      <a href="{pg}services.html">{L("Services", "服務")}</a>
      <a href="{pg}contact.html">{L("Visit &amp; contact", "到訪及聯絡")}</a>
      <a href="{pg}privacy.html">{L("Privacy notice", "私隱聲明")}</a>
      <a href="{pg}accessibility.html">{L("Accessibility", "無障礙聲明")}</a>
      {lang_links(prefix, slug, "foot-langs")}
    </div>
  </div>
  <div class="wrap foot-concept">
    {concept_note()}
  </div>
</footer>
<nav class="mbar" aria-label="{L('Quick actions', '快速聯絡')}">
  <a href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>{L("Call", "致電")}</a>
  <a href="mailto:{EMAIL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 6 9-6"/></svg>{L("Email", "電郵")}</a>
  <a href="{pg}contact.html#visit" class="mbar-main">{wedge("mbar-wedge")}{L("Find us", "怎樣來")}</a>
</nav>
</body>
</html>
'''


# ------------------------------------------------------------------ content
def services():
    return [
    ("start-up", L("Business start-up", "創業"),
     L("Sole trader, partnership or limited company: the set-up, the registrations and a first-year plan.",
       "自僱、合夥定有限公司：成立、各項登記，及第一年的計劃。"),
     [L("Choosing a structure", "選擇營運架構"), L("Company formation and HMRC registrations", "成立公司及向 HMRC 登記"),
      L("Cash-flow forecasts and business plans for the bank", "為銀行準備現金流預測及業務計劃"), L("Bookkeeping set-up from day one", "由第一天起建立簿記")]),
    ("compliance", L("Audit &amp; compliance", "審計及合規"),
     L("Statutory audits, annual accounts and the returns that keep a company in good standing.",
       "法定審計、年度賬目，以及令公司保持良好狀態的各項申報。"),
     [L("Statutory audits", "法定審計"), L("Annual accounts", "年度賬目"), L("Company secretarial work", "公司秘書工作"),
      L("Payroll procedures", "薪酬處理"), L("Tax returns", "報稅表"), L("Grant claims", "資助申請")]),
    ("tax", L("Taxation", "稅務"),
     L("Corporate and personal tax, planned ahead so the bill is never the first you hear of it.",
       "公司及個人稅務，提早規劃，稅單不會突如其來。"),
     [L("Corporation tax", "公司稅"), L("Self Assessment and personal tax", "自我評稅及個人稅"),
      L("Tax planning before you act, not after", "行動之前先作稅務規劃"), L("Support during HMRC enquiries", "HMRC 查詢期間的支援")]),
    ("support", L("Management accounts", "管理賬目"),
     L("Monthly or quarterly figures you can run the business on, and help when the bank asks for them.",
       "每月或每季的數字，助你經營生意；銀行要資料時，也有人幫你準備。"),
     [L("Monthly or quarterly management accounts", "每月或每季管理賬目"), L("Budgets against actual figures", "預算與實際數字比較"),
      L("Liaising with banks and lenders", "與銀行及貸款機構聯絡")]),
    ("systems", L("Systems advice", "會計系統顧問"),
     L("Choosing accounting software, installing it and training the people who will use it.",
       "揀選會計軟件、安裝，並培訓使用的同事。"),
     [L("Choosing the right software", "揀選合適軟件"), L("Installation and set-up", "安裝及設定"),
      L("Training your staff", "培訓員工"), L("Getting more out of the system you already have", "善用現有系統")]),
    ("pensions", L("Investments &amp; pensions", "投資及退休金"),
     L("We don't sell financial products. We introduce you to an independent adviser we know.",
       "我們不銷售任何金融產品，只會為你轉介相熟的獨立理財顧問。"),
     [L("Pension schemes and auto-enrolment", "退休金計劃及自動加入"), L("Life assurance", "人壽保險"),
      L("ISAs and investments", "ISA 及投資"), L("Retirement planning", "退休規劃")]),
    ]


def services_grid(pg):
    cards = "".join(
        f'''<li class="svc"><a href="{pg}services.html#{sid}"><span class="svc-n">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></a></li>'''
        for i, (sid, t, d, _) in enumerate(services())
    )
    return f'<ul class="svc-grid">{cards}</ul>'


def hero(prefix):
    return f'''<section class="hero" aria-labelledby="hero-h">
  <figure class="hero-fig">
    <picture>
      <source media="(max-width: 700px)" srcset="{prefix}assets/img/golden-cross-house-tall.webp">
      {img("golden-cross-house", L("The rounded stone corner of Golden Cross House, seen from the Strand, with Duncannon Street running past it towards Trafalgar Square", "從 Strand 望向 Golden Cross House 的弧形石砌轉角，旁邊的 Duncannon Street 通往特拉法加廣場"), 1024, 643, "hero-img", lazy=False, prefix=prefix)}
    </picture>
    <ol class="tags" aria-label="{L('What you can see in the photo', '相片標示')}">
      <li class="tag tag-us"><span>{wedge("tag-wedge")}{L("Chan &amp; Co is in here", "Chan &amp; Co 在這裡")}</span></li>
      <li class="tag tag-dun"><span>Duncannon Street</span></li>
      <li class="tag tag-strand"><span>Strand</span></li>
      <li class="tag tag-sq"><span>{L("Trafalgar Square", "特拉法加廣場")}</span></li>
    </ol>
    <figcaption class="credit"><small>{L("Photo", "相片")}: David Howard, geograph.org.uk, CC BY-SA 2.0</small></figcaption>
  </figure>
  <div class="hero-text wrap">
    <h1 id="hero-h">{L("The accountants in the stone triangle at Charing Cross", "查令十字，<br>三角石樓裡的會計師")}</h1>
    <p class="hero-lede">{L("Accounts, tax and audit for London companies and the people who run them. John Chan FCCA, at Golden Cross House since 1997.",
                            "倫敦公司及東主的賬目、稅務及審計。John Chan FCCA 主理，1997 年起在此執業。")}</p>
    <div class="hero-cta">
      <a class="btn btn-gilt" href="tel:{TEL}">{L("Call", "致電")} {PHONE}</a>
      <a class="btn btn-line" href="mailto:{EMAIL}">{L("Email John", "電郵 John")}</a>
    </div>
  </div>
</section>
'''


def estimator():
    return f'''<section class="est" id="estimate" aria-labelledby="est-h">
  <div class="wrap est-in">
    <div class="est-copy">
      <h2 id="est-h">{L("Sole trader or limited company?", "做自僱，定開有限公司？")}</h2>
      <p>{L("Type a year's profit and compare what you keep under each, on 2026/27 rates in England.",
            "輸入一年利潤，比較兩種方式在 2026/27 年度（英格蘭稅率）各自可留下多少。")}</p>
      <form class="est-form" novalidate>
        <label for="profit">{L("Profit before tax, per year", "全年除稅前利潤")}</label>
        <div class="money"><span aria-hidden="true">£</span><input id="profit" name="profit" inputmode="numeric" autocomplete="off" value="60,000" aria-describedby="est-note"></div>
        <div class="chips" role="group" aria-label="{L('Examples', '例子')}">
          <button type="button" data-v="30000">£30k</button><button type="button" data-v="60000">£60k</button><button type="button" data-v="100000">£100k</button><button type="button" data-v="150000">£150k</button>
        </div>
      </form>
    </div>
    <div class="est-out" aria-live="polite">
      <div class="col" id="col-st">
        <h3>{L("Sole trader", "自僱")}</h3>
        <p class="keep" id="keep-st">–</p>
        <dl id="dl-st"></dl>
      </div>
      <div class="col" id="col-ltd">
        <h3>{L("Limited company", "有限公司")}</h3>
        <p class="keep" id="keep-ltd">–</p>
        <dl id="dl-ltd"></dl>
      </div>
      <p class="verdict" id="verdict"></p>
    </div>
  </div>
  <p class="wrap est-note" id="est-note">{L("An estimate, not advice. Assumes no other income, a £12,570 director's salary with the rest paid as dividends, and no company running costs. Scotland's income tax differs.",
                                         "只屬估算，並非建議。假設沒有其他收入；董事薪金 £12,570，其餘全數以股息派發；未計公司營運開支。蘇格蘭的入息稅不同。")}</p>
</section>
'''


def map_block(prefix):
    data = {
        "home": HOME,
        "mark": prefix + "assets/img/pin.svg",
        "label": "Chan &amp; Co",
        "routes": [
            {"name": n if LANG == "en" else r["zh"], "short": n.replace(" Square", " Sq") if LANG == "en" else r["zh"], "start": r["start"], "min": r["min"], "coords": r["coords"]}
            for n, r in ROUTES.items()
        ],
    }
    walks = "".join(
        f'<li><span class="w-min">{r["min"]}<small>{L("min", "分鐘")}</small></span>{n if LANG == "en" else r["zh"]}<span class="w-m">{r["dist"]} m</span></li>'
        for n, r in ROUTES.items()
    )
    return f'''<div class="map-wrap">
  <div class="map" id="map" data-js="{prefix}assets/vendor/maplibre/maplibre-gl.js" data-css="{prefix}assets/vendor/maplibre/maplibre-gl.css" data-map="{prefix}assets/map.js?v={V}">
    <img class="map-sketch" src="{prefix}assets/img/map-sketch.svg" alt="{L('Sketch map: Golden Cross House sits between the Strand and Duncannon Street, east of Trafalgar Square and next to Charing Cross station', '簡圖：Golden Cross House 位於 Strand 與 Duncannon Street 之間，特拉法加廣場以東、查令十字站旁')}" width="800" height="560" loading="lazy">
  </div>
  <script type="application/json" id="map-data">{json.dumps(data, ensure_ascii=False)}</script>
  <ul class="walks" aria-label="{L('Walking times', '步行時間')}">{walks}</ul>
</div>'''


def home(prefix, pg):
    return hero(prefix) + f'''
<section class="sec svc-sec" aria-labelledby="svc-h">
  <div class="wrap svc-layout">
    <div class="svc-side">
      <h2 id="svc-h">{L("Six things we do from Duncannon Street", "我們在 Duncannon Street 做的六件事")}</h2>
      <figure class="side-photo">
        {img("phone-box-gallery", L("A red telephone box on Duncannon Street, with the National Gallery behind", "Duncannon Street 上的紅色電話亭，後面是國家美術館"), 480, 600, prefix=prefix)}
        <figcaption>{L("Duncannon Street, outside the office", "辦公室外的 Duncannon Street")}</figcaption>
      </figure>
    </div>
    {services_grid(pg)}
  </div>
</section>

<figure class="band">
  {img("duncannon-street", L("Duncannon Street on a sunny day, with St Martin-in-the-Fields and a black telephone box", "陽光下的 Duncannon Street，St Martin-in-the-Fields 教堂及一座黑色電話亭"), 1600, 900, prefix=prefix)}
  <figcaption class="wrap">{L("Duncannon Street: our side of the triangle", "Duncannon Street：三角樓的這一邊")}</figcaption>
</figure>
''' + estimator() + f'''
<section class="sec about" aria-labelledby="about-h">
  <div class="wrap about-in">
    <div class="about-year" aria-hidden="true">1997</div>
    <div class="about-copy">
      <h2 id="about-h">{L("One practice at one address", "一間事務所，一個地址")}</h2>
      <p>{L("Chan &amp; Co is a firm of Chartered Certified Accountants and statutory auditors, run by John Chan FCCA. It works for businesses of many kinds and for individuals.",
            "Chan &amp; Co 是特許公認會計師及法定核數師事務所，由 John Chan FCCA 主理，客戶包括各行各業的企業及個人。")}</p>
      <ul class="facts">
        <li><strong>FCCA</strong>{L("Fellow of ACCA", "ACCA 資深會員")}</li>
        <li><strong>{L("Audit", "審計")}</strong>{L("Registered statutory auditor", "註冊法定核數師")}</li>
        <li><strong>WC2N</strong>{L("Two minutes from Charing Cross", "距查令十字站兩分鐘")}</li>
      </ul>
      <p class="sectors"><span>{L("Clients include", "客戶行業")}</span>{L("Catering · The professions · Service businesses · Construction · Manufacturing · Retail", "餐飲 · 專業人士 · 服務業 · 建築業 · 製造業 · 零售業")}</p>
    </div>
    <figure class="about-photo">
      {img("golden-cross-trafalgar", L("The long stone front of Golden Cross House, seen from Trafalgar Square", "從特拉法加廣場望向 Golden Cross House 的長長石砌外牆"), 1024, 683, prefix=prefix)}
    </figure>
  </div>
</section>

<section class="sec visit" aria-labelledby="visit-h">
  <div class="wrap">
    <h2 id="visit-h">{L("Come to the triangle", "來三角樓找我們")}</h2>
    <p class="intro">{L("Golden Cross House faces Trafalgar Square, with its address on Duncannon Street.", "Golden Cross House 面向特拉法加廣場，地址在 Duncannon Street。")}</p>
    <div class="visit-grid">
      {map_block(prefix)}
      <figure class="visit-photo">
        {img("golden-cross-house-close", L("Golden Cross House: arched windows, iron balconies and Portland stone", "Golden Cross House：拱形窗、鐵欄露台及波特蘭石外牆"), 685, 856, prefix=prefix)}
        <figcaption>{address()}</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="call" aria-labelledby="call-h">
  <div class="wrap call-in">
    <figure class="call-photo">
      {img("phone-boxes-night", L("A row of red telephone boxes on Duncannon Street at night", "夜裡 Duncannon Street 上的一排紅色電話亭"), 384, 480, prefix=prefix)}
    </figure>
    <div class="call-copy">
      <h2 id="call-h">{L("Ring the office", "打個電話來")}</h2>
      <p>{L("Tell John what you need and he'll explain how the firm can help.", "告訴 John 你需要甚麼，他會說明事務所可以怎樣幫你。")}</p>
      <p class="call-num"><a href="tel:{TEL}">{PHONE}</a></p>
      <p><a class="btn btn-line-light" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
</section>
'''


def services_page(prefix, pg):
    blocks = ""
    for i, (sid, t, d, items) in enumerate(services()):
        lis = "".join(f"<li>{x}</li>" for x in items)
        blocks += f'''<section class="svc-block" id="{sid}" aria-labelledby="h-{sid}">
  <span class="svc-n">{i + 1:02d}</span>
  <div><h2 id="h-{sid}">{t}</h2><p>{d}</p></div>
  <ul class="ticks">{lis}</ul>
</section>
'''
    return f'''<section class="page-head">
  <div class="wrap">
    <h1>{L("Services", "服務")}</h1>
    <p>{L("Six services for businesses and individuals, from Golden Cross House at Charing Cross.",
          "為企業及個人提供的六項服務，全在查令十字 Golden Cross House 辦理。")}</p>
  </div>
</section>
<div class="wrap svc-page">
  {blocks}
</div>
<figure class="band band-short">
  {img("duncannon-trafalgar", L("Duncannon Street looking towards Trafalgar Square", "沿 Duncannon Street 望向特拉法加廣場"), 1600, 900, prefix=prefix)}
</figure>
<section class="sec">
  <div class="wrap cta-row">
    <h2>{L("Not sure which one you need?", "不肯定需要哪一項？")}</h2>
    <a class="btn btn-gilt" href="tel:{TEL}">{L("Call", "致電")} {PHONE}</a>
    <a class="btn btn-line" href="{pg}contact.html#write">{L("Send a message", "留言")}</a>
  </div>
</section>
'''


def contact_page(prefix, pg):
    opts = "".join(f"<option>{t}</option>" for _, t, _, _ in services())
    return f'''<section class="page-head">
  <div class="wrap">
    <h1>{L("Visit &amp; contact", "到訪及聯絡")}</h1>
    <p>{address()}</p>
    <p class="big-num"><a href="tel:{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>
<section class="sec visit" id="visit" aria-labelledby="visit-h">
  <div class="wrap">
    <h2 id="visit-h">{L("Finding the triangle", "怎樣找到三角樓")}</h2>
    <p class="intro">{L("Golden Cross House is the stone wedge between the Strand and Duncannon Street. Please call before you come so John is in.", "Golden Cross House 是 Strand 與 Duncannon Street 之間的楔形石樓。來之前請先致電，確保 John 在辦公室。")}</p>
    <div class="visit-grid">
      {map_block(prefix)}
      <figure class="visit-photo">
        {img("golden-cross-house-close", L("Golden Cross House: arched windows, iron balconies and Portland stone", "Golden Cross House：拱形窗、鐵欄露台及波特蘭石外牆"), 685, 856, prefix=prefix)}
        <figcaption>{L("8 Duncannon Street", "8 Duncannon Street")}</figcaption>
      </figure>
    </div>
  </div>
</section>
<section class="sec write" id="write" aria-labelledby="write-h">
  <div class="wrap write-in">
    <div>
      <h2 id="write-h">{L("Send John a message", "留言給 John")}</h2>
      <p>{L("This opens your email app with the message filled in. Nothing is stored on this website.", "按下後會開啟你的電郵程式並填好內容。本網站不會儲存任何資料。")}</p>
    </div>
    <form class="form" id="msg-form" novalidate>
      <div class="f"><label for="f-name">{L("Your name", "姓名")}</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="f"><label for="f-phone">{L("Phone", "電話")}</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="f"><label for="f-topic">{L("What it's about", "事項")}</label><select id="f-topic" name="topic">{opts}<option>{L("Something else", "其他")}</option></select></div>
      <div class="f f-wide"><label for="f-msg">{L("Message", "內容")}</label><textarea id="f-msg" name="msg" rows="5" required></textarea></div>
      <p class="f-err" id="f-err" role="alert" hidden>{L("Please add your name and a message.", "請填寫姓名及內容。")}</p>
      <button class="btn btn-gilt" type="submit">{L("Open in my email app", "用電郵程式發送")}</button>
    </form>
  </div>
</section>
'''


def text_page(title, paras):
    body = "".join(f"<h2>{h}</h2><p>{p}</p>" if h else f"<p>{p}</p>" for h, p in paras)
    return f'''<section class="page-head"><div class="wrap"><h1>{title}</h1></div></section>
<div class="wrap prose">{body}</div>
'''


def privacy():
    return text_page(L("Privacy notice", "私隱聲明"), [
        (None, L("Draft for Chan &amp; Co to review. It describes how a small accountancy practice typically handles personal data.",
                 "此為草稿，需由 Chan &amp; Co 審閱。內容說明一般小型會計師事務所如何處理個人資料。")),
        (L("Who we are", "我們是誰"), L(f"Chan &amp; Co, Golden Cross House, 8 Duncannon Street, London WC2N 4JF. Contact: {EMAIL}.",
                                        f"Chan &amp; Co，地址 Golden Cross House, 8 Duncannon Street, London WC2N 4JF。聯絡：{EMAIL}。")),
        (L("What we collect", "收集甚麼資料"), L("The details you give us to do the work: names, contact details, financial records, tax references and identity documents needed for anti-money-laundering checks.",
                                                "為完成工作所需、由你提供的資料：姓名、聯絡方法、財務紀錄、稅務編號，以及反洗黑錢核查所需的身份文件。")),
        (L("Why", "用途"), L("To prepare accounts and returns, to meet our legal duties (including money-laundering regulations and professional rules) and to answer your questions.",
                             "用於編製賬目及報稅表、履行法律責任（包括反洗黑錢規例及專業守則），以及回覆你的查詢。")),
        (L("How long", "保存多久"), L("Normally six years after the end of our engagement, longer where the law requires it.",
                                     "一般在委聘結束後保存六年，法律另有規定者除外。")),
        (L("This website", "本網站"), L("This concept site has no forms that send data, no cookies and no analytics. The contact form only opens your own email app.",
                                       "本概念網站沒有傳送資料的表格、沒有 cookies，也沒有分析工具。聯絡表格只會開啟你自己的電郵程式。")),
        (L("Your rights", "你的權利"), L('You can ask for a copy of your data, ask us to correct it, or complain to the <a href="https://ico.org.uk/" target="_blank" rel="noopener">Information Commissioner\'s Office</a>.',
                                         '你可要求查閱或更正你的資料，亦可向<a href="https://ico.org.uk/" target="_blank" rel="noopener">資訊專員辦公室（ICO）</a>投訴。')),
    ])


def accessibility():
    return text_page(L("Accessibility", "無障礙聲明"), [
        (None, L("We want everyone to be able to use this site. It aims to meet WCAG 2.2 level AA.",
                 "我們希望每個人都能使用本網站，目標是符合 WCAG 2.2 AA 級標準。")),
        (L("What works", "已做到的"), L("Text can be enlarged to 200%, every page works with a keyboard, images have descriptions, colours meet AA contrast and animation stops if your device asks for reduced motion.",
                                       "文字可放大至 200%；所有頁面可用鍵盤操作；圖片附有描述；顏色對比符合 AA 標準；若裝置要求減少動態效果，動畫會停止。")),
        (L("Known limits", "已知限制"), L("The interactive map needs JavaScript; the sketch map and walking times underneath give the same directions.",
                                         "互動地圖需要 JavaScript；下方的簡圖及步行時間提供相同的路線資料。")),
        (L("Tell us", "告訴我們"), L(f'If something doesn\'t work for you, call <a href="tel:{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.',
                                    f'如有任何地方不便使用，請致電 <a href="tel:{TEL}">{PHONE}</a> 或電郵 <a href="mailto:{EMAIL}">{EMAIL}</a>。')),
    ])


def notfound(pg):
    return f'''<section class="nf">
  <div class="wrap">
    {wedge("nf-wedge")}
    <h1>{L("This page isn't in the triangle", "這一頁不在三角樓裡")}</h1>
    <p>{L("It may have moved. The office hasn't: Golden Cross House, 8 Duncannon Street.", "頁面可能已搬走，但辦公室沒有：Golden Cross House, 8 Duncannon Street。")}</p>
    <p><a class="btn btn-gilt" href="{pg}index.html">{L("Back to the home page", "返回主頁")}</a></p>
  </div>
</section>
'''


# ------------------------------------------------------------------ write
def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)


def build():
    global LANG
    for code, d, _, _ in LANGS:
        LANG = code
        prefix = "../" if d else ""
        pages = {
            "index.html": (L("Chan &amp; Co · Accountants at Charing Cross, London", "Chan &amp; Co · 倫敦查令十字會計師樓"),
                           L("Chartered Certified Accountants and statutory auditors at Golden Cross House, Charing Cross, since 1997.", "特許公認會計師及法定核數師，1997 年起在查令十字 Golden Cross House 執業。"),
                           home(prefix, "")),
            "services.html": (L("Services · Chan &amp; Co", "服務 · Chan &amp; Co"), L("Start-up, audit, tax, management accounts, systems advice and pensions introductions.", "創業、審計、稅務、管理賬目、會計系統及退休金轉介。"), services_page(prefix, "")),
            "contact.html": (L("Visit &amp; contact · Chan &amp; Co", "到訪及聯絡 · Chan &amp; Co"), L("Golden Cross House, 8 Duncannon Street, London WC2N 4JF. 020 7438 2021.", "Golden Cross House, 8 Duncannon Street, London WC2N 4JF。020 7438 2021。"), contact_page(prefix, "")),
            "privacy.html": (L("Privacy notice · Chan &amp; Co", "私隱聲明 · Chan &amp; Co"), L("How Chan &amp; Co handles personal data.", "Chan &amp; Co 如何處理個人資料。"), privacy()),
            "accessibility.html": (L("Accessibility · Chan &amp; Co", "無障礙聲明 · Chan &amp; Co"), L("Accessibility statement.", "無障礙聲明。"), accessibility()),
        }
        for slug, (title, desc, body) in pages.items():
            write(d + slug, head(prefix, slug, title, desc) + header(prefix, "", slug) + body + footer(prefix, "", slug))
    # 404 at the root, absolute links so it works from any depth
    LANG = "en"
    abs_ = "/chanandco/"
    write("404.html", head(abs_, "404.html", "Page not found · Chan &amp; Co", "Page not found.") + header(abs_, abs_, "404.html") + notfound(abs_) + footer(abs_, abs_, "404.html"))


if __name__ == "__main__":
    build()
    print("built")
