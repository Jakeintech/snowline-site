#!/usr/bin/env python3
"""Write the guide pages, sitemap.xml and robots.txt for snowline-site. Python 3 standard library only.

    python3 tools/guides.py

Every App Store link on these pages is made by `store()`. Apple counts a campaign token (ct) only when the
link also carries the provider token (pt). Read pt once in App Store Connect (Apps > Analytics > Acquisition >
Campaigns, "Generate a campaign link") and put it in PT below; run this script again and every guide link
carries it. The same one-line change is needed in the Chairline site's tools/build.py.

Every sentence here must be true of the live builds (Snowline 1.0.5, Chairline 1.2.0). The claims audit is
studio-ops/docs/polish/CLAIMS-AD-TEST-APPS-2026-12-11.md. Avoid: "all fourteen mountains open in Zen" (five are
open, nine are earned in the Lodge), riding Chairline's coaster or Ferris wheel, halfpipe riders, "powder days fill the steep runs".

Questions written with `faq()` also go into the page's FAQPage JSON-LD, so the two always say the same thing.
Pages about other games state only what that game's own page says; Mini Metro was read on December 23, 2026.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

PT = ""  # provider token, one line: PT = "123456"

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jakeintech.github.io/snowline-site/"
UPDATED = "2026-12-23"  # home page and guides
UNCHANGED = "2026-12-11"  # press, support and legal

SNOWLINE = "6834599728"
CHAIRLINE = "6840454168"
PAGES_SL = {  # approved custom product pages, read from App Store Connect 2026-12-23
    "default": None,
    "tycoon": "aa0f4690-3669-4d55-90f5-2548eb454d72",
    "skiers": "6d99a3aa-1725-462a-bd6e-257a4ca7e9ba",
    "puzzle": "83811722-57b2-4877-b52c-92951601dca7",
    "winter": "4e2cb09b-d9ac-46c1-8c58-b72fcf485718",
    "cozy": "35872892-d561-4151-a1d8-add0e3e3db0e",
}
PAGES_CL = {
    "default": None,
    "tycoon": "96847afe-c592-4a64-a7eb-921bbfef60e0",
    "builders": "e60ab72b-4fc5-4133-99c4-9530441f778e",
    "season": "bae395e6-5f62-46f0-a1a3-77825b2f132e",
    "just": "1702b037-84f3-490b-bc8d-75ca96059aad",
}


def store(app: str, page: str, ct: str) -> str:
    """An App Store link with the custom product page and campaign token (and pt, once known)."""
    pages = PAGES_SL if app == SNOWLINE else PAGES_CL
    q = []
    if PT:
        q.append("pt=" + PT)
    if pages[page]:
        q.append("ppid=" + pages[page])
    q.append("ct=" + ct)
    return "https://apps.apple.com/app/id%s?%s" % (app, "&amp;".join(q))


def img(prefix: str, name: str, alt: str, caption: str, lazy: bool = True) -> str:
    base = "assets/img/guides/%s%s" % (prefix, name)
    return (
        '<figure class="cap"><img src="%s-800.webp" srcset="%s-800.webp 800w, %s-1600.webp 1600w" '
        'sizes="(min-width: 740px) 700px, calc(100vw - 32px)" width="1600" height="736"%s alt="%s">'
        "<figcaption>%s</figcaption></figure>"
        % (base, base, base, ' loading="lazy" decoding="async"' if lazy else "", html.escape(alt, quote=True), caption)
    )


def cta(app: str, page: str, ct: str, label: str) -> str:
    return '<p class="cta-row"><a class="btn store" href="%s">%s</a></p>' % (store(app, page, ct), label)


GUIDES = [  # file, short title for lists
    ("how-snowline-plays.html", "How Snowline plays, in six screens"),
    ("snowline-or-chairline.html", "Snowline or Chairline: which ski resort game?"),
    ("ski-resort-builder-game.html", "Ski resort builder games for iPhone and iPad"),
    ("realistic-ski-resort-game.html", "Is there a realistic ski resort game?"),
    ("games-like-mini-metro-skiing.html", "A game like Mini Metro, but with skiing"),
    ("games-like-skifree-snowtopia.html", "Games like SkiFree or Snowtopia on iPhone"),
    ("offline-games-ski-trip.html", "Offline games for a ski trip"),
    ("cozy-builder-games-no-ads.html", "Cozy builder games with no ads or in-app purchases"),
]


def head(file: str, title: str, description: str, og: str) -> str:
    url = SITE + ("" if file == "index.html" else file)
    t = html.escape(title, quote=True)
    d = html.escape(description, quote=True)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F8F8F0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E1C1A" media="(prefers-color-scheme: dark)">
<meta name="apple-itunes-app" content="app-id={SNOWLINE}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Snowline">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/guides/og-{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A capture of Snowline: trails, lifts and tiny skiers on a snowy mountain.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}assets/img/guides/og-{og}.jpg">
<link rel="preload" href="assets/fonts/young-serif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/figtree-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
{faq_ld()}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap site-head">
  <a class="brand" href="./" aria-label="Snowline home">
    <img src="assets/img/icon-192.png" alt="" width="32" height="32">
    Snowline
  </a>
  <nav class="site-nav" aria-label="Site">
    <a href="guides.html"{' aria-current="page"' if file == 'guides.html' else ''}>Guides</a>
    <a href="press.html">Press</a>
    <a href="support.html">Support</a>
  </nav>
</header>
<main id="main" class="doc guide">
"""


FAQ: list[tuple[str, str]] = []  # the questions on the page being written; faq() fills it, page() empties it


def plain(text: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def faq_ld() -> str:
    if not FAQ:
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in FAQ
        ],
    }
    return '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(data, indent=1, ensure_ascii=False)


def more(current: str) -> str:
    items = "".join(
        '<li><a href="%s">%s</a></li>' % (f, html.escape(t)) for f, t in GUIDES if f != current
    )
    return '<h2>More guides</h2>\n<ul class="guide-list">%s</ul>\n' % items


FOOT = """</main>
<footer class="site-foot">
  <div class="wrap">
    <nav aria-label="Footer">
      <a href="./">Home</a>
      <a href="guides.html">Guides</a>
      <a href="press.html">Press kit</a>
      <a href="support.html">Support</a>
      <a href="privacy-policy.html">Privacy Policy</a>
      <a href="terms-of-service.html">Terms of Use</a>
    </nav>
    <p>Snowline and Chairline are made by the same independent developer. Other games named on these pages belong to their makers and are named only to describe them.</p>
    <p>&copy; 2026 Jake Williams. Apple, iPhone, iPad and App Store are trademarks of Apple Inc., registered in the U.S. and other countries.</p>
  </div>
</footer>
</body>
</html>
"""


def page(file: str, title: str, description: str, og: str, body: str, with_more: bool = True) -> None:
    out = head(file, title, description, og) + body + (more(file) if with_more else "") + FOOT
    (ROOT / file).write_text(out, encoding="utf-8")
    FAQ.clear()


def faq(items: list[tuple[str, str]]) -> str:
    FAQ.extend(items)
    return '<div class="faq">' + "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in items
    ) + "</div>\n"


# ------------------------------------------------------------------------------------------------- pages

def how_snowline() -> None:
    ct = "sl-site-how"
    body = f"""<h1>How Snowline plays</h1>
<p class="updated">Six screens from the game</p>
<p class="lede">Snowline is a ski resort builder for iPhone and iPad. You draw the trails and the lifts. Hundreds of tiny skiers do the rest: they pick runs that suit them, wait in line, ride and ski. Every picture below is an unedited capture of the game.</p>
{img("sl-", "features-junction", "A busy corner of a Snowline resort: green runs crossing a forest, skiers on the snow, a gondola and chairlifts climbing beside a blue trail.", "A resort mid-morning. The bar at the top counts skiers, how happy they are, open lifts and snow cover.", lazy=False)}
<h2>1. Draw a trail with one finger</h2>
<p>Pick the trail tool and drag downhill across the mountain. The card at the top shows the grade, length, drop and steepest pitch while you draw. The ground decides how hard a trail is: cut across a steep face and it becomes a gentler run, drop down the fall line and it gets harder. Grades are marked by shape as well as colour, so they read without colour vision.</p>
{img("sl-", "drawing-twinSaddle", "Drawing an expert trail: a dark line down a rocky slope, with a card reading Expert, 454 meters, 174 meter drop, mostly 28 degrees, and a warning that a cliff beside the line rates it harder.", "The card warns when a cliff beside the line makes it rate harder.")}
<h2>2. Run the lifts, and fix the lines</h2>
<p>Choose the lift tool and a kind of lift, then draw it between two points; lifts always run uphill. Lines grow from real demand and real capacity. Tap a lift to see how many skiers arrive each hour, how many it can carry, and an idea for what would help.</p>
{img("sl-", "queue", "A crowd of skiers at the bottom of a surface lift called Bunny Tow, with a panel showing a 37 minute queue, 26 skiers arriving an hour against a capacity of 25.", "26 skiers an hour arriving, 25 an hour carried: the line only grows.")}
<h2>3. Plan around the weather</h2>
<p>The forecast warns of snow, wind, storms and warm spells before they arrive. Wind stops exposed lifts, storms can close open ground above the trees, warm days thin the snow on low sunny slopes, and fresh snow brings the experts out.</p>
<h2>4. Pick tonight's delivery</h2>
<p>There is no money in Snowline. You build from an allowance of trail length and building kits. At the end of each day you choose one delivery for tomorrow and where the crews put their effort in the morning: grooming, saving the powder or a safety sweep.</p>
{img("sl-", "night", "The end of day one: a card offers a trail crew with 680 metres of trail or a lift crew with a high-speed chair, and a choice of grooming, preserving powder or a safety sweep for tomorrow.", "End of day one: 59 visitors, one choice for tomorrow.")}
<h2>5. Earn the medals</h2>
<p>The Journey is five mountains, each a short season of a few in-game days with a goal and bronze, silver and gold. Every scored season banks acclaim, which you spend in the Lodge on new mountains and the snow report. Nothing is for sale.</p>
{img("sl-", "medal", "A season summary with a silver medal: 999 visitors, 70 percent satisfied, the goal met, and a score breakdown from happy visitors to well patrolled.", "A season summary: what scored and what you missed.")}
<h2>6. Or just build</h2>
<p>Zen has no clock and no way to fail. Five mountains are open from the start, and nine more, from a volcano to a glacier, open in the Lodge as you earn acclaim. Daily Peak is one mountain a day, the same for every player.</p>
{img("sl-", "mountain-cinderCone", "Cinder Cone, a volcano mountain with a crater, seen from above with trails and lifts on its slopes.", "Cinder Cone, one of the nine mountains you open in the Lodge.")}
<h2>The short version</h2>
<ul>
<li>iPhone in landscape, iPad in any orientation. iOS 18 or later.</li>
<li>Pay once. No ads, no in-app purchases, no account.</li>
<li>Plays fully offline. Resorts are saved on your device and the game collects no data.</li>
<li>Undo and redo, pause, and play at 1x, 2x or 4x.</li>
</ul>
{cta(SNOWLINE, "puzzle", ct, "See Snowline on the App Store")}
<p>Want guests with names, money and a 3D village instead? That is <a href="snowline-or-chairline.html">Chairline</a>, from the same maker.</p>
"""
    page("how-snowline-plays.html", "How Snowline plays: draw a ski resort on iPhone",
         "Six real screens from Snowline: draw trails with a finger, fix lift lines, plan for weather and earn medals. A calm ski resort builder for iPhone and iPad.",
         "how-snowline-plays", body)


def versus() -> None:
    body = f"""<h1>Snowline or Chairline?</h1>
<p class="updated">Two ski resort games from one maker</p>
<p class="lede">Both games put a ski resort on your iPhone, both are paid once with no ads or in-app purchases, and both play offline. They are very different games. This page is the honest difference, so you can pick the one you want.</p>
<div class="pair">
<section class="pick">
<h2>Snowline</h2>
<p class="kicker">Draw it. A calm puzzle.</p>
<p>A small, painted mountain seen from above. You draw trails and lifts with a finger and watch hundreds of tiny skiers use them. There is no money: you get trail length and building kits, and a delivery each night. Short seasons with medals, a daily mountain, and a Zen mode with no way to fail.</p>
<p>For: people who like <a href="games-like-mini-metro-skiing.html">Mini Metro style network puzzles</a>, cozy builders, and a game that fits a coffee or a chairlift ride.</p>
<p><a href="how-snowline-plays.html">How Snowline plays</a></p>
{cta(SNOWLINE, "puzzle", "sl-site-vs", "Snowline on the App Store")}
</section>
<section class="pick">
<h2>Chairline</h2>
<p class="kicker">Run it. A full tycoon.</p>
<p>A 3D ski resort you build and manage. Shape the land, lay lifts tower by tower, design runs piece by piece, draw roads, paths and parking, and fill a base village with lodges, hotels, rentals and restaurants. Guests have names, skill, a budget and thoughts. You set ticket and pass prices and watch the money.</p>
<p>For: tycoon and management players who want guests, staff, prices and a village to grow.</p>
{cta(CHAIRLINE, "tycoon", "sl-site-vs", "Chairline on the App Store")}
</section>
</div>
<h2>Side by side</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Snowline</th><th>Chairline</th></tr></thead>
<tbody>
<tr><td data-label="">What you do</td><td data-label="Snowline">Draw trails down and lifts up; read the lines and the weather</td><td data-label="Chairline">Build a whole resort: land, lifts, runs, roads, paths, parking, buildings, rides</td></tr>
<tr><td data-label="">Money</td><td data-label="Snowline">None. An allowance of trail and kits, topped up each night</td><td data-label="Chairline">Yes. Ticket, lesson and season pass prices; every building shows what it earns. Sandbox mode has unlimited money</td></tr>
<tr><td data-label="">People</td><td data-label="Snowline">Hundreds of tiny skiers of five kinds who pick runs that suit them</td><td data-label="Chairline">Guests with a name, skill, budget, thoughts and a journey; families arrive together; ski patrol</td></tr>
<tr><td data-label="">Look</td><td data-label="Snowline">Illustrated, top down</td><td data-label="Chairline">3D, with a camera you move around the mountain</td></tr>
<tr><td data-label="">Mountains</td><td data-label="Snowline">Fourteen: five to start, nine earned in the Lodge</td><td data-label="Chairline">Thirteen, six of them real Colorado terrain</td></tr>
<tr><td data-label="">Ways to play</td><td data-label="Snowline">Journey (five chapters, medals), Zen (no fail), Daily Peak (one mountain a day)</td><td data-label="Chairline">Scenarios (a mountain with a goal), a new resort where you earn your money, or Sandbox; three resorts saved side by side</td></tr>
<tr><td data-label="">Devices</td><td data-label="Snowline">iPhone (landscape) and iPad</td><td data-label="Chairline">iPhone (landscape)</td></tr>
<tr><td data-label="">Price model</td><td data-label="Snowline">Pay once. No ads, no in-app purchases</td><td data-label="Chairline">Pay once. No ads, no in-app purchases</td></tr>
<tr><td data-label="">Offline</td><td data-label="Snowline">Yes</td><td data-label="Chairline">Yes</td></tr>
</tbody></table></div>
{img("cl-", "N04", "A Chairline base area in 3D: a rentals hut with skis in a rack, a chairlift station, a ticket booth and guests in ski gear walking to the lift.", "Chairline: rentals beside the lift. Captured from the game with the on-screen controls hidden.")}
{img("sl-", "queue", "A Snowline lift line: skiers crowd the bottom of Bunny Tow and a panel shows a 37 minute queue.", "Snowline: tap a lift to see why its line is long.")}
<h2>Why two games?</h2>
<p>Snowline came first, as a small drawing game. The ideas that would have turned it into a full tycoon, such as guests, money, buildings and a village, went into a separate game instead, so Snowline could stay small and calm. That game is Chairline.</p>
"""
    page("snowline-or-chairline.html", "Snowline or Chairline: which ski resort game is for you?",
         "Snowline is a calm draw-the-trails puzzle with no money. Chairline is a 3D ski resort tycoon with guests and prices. Both pay once, no ads, offline.",
         "snowline-or-chairline", body)


def builder() -> None:
    body = f"""<h1>Ski resort builder games for iPhone and iPad</h1>
<p class="updated">What they are, and two we make</p>
<p class="lede">A ski resort builder gives you a mountain and asks you to make it work: where the lifts go, which runs suit which skiers, and what happens when the lines get long or the snow runs thin. On the App Store the genre splits into two kinds, and it helps to know which one you want.</p>
<h2>Two kinds of ski resort game</h2>
<p><strong>Network builders</strong> are about the shape of the resort. You lay out runs and lifts and watch traffic flow through them, like a transit puzzle on snow. Sessions are short and there is little or no money to manage.</p>
<p><strong>Tycoons</strong> are about running the business. You buy land, build lodges and shops, set prices, hire staff and keep guests happy enough to come back. They take longer and reward planning.</p>
<p>Within the first kind, it's fair to ask how much of the skiing is real. We wrote that up in <a href="realistic-ski-resort-game.html">Is there a realistic ski resort game?</a></p>
<p>Most ski games on the App Store are free to download and earn money through ads or in-app purchases. If you would rather pay once and own the whole game, that narrows the list a lot.</p>
<h2>Snowline: the network builder</h2>
{img("sl-", "features-junction", "A Snowline resort from above: green runs through snowy forest, skiers, a gondola and chairlifts.", "Snowline on iPhone, mid-morning.", lazy=False)}
<p>Snowline is a calm ski resort builder for iPhone and iPad. Draw trails downhill with one finger, draw lifts between two points, and hundreds of tiny skiers pick runs that suit them. The ground sets every trail's grade. Tap a lift to see its line, arrivals each hour, capacity and what would help. The forecast warns of storms, wind and warm spells. There is no money: you build from an allowance and choose a delivery each night.</p>
<ul>
<li>Journey: five mountains with bronze, silver and gold.</li>
<li>Zen: no clock and no way to fail.</li>
<li>Daily Peak: one mountain a day, the same for everyone.</li>
</ul>
{cta(SNOWLINE, "tycoon", "sl-site-builder", "See Snowline on the App Store")}
<h2>Chairline: the tycoon</h2>
{img("cl-", "N01", "A Chairline base lodge in 3D with skiers and a snowboarder heading down a groomed run towards the village and lift.", "Chairline on iPhone: the base lodge and village. Captured with the on-screen controls hidden.")}
<p>Chairline is a 3D ski resort construction and management game for iPhone. Pick one of thirteen mountains, six of them real Colorado terrain. Shape the land, place lifts and their towers, design runs piece by piece, and build roads, footpaths, parking, lodges, hotels, ski schools, shops and a mountain coaster. Guests each have a name, a skill level, a budget and opinions, and you set the ticket, lesson and pass prices.</p>
{cta(CHAIRLINE, "tycoon", "sl-site-builder", "See Chairline on the App Store")}
<h2>How to choose</h2>
<p>If you want to draw and watch, with no menus of numbers, start with Snowline. If you want to grow a business and see what every guest thinks, start with Chairline. The <a href="snowline-or-chairline.html">side-by-side page</a> has the details.</p>
<h2>Questions</h2>
{faq([
    ("Do these games have ads or in-app purchases?", "No. Snowline and Chairline are paid once. Neither has ads, in-app purchases or an account."),
    ("Do they work offline?", "Yes, both play fully offline. Your resorts are saved on your device."),
    ("Do they run on iPad?", "Snowline is made for iPhone and iPad. Chairline is made for iPhone, played in landscape."),
    ("Is there a ski resort builder on Android?", "Not from us. Snowline and Chairline are on the App Store only."),
])}"""
    page("ski-resort-builder-game.html", "Ski resort builder games for iPhone and iPad",
         "Ski resort builders on the App Store come in two kinds: calm network puzzles and full tycoons. Here is how to choose, and two you can pay once for.",
         "ski-resort-builder-game", body)


def realistic() -> None:
    body = f"""<h1>Is there a realistic ski resort game for iPhone and iPad?</h1>
<p class="updated">Slopes, lift lines, wind and snow, compared with the real thing</p>
<p class="lede">Yes, if you mean how the mountain behaves. Snowline: Ski Resort Builder, a game for iPhone and iPad, is drawn like an illustration, but its slopes, lift lines, wind and snow follow rules a skier will recognize. Here they are, next to how a real mountain works, along with what the game leaves out.</p>
<h2>How steep is a blue run?</h2>
<p>Ski areas talk about slope in percent: how many feet you drop for every 100 feet forward. As a rough guide in North America, greens are under 25 percent, blues run from 25 to 40, and blacks are steeper than 40. Each resort rates its runs against its own mountain, so a blue at one can feel like a black at another.</p>
<p>Snowline uses degrees, and its limits land in the same place:</p>
<div class="table-wrap"><table>
<thead><tr><th>Trail</th><th>In Snowline</th><th>As a percent grade</th></tr></thead>
<tbody>
<tr><td data-label="Trail">Green circle</td><td data-label="In Snowline">Up to 14 degrees</td><td data-label="As a percent grade">Up to about 25%</td></tr>
<tr><td data-label="Trail">Blue square</td><td data-label="In Snowline">14 to 22 degrees</td><td data-label="As a percent grade">About 25% to 40%</td></tr>
<tr><td data-label="Trail">Black diamond</td><td data-label="In Snowline">22 to 30 degrees</td><td data-label="As a percent grade">About 40% to 58%</td></tr>
<tr><td data-label="Trail">Double black diamond</td><td data-label="In Snowline">Over 30 degrees</td><td data-label="As a percent grade">Over about 58%</td></tr>
</tbody></table></div>
<p>The rating comes from how steep the run stays, not from its one steepest spot. A much steeper pitch, a cliff right beside it or tight hairpins can push it up a grade, and so can threading it through the trees. You can also make a steep face easier the way trail builders do: cut across it instead of straight down.</p>
{img("sl-", "drawing-twinSaddle", "Drawing an expert trail in Snowline: a dark line down a rocky slope, with a card reading Expert, 454 meters, 174 meter drop, mostly 28 degrees, and a warning that a cliff beside the line rates it harder.", "Mostly 28 degrees would be a black diamond. The cliff beside it makes this one harder.", lazy=False)}
<h2>Why is the lift line so long?</h2>
<p>A lift line is simple math. Divide the people waiting by how many the lift carries in an hour. If 300 people are waiting for a chair that carries 2,400 an hour, the wait is 300 &divide; 2,400 of an hour, or about seven and a half minutes.</p>
<p>The same sum tells you when a line will never clear. If more people arrive each hour than the lift can carry, it grows until something changes. Snowline works this way. Tap a lift and you see skiers arriving per hour, skiers carried per hour, and an idea for what would help.</p>
{img("sl-", "queue", "A crowd of skiers at the bottom of a surface lift called Bunny Tow, with a panel showing a 37 minute queue, 26 skiers arriving an hour against a capacity of 25.", "26 arriving, 25 carried. One extra skier an hour, and the line only grows.")}
<h2>Wind and snow</h2>
<ul>
<li><strong>Wind hold.</strong> Real lifts stop when wind makes them unsafe, and lifts on open ridges stop first. In Snowline, wind stops the exposed lifts and leaves sheltered ones running.</li>
<li><strong>Storms.</strong> High open ground closes in a storm. A patrol outpost helps its area stay open, and avalanche control helps in a severe one.</li>
<li><strong>Warm days.</strong> Low, sunny slopes lose their snow first, as they do in spring.</li>
<li><strong>Grooming.</strong> Beginners want smooth runs, while experts go looking for powder and moguls. You can't please both on the same trail.</li>
</ul>
<h2>What the game leaves out</h2>
<p>A ski day passes in about four minutes. The mountains are made up, the crowds are smaller than a real resort's, and there are no tickets, wages or prices. The cards show meters, not feet. Real wind and avalanche calls are made by trained people with far more to go on, so please don't plan a trip with it.</p>
<h2>Who it is for, and who it is not for</h2>
<p>It's for skiers who look up from the chair and wonder why the line is long or why that run is a blue. It's not for you if you want to ski the runs yourself, or if real means lifelike 3D. <a href="snowline-or-chairline.html">Chairline</a>, our 3D tycoon for iPhone, is closer to that, and it lets you ride down your own runs.</p>
{cta(SNOWLINE, "skiers", "sl-site-skiers", "See Snowline on the App Store")}
<h2>Questions</h2>
{faq([
    ("Can I ski the runs myself in Snowline?", "No. You draw the trails and lifts and watch other people ski them. In Chairline, from the same maker, you can ride down your own runs."),
    ("Does Snowline use real mountains?", "No. Its fourteen mountains are invented. Six of Chairline's thirteen mountains use real Colorado terrain."),
    ("Do the trail ratings match my home resort?", "Roughly. The steepness limits are close to the common North American guide, but every resort rates its runs against its own mountain."),
    ("Do skiers in the game choose runs like real skiers?", "They pick runs that suit them. There are five kinds: first-timers, families, cruisers, experts and adventurers. If a run is too hard for the people on it, you'll hear about it."),
])}"""
    page("realistic-ski-resort-game.html", "Is there a realistic ski resort game for iPhone?",
         "How steep a blue run is, why lift lines grow and what wind does to a chairlift, and how Snowline, a ski resort game for iPhone and iPad, handles each one.",
         "how-snowline-plays", body)


def mini_metro() -> None:
    body = f"""<h1>Is there a game like Mini Metro, but with skiing?</h1>
<p class="updated">What carries over, what doesn't, and how to fix a bottleneck</p>
<p class="lede">Yes. Snowline: Ski Resort Builder is a puzzle game for iPhone and iPad where you draw ski trails and lifts instead of subway lines. Skiers fill up whatever you draw, lines form, and you rework the network with the few pieces you have. We make Snowline, and we have no connection with Mini Metro.</p>
<h2>What's the same, and what isn't</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Mini Metro</th><th>Snowline</th></tr></thead>
<tbody>
<tr><td data-label="">You draw</td><td data-label="Mini Metro">Subway lines between stations</td><td data-label="Snowline">Trails down and lifts up</td></tr>
<tr><td data-label="">The pressure</td><td data-label="Mini Metro">A city that keeps growing, with new stations opening</td><td data-label="Snowline">More skiers each day, and the weather</td></tr>
<tr><td data-label="">What's limited</td><td data-label="Mini Metro">Limited resources, with upgrades to choose</td><td data-label="Snowline">Trail length, lifts and building kits, with one delivery to choose each night</td></tr>
<tr><td data-label="">The map</td><td data-label="Mini Metro">Real-world cities, with random growth</td><td data-label="Snowline">Fourteen invented mountains, where the slope matters</td></tr>
<tr><td data-label="">Ways to play</td><td data-label="Mini Metro">Normal, Endless, Extreme, Creative, Daily Challenge</td><td data-label="Snowline">Journey with medals, Zen with no way to fail, Daily Peak</td></tr>
</tbody></table></div>
<p class="note">Mini Metro details are from its App Store page on December 23, 2026. Mini Metro belongs to Dinosaur Polo Club.</p>
<p>The biggest difference is the ground. A subway line can head almost any way you like. On a mountain, skiers only go down, lifts only go up, and where you put a run decides who can ski it. A direct line down a steep face is short, but beginners can't use it.</p>
{img("sl-", "features-junction", "A busy corner of a Snowline resort: green runs crossing a forest, skiers on the snow, a gondola and chairlifts climbing beside a blue trail.", "Runs and lifts meet here, so this is where a line forms first.", lazy=False)}
<h2>How to fix a bottleneck</h2>
<p>This works in Snowline, and the idea is the same in any network puzzle. Look at two numbers: how many arrive each hour, and how many get through.</p>
<p>Say a lift carries 30 skiers an hour and 40 arrive. Ten more join the line than leave it, every hour. After three hours, 30 people are waiting, and the last one waits an hour. No amount of patience fixes that. You have four real choices:</p>
<ol>
<li><strong>Carry more.</strong> An upgrade doubles a chair's seats. At 60 an hour against 40, that line of 30 clears in an hour and a half.</li>
<li><strong>Add a second way up.</strong> A new lift nearby splits the crowd. It works best if it reaches different runs, so people have a reason to choose it.</li>
<li><strong>Send fewer people there.</strong> If three trails end at the same lift, move the end of one to a quieter lift.</li>
<li><strong>Split by skill.</strong> Give beginners their own lift and gentle run, so they aren't in the same line as everybody else.</li>
</ol>
<p>Then look again, because a fix moves the crowd. A bigger lift puts more skiers on the runs below it, and those runs can get packed. Fix the longest line first, wait half a day, and see where the next one forms.</p>
{img("sl-", "queue", "A Snowline lift line with a panel showing a 37 minute queue, 26 skiers arriving an hour and a capacity of 25.", "Tap a lift to see both numbers: 26 arriving, 25 carried.")}
<h2>Who it is for, and who it is not for</h2>
<p>Snowline suits people who like to look at a tangle and work out which line to move. Seasons are short, it plays offline, and you can pause any time. It's not for you if you want trains and stations, a business with money, or an endless race against the clock. For staff, prices and a village, look at <a href="snowline-or-chairline.html">Chairline</a> instead. Snowline is on the App Store only, so there's no Android version.</p>
{cta(SNOWLINE, "puzzle", "sl-site-minimetro", "See Snowline on the App Store")}
<h2>Questions</h2>
{faq([
    ("Is Snowline made by the Mini Metro team?", "No. Snowline is made by an independent developer. Mini Metro is made by Dinosaur Polo Club."),
    ("Can you lose in Snowline?", "Yes, in a scored season. If visitors stay unhappy for too long, the resort closes. In Zen you can't fail at all."),
    ("Is there a daily challenge?", "Yes. Daily Peak is one mountain a day, and it's the same for every player."),
    ("Does Snowline have ads or in-app purchases?", "No. You pay once, and there are no ads, no in-app purchases and no account."),
])}
"""
    page("games-like-mini-metro-skiing.html", "Is there a game like Mini Metro, but with skiing?",
         "Yes: Snowline, where you draw ski trails and lifts instead of subway lines on iPhone and iPad. What carries over, what doesn't, and how to fix a bottleneck.",
         "snowline-or-chairline", body)


def skifree() -> None:
    body = f"""<h1>Games like SkiFree or Snowtopia on iPhone</h1>
<p class="updated">What each one is, and what to play instead</p>
<p class="lede">Two ski games come up again and again when people ask what to play: SkiFree and Snowtopia. Neither is on the iPhone App Store as far as we can find (we searched the US store on December 11, 2026). Here is what each one is, and what fills the same gap on a phone.</p>
<h2>If you mean SkiFree</h2>
<p>SkiFree is a small Windows game from 1991, made by Chris Pirih and shipped in Microsoft Entertainment Pack 3. You ski down a mountain, dodge trees and other obstacles, and sooner or later the yeti comes after you. It is about skiing, not about building anything.</p>
<p>Our games are not like that: in Snowline and Chairline you build the resort and other people ski it. If you want to ski yourself on iPhone, search the App Store for skiing games; Grand Mountain Adventure is one of the best known.</p>
<p>The one overlap: Chairline lets you ride your own lifts and ski down your own runs from the skier's view once you have built them.</p>
<h2>If you mean Snowtopia</h2>
<p>Snowtopia: Ski Resort Builder is a ski resort management game for PC, sold on Steam and the Epic Games Store. You plan slopes and lifts, place buildings and look after visitors.</p>
<p>On iPhone, the closest thing we make is <strong>Chairline</strong>: a 3D ski resort tycoon where you shape the land, build lifts tower by tower, lay roads, paths and parking, fill a village with lodges, rentals and restaurants, and set ticket and pass prices for guests who each have a name, a skill level, a budget and opinions.</p>
{img("cl-", "N05", "A Chairline parking lot full of cars beside a groomed run, guests in ski gear walking to the slopes.", "Chairline: roads and parking bring guests to the resort. Captured with the on-screen controls hidden.", lazy=False)}
{cta(CHAIRLINE, "builders", "sl-site-skifree", "See Chairline on the App Store")}
<p>If what you liked was laying out runs and lifts and seeing where the crowds go, without money to manage, try <strong>Snowline</strong>: you draw trails and lifts with a finger on a small illustrated mountain and watch hundreds of skiers use them.</p>
{img("sl-", "queue", "A Snowline lift line with a panel showing demand of 26 skiers an hour against a capacity of 25.", "Snowline: lift lines come from real demand and real capacity.")}
{cta(SNOWLINE, "puzzle", "sl-site-skifree", "See Snowline on the App Store")}
<h2>Side by side</h2>
<div class="table-wrap"><table>
<thead><tr><th>Game</th><th>What you do</th><th>Where</th></tr></thead>
<tbody>
<tr><td data-label="Game">SkiFree (1991)</td><td data-label="What you do">Ski downhill, dodge obstacles and the yeti</td><td data-label="Where">Windows</td></tr>
<tr><td data-label="Game">Snowtopia: Ski Resort Builder</td><td data-label="What you do">Build and manage a ski resort</td><td data-label="Where">PC (Steam, Epic Games Store)</td></tr>
<tr><td data-label="Game">Chairline: Ski Resort Tycoon</td><td data-label="What you do">Build and manage a 3D ski resort with guests, prices and a village</td><td data-label="Where">iPhone</td></tr>
<tr><td data-label="Game">Snowline: Ski Resort Builder</td><td data-label="What you do">Draw trails and lifts; a calm puzzle with no money</td><td data-label="Where">iPhone and iPad</td></tr>
</tbody></table></div>
<p class="note">SkiFree, Snowtopia and Grand Mountain Adventure belong to their makers. We have no connection with them; they are named here only to describe what each one is.</p>
"""
    page("games-like-skifree-snowtopia.html", "Games like SkiFree or Snowtopia on iPhone",
         "SkiFree and Snowtopia are not on the iPhone App Store. What each one is, and the ski resort builders you can play on iPhone instead, paid once with no ads.",
         "games-like-skifree-snowtopia", body)


def offline() -> None:
    body = f"""<h1>Offline games for a ski trip</h1>
<p class="updated">For the plane, the lodge and the lift line</p>
<p class="lede">Ski trips are full of dead time with no signal: the flight, the drive up the canyon, the hotel room after dinner, the lodge while someone finds their gloves. A game for that time has to work with no connection, not drain you with ads, and make sense in short bursts. Here are two we make for exactly that, both about ski resorts.</p>
<h2>What to look for</h2>
<ul>
<li><strong>Really offline.</strong> Some games open without signal but lock features, or show ads that need a connection. Check the App Store listing for "plays offline", and switch on airplane mode before you leave to test it.</li>
<li><strong>Nothing to buy mid-game.</strong> In-app purchases and ads are worse on a trip, when the store may not load.</li>
<li><strong>A save you can put down.</strong> You will be interrupted. A game that pauses at any time and saves on the device is the one you finish.</li>
</ul>
<h2>Snowline</h2>
{img("sl-", "night", "The end of a day in Snowline: a card offering a trail crew or a lift crew for tomorrow, over a dusk view of the mountain.", "Each day ends with one choice for tomorrow. A natural place to stop.", lazy=False)}
<p>A calm ski resort builder for iPhone and iPad. Draw trails and lifts, watch the skiers, plan around the weather. It plays fully offline, has no ads, no in-app purchases and no account, and saves on your device. Pause any time. Daily Peak gives you a new mountain each day, the same one every other player gets.</p>
{cta(SNOWLINE, "winter", "sl-site-offline", "See Snowline on the App Store")}
<h2>Chairline</h2>
{img("cl-", "N06", "Chairline at dusk: lights on in the base lodge and shops, cars in the lot, a guest carrying skis under a street lamp.", "Chairline at dusk. Captured from the game with the on-screen controls hidden.")}
<p>A 3D ski resort tycoon for iPhone. Build lifts, runs, roads and a village, set prices and read what your guests think. It has no network code at all, no ads and no in-app purchases, and keeps three resorts saved side by side on the phone.</p>
{cta(CHAIRLINE, "season", "sl-site-offline", "See Chairline on the App Store")}
<h2>Questions</h2>
{faq([
    ("Do they need an internet connection the first time?", "Only to download from the App Store. After that both games play with no connection."),
    ("Do they collect data?", "No. Neither game collects data, and both keep your resorts on your device."),
    ("Which one for a short flight?", "Snowline. A Daily Peak or a Journey chapter is a few in-game days, and you can pause and pick it up later. Chairline is a longer build."),
])}"""
    page("offline-games-ski-trip.html", "Offline games for a ski trip: two ski resort builders",
         "Games for the plane, the lodge and the lift line: two ski resort builders that play fully offline, with no ads or in-app purchases. For iPhone and iPad.",
         "offline-games-ski-trip", body)


def cozy() -> None:
    body = f"""<h1>Cozy builder games with no ads or in-app purchases</h1>
<p class="updated">A ski resort you can build at your own pace</p>
<p class="lede">A cozy builder should let you relax. Timers, energy bars, ad breaks and a shop that nags you do the opposite. If you want a builder you pay for once and then simply play, here is what to check and one we made for that.</p>
<h2>How to spot one</h2>
<ul>
<li>On the App Store page, look for "In-App Purchases" next to the Get button. If it is there, the game sells something inside.</li>
<li>Read the privacy section. "Data Not Collected" is a good sign there are no ad networks.</li>
<li>A paid price with no "In-App Purchases" line usually means the whole game is included.</li>
</ul>
<h2>Snowline</h2>
{img("sl-", "drawing-twinSaddle", "Drawing a trail in Snowline: a winding expert run down a snowy slope, with a card showing its length, drop and pitch.", "Draw a trail with one finger. The card shows the run as you draw.", lazy=False)}
<p>Snowline is a calm ski resort builder for iPhone and iPad. You draw trails down a little mountain and lifts back up, then watch hundreds of tiny skiers ski them. Snow falls, the forecast changes the day, and each night you pick a delivery for tomorrow.</p>
<p><strong>Zen</strong> is the cozy mode: no clock, no way to fail, build for as long as you like. Five mountains are open from the start; nine more, including a volcano, a frozen lake and a glacier, open in the Lodge with acclaim you earn by playing seasons.</p>
<ul>
<li>One price. No ads, no in-app purchases, no account.</li>
<li>No timers or energy. Pause any time, undo anything.</li>
<li>Plays offline. Collects no data.</li>
<li>Separate music and effects volumes, a haptics switch, and Reduce Motion stills the snowfall.</li>
</ul>
{cta(SNOWLINE, "cozy", "sl-site-cozy", "See Snowline on the App Store")}
<p>Prefer a bigger build with a village, guests and a coaster? <a href="snowline-or-chairline.html">Chairline</a> has a Sandbox mode with unlimited money and no goal.</p>
"""
    page("cozy-builder-games-no-ads.html", "Cozy builder games with no ads or in-app purchases",
         "How to spot a cozy builder with no ads or in-app purchases, and Snowline: a calm ski resort builder for iPhone and iPad with a Zen mode and no way to fail.",
         "cozy-builder-games-no-ads", body)


def guides_index() -> None:
    items = "".join('<li><a href="%s">%s</a></li>' % (f, html.escape(t)) for f, t in GUIDES)
    body = f"""<h1>Guides</h1>
<p class="updated">Ski resort games, explained plainly</p>
<p class="lede">Short pages that answer what people ask about ski resort games on iPhone and iPad, from the maker of Snowline and Chairline. Every picture is a real capture of the game.</p>
<ul class="guide-list">{items}</ul>
"""
    page("guides.html", "Guides: ski resort games for iPhone and iPad",
         "Guides to ski resort builder games on iPhone and iPad: how Snowline plays, Snowline or Chairline, offline games for a ski trip and cozy builders without ads.",
         "guides", body, with_more=False)


def sitemap() -> None:
    files = ["", "guides.html"] + [f for f, _ in GUIDES] + [
        "press.html", "support.html", "privacy-policy.html", "terms-of-service.html",
        "index.de.html", "index.es.html", "index.fr.html", "index.it.html", "index.ja.html",
        "index.ko.html", "index.pt.html", "index.zh.html"]
    for f in files:
        assert f == "" or (ROOT / f).exists(), f
    fresh = {"", "guides.html"} | {f for f, _ in GUIDES} | {f for f in files if f.startswith("index.")}
    urls = "".join(
        "  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (SITE, f, UPDATED if f in fresh else UNCHANGED)
        for f in files)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls,
        encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE, encoding="utf-8")


def apply_pt() -> None:
    """With PT set, add it to every App Store link on the hand-made pages too (index pages, press, support)."""
    if not PT:
        return
    for path in ROOT.glob("*.html"):
        text = path.read_text(encoding="utf-8")
        new = re.sub(r'(https://apps\.apple\.com/(?:[a-z]{2}/)?app/id\d+)\?(?!pt=)', r"\1?pt=%s&amp;" % PT, text)
        if new != text:
            path.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    how_snowline()
    versus()
    builder()
    realistic()
    mini_metro()
    skifree()
    offline()
    cozy()
    guides_index()
    sitemap()
    apply_pt()
    print("wrote", len(GUIDES) + 1, "pages, sitemap.xml, robots.txt")
