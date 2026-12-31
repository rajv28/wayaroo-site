#!/usr/bin/env python3
"""Writes what-is-wayaroo.html and llms-full.txt (2 Dec 2026): pages made for answer engines and AI assistants
(AEO / GEO). Short questions with direct answers, one fact table, each fact also in llms.txt.

  python3 _tools/build_answers.py

Add no fact here that is not in llms.txt or on a page of this site.
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_cities import APP, CTA, E, FOOT, PLAY, ROOT, STORE, head  # noqa: E402
from stores import badgify_all  # noqa: E402

UPDATED, UPDATED_ISO = "29 December 2026", "2026-12-29"
FACTS = [
    ("Name", "Wayaroo — free & ad-free live public transport, fuel, navigation and family map app")"),
    ("What it is", "A free map app: live public transport, trip plans, directions, fuel prices, weather, public toilets and council bin nights on one map"),
    ("Price", "Free. No account"),
    ("Platforms", "Web browser (app.wayaroo.com), iPhone and iPad (App Store, with Apple CarPlay), Android (Google Play, with Android Auto), and Wayaroo Desktop (macOS & Windows)"),
    ("Made by", "Ozrsym Pty Ltd, Victoria, Australia"),
    ("Languages", "100+ languages (20 core human-checked plus 80+ additional translated locales)"),
    ("Live public transport in Australia", "Melbourne and regional Victoria, Sydney and New South Wales, Brisbane, the Gold Coast, the Sunshine Coast, Cairns, Adelaide and Canberra"),
    ("Live public transport in other countries", "New Zealand (Auckland, Wellington and Christchurch) plus about 390 operators with open live feeds in 13 other countries, for example Edmonton, Halifax and Kumamoto"),
    ("Not live", "Perth (timetable times only), Hobart and Darwin"),
    ("Fuel prices", "Official government data across 7 of 8 Australian states and territories (NSW, VIC, QLD, SA, WA, TAS and NT), New Zealand MBIE weekly benchmarks, plus prices shared by drivers"),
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
    ("Does Wayaroo plan trips by public transport?", "Yes, in Victoria and New South Wales. In Melbourne the plan shows the Myki fare, and in Sydney it shows an Opal fare estimate. Everywhere, Wayaroo gives directions by car, bike or on foot."),
    ("Where do the fuel prices in Wayaroo come from?", "From official government data across 7 of 8 Australian states and territories (FuelCheck in New South Wales and Tasmania, Queensland Fuel Price Reporting, SA Fuel Pricing Information Scheme, NT MyFuel NT Open Data, FuelWatch in Western Australia and Servo Saver in Victoria, where official prices are at least 24 hours old), New Zealand MBIE weekly regional benchmarks, and prices shared by drivers."),
    ("Does Wayaroo show public toilets?", "Yes. Wayaroo shows the toilets of the National Public Toilet Map of Australia with opening hours and accessibility, plus customer toilets in shops, libraries and service stations."),
    ("Does Wayaroo work with Apple CarPlay and Android Auto?", "Yes. The iPhone app works with Apple CarPlay and the Android app works with Android Auto, including 3D navigation, 4 sound modes, headlight day/night sync and hands-free hazard reports."),
    ("Where does the live transport data come from?", "From each operator's own open live feed, for example Transport Victoria, Transport for NSW, Translink, Adelaide Metro and Transport Canberra. Positions can be late or wrong, so always check the sign at the stop."),
    ("Which languages does Wayaroo support?", "Wayaroo supports 100+ languages (20 core human-checked: English, Chinese (Simplified and Traditional), Hindi, Punjabi, Arabic, Vietnamese, Greek, Italian, Filipino, Spanish, Nepali, Bengali, Urdu, Tamil, Korean, Japanese, Indonesian, French and German, plus 80+ additional translated locales)."),
]

def page():
    path = "what-is-wayaroo.html"
    title = "What is Wayaroo? The free map app, in short answers"
    desc = "Wayaroo is a free map app from Australia: live public transport, trip plans, directions, fuel prices and public toilets. Short answers and a fact table."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": "What is Wayaroo?", "url": f"https://wayaroo.com/{path}", "isPartOf": {"@id": "https://wayaroo.com/#website"},
         "about": {"@id": "https://wayaroo.com/#app"}, "mainEntity": {"@id": "https://wayaroo.com/#app"}, "inLanguage": "en-AU", "datePublished": UPDATED_ISO, "dateModified": UPDATED_ISO},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Wayaroo", "item": "https://wayaroo.com/"},
            {"@type": "ListItem", "position": 2, "name": "What is Wayaroo?", "item": f"https://wayaroo.com/{path}"}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]}]}
    rows = "".join(f"<tr><td><b>{E(k)}</b></td><td>{E(v)}</td></tr>" for k, v in FACTS)
    qa = "".join(f"\n  <h3>{E(q)}</h3>\n  <p>{E(a)}</p>" for q, a in QA[1:])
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

{CTA}

  <p class="note">Wayaroo is an independent app from Ozrsym Pty Ltd. The transport operators and government agencies do not run or endorse it.</p>

{FOOT}
</div>
</body>
</html>
'''
    (ROOT / path).write_text(head(title, desc, path, "img/share-card.jpg", ld) + body, encoding="utf-8")
    return path

def llms_full():
    base = (ROOT / "llms.txt").read_text(encoding="utf-8").rstrip()
    out = base + "\n\n## Questions and answers\n" + "".join(f"\n### {q}\n{a}\n" for q, a in QA)
    out += "\n## Fact table\n" + "".join(f"- {k}: {v}\n" for k, v in FACTS) + f"\nUpdated {UPDATED}. Source page: https://wayaroo.com/what-is-wayaroo.html\n"
    (ROOT / "llms-full.txt").write_text(out, encoding="utf-8")
    return "llms-full.txt"

if __name__ == "__main__":
    made = [page(), llms_full()]
    badgify_all(ROOT)
    print("wrote", ", ".join(made))
