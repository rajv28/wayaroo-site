#!/usr/bin/env python3
"""Writes what-is-wayaroo.html and llms-full.txt (2 Dec 2026): pages made for answer engines and AI assistants
(AEO / GEO). Short questions with direct answers, one fact table, each fact also in llms.txt.

  python3 _tools/build_answers.py

Add no fact here that is not in llms.txt or on a page of this site.
"""
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cities_data import APP, PLAY, STORE  # noqa: E402
from stores import badgify  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
NAV = '''  <nav>
    <a class="brand" href="index.html"><img src="icon.svg" alt="">Wayaroo</a>
    <div class="links"><a href="live-public-transport.html">Live transport</a><a href="fuel-prices.html">Fuel</a><a href="driving.html">Driving</a><a href="public-toilets.html">Toilets</a><a href="guides.html">Guides</a><a href="support.html">Support</a><a class="open" href="https://app.wayaroo.com/">Open the app</a></div>
  </nav>'''

PUBLISHED_ISO = "2026-12-02"
UPDATED, UPDATED_ISO = "29 December 2026", "2026-12-29"
CSS_VERSION = "202612261"
SHARE_CARD = "https://wayaroo.com/img/share-card.png?v=20261228"
FACTS = [
    ("Name", "Wayaroo — free & ad-free live public transport, fuel, navigation and family map app"),
    ("What it is", "A free map app: live public transport, trip plans, directions, fuel prices, weather, public toilets and council bin nights on one map"),
    ("Price", "Free. No account"),
    ("Platforms", "Web browser (app.wayaroo.com), iPhone and iPad (App Store, with Apple CarPlay), Android (Google Play, with Android Auto), and Wayaroo Desktop (macOS & Windows)"),
    ("Made by", "Ozrsym Pty Ltd, Victoria, Australia"),
    ("Languages", "100+ languages (20 core human-checked plus 80+ additional translated locales)"),
    ("Live public transport in Australia", "Melbourne and regional Victoria, Sydney and New South Wales, Brisbane, the Gold Coast, the Sunshine Coast, Cairns, Adelaide and Canberra"),
    ("Live public transport in other countries", "New Zealand (Auckland, Wellington and Christchurch) plus about 390 operators with open live feeds in 13 other countries, for example Edmonton, Halifax and Kumamoto"),
    ("Not live", "Perth (timetable times only), Hobart and Darwin"),
    ("Fuel prices", "Government fuel data for NSW, VIC (at least 24 hours old), QLD, WA and TAS; SA prices where available; NT historical data and newer driver reports; NZ MBIE weekly benchmarks"),
    ("Council bin days", "127 open-data Australian, New Zealand and Canadian councils (CC BY / OGL / CC0), plus manual schedules anywhere else with zero stored address"),
    ("Public toilets", "The National Public Toilet Map of Australia and OpenStreetMap worldwide, with opening hours and accessibility"),
    ("Contact", "support@wayaroo.com"),
]
QA = [
    ("What is Wayaroo?", "Wayaroo is a free map app made in Melbourne, Australia. It shows live buses, trains, trams and ferries, plans trips, gives turn-by-turn directions, and shows fuel prices, weather and public toilets on one map. It needs no account."),
    ("Is Wayaroo free?", "Yes. Wayaroo is free and needs no account. Your settings stay on your phone."),
    ("Who makes Wayaroo?", "Ozrsym Pty Ltd, a company in Victoria, Australia, publishes Wayaroo."),
    ("What are the official Wayaroo websites and app links?", "The official Wayaroo websites published by Ozrsym Pty Ltd are wayaroo.com (Global), wayaroo.com.au (Australia), and app.wayaroo.com (live web map), plus official apps on the App Store, Google Play, macOS, and Windows."),
    ("Where can I get Wayaroo?", "Open app.wayaroo.com in a web browser, or get the app for iPhone and iPad on the App Store or for Android on Google Play."),
    ("Which cities have live public transport in Wayaroo?", "In Australia: Melbourne and regional Victoria, Sydney and New South Wales, Brisbane, the Gold Coast, the Sunshine Coast, Cairns, Adelaide and Canberra. In New Zealand: Auckland, Wellington and Christchurch. In other countries, Wayaroo reads the open live feeds of about 390 operators in 13 countries, for example Edmonton, Halifax and Kumamoto. Perth has timetable times only; Hobart and Darwin are not live."),
    ("Does Wayaroo plan trips by public transport?", "Yes, in Victoria and New South Wales. In Melbourne the plan provides a myki fare estimate, and in Sydney it provides an Opal fare estimate. Everywhere, Wayaroo gives directions by car, bike or on foot."),
    ("Where do the fuel prices in Wayaroo come from?", "Wayaroo uses government fuel data from NSW, Tasmania, Queensland, WA and Victoria (Victorian official prices are at least 24 hours old), with SA prices where available, NT historical data and newer driver reports, and New Zealand MBIE weekly regional benchmarks. Coverage and freshness vary by region. For current NT pump prices, check MyFuel NT directly."),
    ("Does Wayaroo show public toilets?", "Yes. Wayaroo shows the toilets of the National Public Toilet Map of Australia with opening hours and accessibility, plus customer toilets in shops, libraries and service stations."),
    ("Does Wayaroo work with Apple CarPlay and Android Auto?", "Yes. The iPhone app works with Apple CarPlay and the Android app works with Android Auto, including 3D navigation, 4 sound modes, headlight day/night sync and hands-free hazard reports."),
    ("Where does the live transport data come from?", "From each operator's own open live feed, for example Transport Victoria, Transport for NSW, Translink, Adelaide Metro and Transport Canberra. Positions can be late or wrong, so always check the sign at the stop."),
    ("Which languages does Wayaroo support?", "Wayaroo supports 100+ languages (20 core human-checked: English, Chinese (Simplified and Traditional), Hindi, Punjabi, Arabic, Vietnamese, Greek, Italian, Filipino, Spanish, Nepali, Bengali, Urdu, Tamil, Korean, Japanese, Indonesian, French and German, plus 80+ additional translated locales)."),
]

ANSWERS_CTA = f'''  <section class="cta">
    <div><b>Get Wayaroo on the App Store or Google Play, or use it in your browser.</b><br><span class="note">Free, no account, 100+ languages. For iPhone, iPad and Android.</span></div>
    <span class="ctabtns"><a class="badge" href="{STORE}">Download on the App Store</a><a class="badge" href="{PLAY}">Get it on Google Play</a><a class="webbadge" href="{APP}" aria-label="Open Wayaroo in your browser: free, no download"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.8 8.5h18.4M2.8 15.5h18.4"/></svg><span><small>Free · ad-free</small><b>Open in your browser</b></span></a></span>
  </section>'''

ANSWERS_FOOT = '''  <footer>
    <p>Wayaroo™ is published by Ozrsym Pty Ltd (ABN 56 671 004 390), Victoria, Australia. Contact: <a href="mailto:support@wayaroo.com">support@wayaroo.com</a></p>
    <p><a href="index.html">Home</a><a href="cities.html">Cities</a><a href="live-public-transport.html">Live transport</a><a href="fuel-prices.html">Fuel prices</a><a href="driving.html">Driving</a><a href="public-toilets.html">Public toilets</a><a href="guides.html">Guides</a><a href="about.html">About</a><a href="support.html">Support</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="credits.html">Data credits</a></p>
    <p class="ai-foot"><span>Use Wayaroo in AI:</span><a class="aibtn ai-chatgpt" href="https://chatgpt.com/?q=%40Wayaroo%20Find%20a%20public%20toilet%20open%20now%20near%20Flinders%20Street%20Station" target="_blank" rel="noopener noreferrer" aria-label="Use Wayaroo in ChatGPT"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M22.28 9.82a5.98 5.98 0 0 0-.52-4.91 6.05 6.05 0 0 0-6.51-2.9A6.07 6.07 0 0 0 4.98 4.18a5.98 5.98 0 0 0-4 2.9 6.05 6.05 0 0 0 .74 7.1 5.98 5.98 0 0 0 .51 4.91 6.05 6.05 0 0 0 6.51 2.9 5.98 5.98 0 0 0 4.5 2.01 6.06 6.06 0 0 0 5.77-4.21 5.99 5.99 0 0 0 4-2.9 6.06 6.06 0 0 0-.73-7.07Zm-9.02 12.61a4.48 4.48 0 0 1-2.88-1.04l.14-.08 4.78-2.76a.8.8 0 0 0 .39-.68v-6.74l2.02 1.17a.07.07 0 0 1 .04.05v5.58a4.5 4.5 0 0 1-4.49 4.5ZM3.6 18.3a4.47 4.47 0 0 1-.53-3.01l.14.08 4.78 2.76a.77.77 0 0 0 .78 0l5.84-3.37v2.33a.08.08 0 0 1-.03.06L9.74 19.95a4.5 4.5 0 0 1-6.14-1.65ZM2.34 7.9a4.49 4.49 0 0 1 2.37-1.97V11.6a.77.77 0 0 0 .39.68l5.81 3.35-2.02 1.17a.08.08 0 0 1-.07 0l-4.83-2.79A4.5 4.5 0 0 1 2.34 7.87Zm16.6 3.86L13.1 8.36l2.02-1.16a.08.08 0 0 1 .07 0l4.83 2.79a4.49 4.49 0 0 1-.68 8.1v-5.68a.79.79 0 0 0-.4-.65Zm2.01-3.02-.14-.09-4.77-2.78a.78.78 0 0 0-.79 0L9.41 9.23V6.9a.07.07 0 0 1 .03-.06l4.83-2.79a4.5 4.5 0 0 1 6.68 4.66ZM8.31 12.86l-2.02-1.16a.08.08 0 0 1-.04-.06V6.07a4.5 4.5 0 0 1 7.38-3.45l-.14.08L8.7 5.46a.8.8 0 0 0-.39.68Zm1.1-2.36 2.6-1.5 2.6 1.5v3l-2.6 1.5-2.6-1.5Z"/></svg>ChatGPT</a><a class="aibtn ai-claude" href="https://claude.ai/new" data-copy-prompt="@Wayaroo Find a public toilet open now near Flinders Street Station" data-copy-ai="Claude" target="_blank" rel="noopener noreferrer" aria-label="Use Wayaroo in Claude"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="m12 2 1.65 6.35L20 6.5l-4.25 4.85L22 14l-6.4.85L17.5 21 12 16.5 6.5 21l1.9-6.15L2 14l6.25-2.65L4 6.5l6.35 1.85L12 2Z"/></svg>Claude</a><a class="aibtn ai-gemini" href="https://gemini.google.com/app" data-copy-ai="Gemini" data-copy-prompt="@Wayaroo Find a public toilet open now near Flinders Street Station" target="_blank" rel="noopener noreferrer" aria-label="Use Wayaroo in Google Gemini"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12 1.5C12.8 7.5 16.5 11.2 22.5 12c-6 .8-9.7 4.5-10.5 10.5C11.2 16.5 7.5 12.8 1.5 12c6-.8 9.7-4.5 10.5-10.5Z"/></svg>Gemini</a><a class="aibtn ai-setup" href="/ai.html" aria-label="Set up Wayaroo MCP connector for ChatGPT, Claude and Gemini">MCP setup</a></p>
<p>Follow Wayaroo: <a class="soc" href="https://www.facebook.com/wayaroo1/" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on Facebook" title="Facebook"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg></a><a class="soc" href="https://www.linkedin.com/company/wayaroo" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on LinkedIn" title="LinkedIn"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg></a><a class="soc" href="https://www.youtube.com/@wayarooapp" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on YouTube" title="YouTube"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a><a class="soc" href="https://x.com/wayaroo" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on X" title="X"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a><a class="soc" href="https://www.tiktok.com/@app.wayaroo.com" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on TikTok" title="TikTok"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a><a class="soc" href="https://www.reddit.com/user/Wayaroo/" target="_blank" rel="me noopener noreferrer" aria-label="Wayaroo on Reddit" title="Reddit"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0zm5.01 4.744c.688 0 1.25.561 1.25 1.249a1.25 1.25 0 0 1-2.498.056l-2.597-.547-.8 3.747c1.824.07 3.48.632 4.674 1.488.308-.309.73-.491 1.207-.491.968 0 1.754.786 1.754 1.754 0 .716-.435 1.333-1.01 1.614a3.111 3.111 0 0 1 .042.52c0 2.694-3.13 4.87-7.004 4.87-3.874 0-7.004-2.176-7.004-4.87 0-.183.015-.366.043-.534A1.748 1.748 0 0 1 4.028 12c0-.968.786-1.754 1.754-1.754.463 0 .898.196 1.207.49 1.207-.883 2.878-1.43 4.744-1.487l.885-4.182a.342.342 0 0 1 .14-.197.35.35 0 0 1 .238-.042l2.906.617a1.214 1.214 0 0 1 1.108-.701zM9.25 12C8.561 12 8 12.562 8 13.25c0 .687.561 1.248 1.25 1.248.687 0 1.248-.561 1.248-1.249 0-.688-.561-1.249-1.249-1.249zm5.5 0c-.687 0-1.248.561-1.248 1.25 0 .687.561 1.248 1.249 1.248.688 0 1.249-.561 1.249-1.249 0-.687-.562-1.249-1.25-1.249zm-5.466 3.99a.327.327 0 0 0-.231.094.33.33 0 0 0 0 .463c.842.842 2.484.913 2.961.913.477 0 2.105-.056 2.961-.913a.361.361 0 0 0 .029-.463.33.33 0 0 0-.464 0c-.547.533-1.684.73-2.512.73-.828 0-1.979-.196-2.512-.73a.326.326 0 0 0-.232-.095z"/></svg></a></p>
    <p>© 2026 Ozrsym Pty Ltd</p>
  </footer>'''

ATTRIB_SCRIPT = "<script>(function(){try{var sp=new URLSearchParams(location.search||'');var s=sp.get('s')||sp.get('src')||sp.get('utm_source')||'website';var p=sp.get('p')||sp.get('post')||sp.get('utm_content')||sp.get('utm_campaign')||'';var r=sp.get('r')||'';var links=document.querySelectorAll('a[href^=\"https://app.wayaroo.com\"]');for(var i=0;i<links.length;i++){try{var u=new URL(links[i].href);if(s&&!u.searchParams.has('s')&&!u.searchParams.has('utm_source'))u.searchParams.set('s',s.slice(0,24));if(p&&!u.searchParams.has('p')&&!u.searchParams.has('utm_content'))u.searchParams.set('p',p.slice(0,44));if(r&&!u.searchParams.has('r'))u.searchParams.set('r',r.slice(0,16));links[i].href=u.toString();}catch(e){}}}catch(e){}})();</script>"

def page():
    path = "what-is-wayaroo.html"
    title = "What is Wayaroo? The free map app, in short answers"
    desc = "Wayaroo is a free map app from Australia: live public transport, trip plans, directions, fuel prices and public toilets. Short answers and a fact table."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": "What is Wayaroo?", "url": f"https://wayaroo.com/{path}", "isPartOf": {"@id": "https://wayaroo.com/#website"},
         "about": {"@id": "https://wayaroo.com/#app"}, "mainEntity": {"@id": "https://wayaroo.com/#app"}, "inLanguage": "en-AU", "datePublished": PUBLISHED_ISO, "dateModified": UPDATED_ISO},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Wayaroo", "item": "https://wayaroo.com/"},
            {"@type": "ListItem", "position": 2, "name": "What is Wayaroo?", "item": f"https://wayaroo.com/{path}"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]}
    rows = "".join(f"<tr><td><b>{E(k)}</b></td><td>{E(v)}</td></tr>" for k, v in FACTS)
    qa = "".join(f"\n  <h3>{E(q)}</h3>\n  <p>{E(a)}</p>" for q, a in QA[1:])
    head_html = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6831237478">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="https://wayaroo.com/{path}">
<link rel="alternate" hreflang="en" href="https://wayaroo.com/{path}">
<link rel="alternate" hreflang="en-AU" href="https://wayaroo.com.au/{path}">
<link rel="alternate" hreflang="x-default" href="https://wayaroo.com/{path}">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="site.css?v={CSS_VERSION}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Wayaroo">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="https://wayaroo.com/{path}">
<meta property="og:image" content="{SHARE_CARD}">
<meta property="og:image:secure_url" content="{SHARE_CARD}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Wayaroo — 100% Free & Ad-Free Live Transit, Fuel Prices & Turn-by-Turn Maps">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
<div class="wrap">
{NAV}
'''
    body = f'''
  <p class="note"><a href="index.html">Wayaroo</a> › What is Wayaroo?</p>
  <section class="feature solo">
    <div>
      <h1>What is Wayaroo?</h1>
      <p>{E(QA[0][1])}</p>
      <p><span class="ctabtns"><a class="badge go" href="{APP}">Open Wayaroo</a><a class="badge alt2" href="{STORE}">Get the iPhone app</a><a class="badge alt2" href="{PLAY}">Get the Android app</a></span></p>
      <p class="note">Updated {UPDATED}. Written by the Wayaroo team, Melbourne.</p>
    </div>
  </section>

  <h2>Wayaroo in facts</h2>
  <div class="tablewrap"><table class="facts wide"><tbody>{rows}</tbody></table></div>

  <h2>Short answers</h2>{qa}

  <h2>Read more</h2>
  <p><a href="everything.html">Everything Wayaroo does</a> · <a href="cities.html">Cities with live public transport</a> · <a href="fuel-prices.html">Fuel prices</a> · <a href="public-toilets.html">Public toilets</a> · <a href="driving.html">Driving</a> · <a href="about.html">About Wayaroo</a> · <a href="credits.html">Data credits</a></p>

{ANSWERS_CTA}

  <p class="note">Wayaroo is an independent app from Ozrsym Pty Ltd. The transport operators and government agencies do not run or endorse it.</p>

{ANSWERS_FOOT}
</div>
</body>
</html>
'''
    out_html = badgify(head_html + body)
    out_html = out_html.replace('href="site.css?v=202612111"', f'href="site.css?v={CSS_VERSION}"')
    out_html = out_html.replace("</body>", f"{ATTRIB_SCRIPT}\n</body>", 1)
    (ROOT / path).write_text(out_html, encoding="utf-8")
    return path

def llms_full():
    base = (ROOT / "llms.txt").read_text(encoding="utf-8").rstrip()
    out = base + "\n\n## Questions and answers\n" + "".join(f"\n### {q}\n{a}\n" for q, a in QA)
    out += "\n## Fact table\n" + "".join(f"- {k}: {v}\n" for k, v in FACTS) + f"\nUpdated {UPDATED}. Source page: https://wayaroo.com/what-is-wayaroo.html\n"
    (ROOT / "llms-full.txt").write_text(out, encoding="utf-8")
    return "llms-full.txt"

if __name__ == "__main__":
    made = [page(), llms_full()]
    print("wrote", ", ".join(made))
