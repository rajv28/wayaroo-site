#!/usr/bin/env python3
"""Writes the "public toilets in <city>" pages from _tools/toilets_data.py (2 Dec 2026).

  python3 _tools/build_toilets.py

One page for each city: public-toilets-<slug>.html. The pages use the head, menu, footer and store badges of the
city pages (build_cities.py). Every fact on a page comes from toilets_data.py; this file adds no facts of its own.
"""
import pathlib
import sys
from urllib.parse import quote_plus

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_cities import APP, CTA, E, FOOT, PLAY, ROOT, STORE, head  # noqa: E402  (the import also runs the badge step)
from stores import badgify_all  # noqa: E402
from toilets_data import CHECKED, CHECKED_ISO, TOILET_CITIES  # noqa: E402

IMAGE = "img/layers.jpg"  # the Layers screen with the Public toilets tile turned on


def path_of(c):
    return f"public-toilets-{c['slug']}.html"


def map_link(c):
    lon, lat, z = c["view"]
    return f"{APP}?view={lon},{lat},{z}&layers=toilets"


def walk_link(t):
    name, _, _, _, _, lat, lon = t
    return f"{APP}?to={lat}%2C{lon}&name={quote_plus(name)}&mode=foot"


def hours_text(h):
    if h == "24 hours":
        return "Open 24 hours"
    if h == "Daylight hours":
        return "Open in daylight hours"
    return "Open " + h


def features(t):
    acc, baby = t[3], t[4]
    parts = (["Accessible"] if acc else []) + (["Baby change"] if baby else [])
    return " · ".join(parts) if parts else "Not marked as accessible"


def names(ts):
    ns = [t[0] for t in ts]
    return ns[0] if len(ns) == 1 else ", ".join(ns[:-1]) + " and " + ns[-1]


def count(k, n_all, one, many):
    if k == 0:
        return f"None of them {one}"
    if k == n_all:
        return f"All of them {many}"
    return f"{k} of them {one if k == 1 else many}"


def toilet_page(c):
    path = path_of(c)
    ts = c["toilets"]
    n_all = len(ts)
    all_day = [t for t in ts if t[2] == "24 hours"]
    acc = [t for t in ts if t[3]]
    baby = [t for t in ts if t[4]]
    name = c["name"]
    title = f"Public toilets in {name}: map and opening hours | Wayaroo"
    desc = (f"{n_all} public toilets in {c['where']}, with addresses and opening hours: "
            + (f"{len(all_day)} open 24 hours, {len(acc)} accessible." if all_day else f"{len(acc)} accessible, {len(baby)} with baby change.")
            + " See them on a free map.")
    all_day_answer = (f"On {CHECKED}, Wayaroo's toilet data listed {len(all_day)} of the toilets on this page as open 24 hours: {names(all_day)}."
                      if all_day else
                      f"On {CHECKED}, Wayaroo's toilet data listed no toilet on this page as open 24 hours. Open the map to look further from the centre.")
    faq = [
        (f"Where are the public toilets in {c['where']}?",
         f"This page lists {n_all} of them with the address of each one, for example {names(ts[:3])}. The Wayaroo map shows the public toilets around you and your position."),
        (f"Which public toilets in {name} are open 24 hours?", all_day_answer),
        (f"Are there accessible public toilets in {name}?",
         f"Yes. {len(acc)} of the {n_all} toilets on this page are marked as accessible in the data. In Australia, many accessible toilets are locked and open with the MLAK key."),
        ("Is the toilet map free?", "Yes. Wayaroo is free and needs no account. It opens in your browser, or get the app for iPhone or Android."),
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "name": f"Public toilets in {name}", "url": f"https://wayaroo.com/{path}", "isPartOf": {"@id": "https://wayaroo.com/#website"},
             "about": {"@id": "https://wayaroo.com/#app"}, "primaryImageOfPage": f"https://wayaroo.com/{IMAGE}", "inLanguage": "en-AU", "dateModified": CHECKED_ISO},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Wayaroo", "item": "https://wayaroo.com/"},
                {"@type": "ListItem", "position": 2, "name": "Public toilets", "item": "https://wayaroo.com/public-toilets.html"},
                {"@type": "ListItem", "position": 3, "name": name, "item": f"https://wayaroo.com/{path}"}]},
            {"@type": "ItemList", "name": f"Public toilets in {c['where']}", "numberOfItems": n_all, "itemListElement": [
                {"@type": "ListItem", "position": i, "item": {"@type": "PublicToilet", "name": t[0], "address": t[1],
                                                               "geo": {"@type": "GeoCoordinates", "latitude": t[5], "longitude": t[6]}}}
                for i, t in enumerate(ts, 1)]},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }
    rows = "".join(
        f'<tr><td><b>{E(t[0])}</b><br><span class="note">{E(t[1])}</span></td><td>{E(hours_text(t[2]))}</td><td>{E(features(t))}</td>'
        f'<td><a href="{E(walk_link(t))}">Directions</a></td></tr>' for t in ts)
    faq_html = "".join(f"\n    <details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)
    others = " · ".join(f'<a href="{path_of(o)}">{E(o["name"])}</a>' for o in TOILET_CITIES if o["slug"] != c["slug"])
    body = f'''
  <p class="note"><a href="index.html">Wayaroo</a> › <a href="public-toilets.html">Public toilets</a> › {E(name)}</p>
  <section class="feature solo">
    <div>
      <h1>Public toilets in {E(name)}</h1>
      <p>This page lists {n_all} public toilets in {E(c["where"])}, with the address and the opening hours of each one. {count(len(all_day), n_all, "is open 24 hours", "are open 24 hours")}, {count(len(acc), n_all, "is accessible", "are accessible").lower()} and {count(len(baby), n_all, "has a baby change table", "have a baby change table").lower()}. The list is from the National Public Toilet Map and OpenStreetMap, as Wayaroo showed them on {CHECKED}.</p>
      <p><span class="ctabtns"><a class="badge go" href="{E(map_link(c))}">Open the toilet map of {E(name)}</a><a class="badge alt2" href="{STORE}">Get the iPhone app</a><a class="badge alt2" href="{PLAY}">Get the Android app</a></span></p>
      <p class="note">Free. No account. The map opens in your browser and shows which toilets are open now.</p>
    </div>
  </section>

  <h2>The toilets, from the centre outwards</h2>
  <div class="tablewrap"><table class="facts wide"><thead><tr><th>Toilet</th><th>Opening hours</th><th>Facilities</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="note">Read on {CHECKED}. "Daylight hours" means the toilet is open while it is light, about sunrise to sunset. Hours change, and toilets close for cleaning and repairs. Check the sign at the toilet.</p>

  <h2>Open 24 hours</h2>
  <p>{E(all_day_answer)}</p>

  <h2>Find the toilet nearest to you</h2>
  <p>The list starts near the centre of {E(name)}. To find the toilet nearest to you, open the map. Wayaroo shows where you are and the public toilets around you, and each toilet's card says if it is open now. Tap a toilet for directions on foot or by car.</p>
  <p>Many accessible toilets in Australia are locked and open with the MLAK key. Read about the key, Changing Places toilets and customer toilets on the <a href="public-toilets.html">public toilets page</a>.</p>

  <section class="faq">
    <h2>Questions people ask</h2>{faq_html}
  </section>

{CTA}

  <p>Public toilets in other cities: {others} · <a href="public-toilets.html">all of Australia</a></p>
  <p class="note">Source: the National Public Toilet Map (Australian Government, CC BY 3.0 AU) and OpenStreetMap contributors (ODbL), as Wayaroo showed them on {CHECKED}. Wayaroo is an independent app from Ozrsym Pty Ltd. The Australian Government and the councils do not run or endorse it. Full list of sources: <a href="credits.html">data credits</a>.</p>

{FOOT}
</div>
</body>
</html>
'''
    (ROOT / path).write_text(head(title, desc, path, IMAGE, ld, ads=False, noindex=True) + body, encoding="utf-8")
    return path


if __name__ == "__main__":
    made = [toilet_page(c) for c in TOILET_CITIES]
    badgify_all(ROOT)  # the store links of the new pages become the official badges, and each page gets stores.js
    print("wrote", ", ".join(made))
