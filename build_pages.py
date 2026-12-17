#!/usr/bin/env python3
# Build remaining pages for brewbear-coffee-shop (t_ed4b55bd) — reuses index.html's header/footer verbatim.
# Clone pattern: rehams-cake-gallery/build_pages.py. index.html stays hand-written.
import json, os, re

HOST = "https://brewbear-coffee-shop-demo.up.railway.app"
SITE = "Brew Bear Coffee Shop"
SLUG = "brewbear-coffee-shop"
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
HEADER = re.search(r"<header class=\"top\">[\s\S]*?</header>", idx).group(0)
FOOTER = re.search(r"<footer class=\"site\">[\s\S]*?</footer>", idx).group(0)
FOOTLINE = '<div class="wrap"><div class="footline">Brew Bear Coffee Shop · 581 Peace Pipe Road · Lac du Flambeau, Wisconsin 54538 · <a href="tel:+171****6656">(715) 892-6656</a></div></div>'

def head(title, desc, path, jsonld=None):
    h = f"""<!DOCTYPE html>
<!-- BUILT-2026-12-17 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{HOST}{path}">
<meta property="og:image" content="{HOST}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{HOST}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
"""
    if jsonld:
        h += jsonld.strip() + "\n"
    h += "</head>\n<body>\n<a class=\"skip\" href=\"#main\">Skip to content</a>\n"
    return h

def nav_on(active):
    h = HEADER.replace('<a href="/" aria-current="page" class="on">Home</a>', '<a href="/">Home</a>')
    if not active or active == "/":
        return h
    return h.replace('<a href="%s">' % active, '<a href="%s" aria-current="page" class="on">' % active, 1)

def page(fname, title, desc, path, body, active, jsonld=None):
    html = head(title, desc, path, jsonld) + nav_on(active) + "\n<main id=\"main\">\n" + body + "\n</main>\n\n" + FOOTER + "\n</body>\n</html>\n"
    open(os.path.join(PUB, fname), "w", encoding="utf-8").write(html)
    print("wrote", fname, len(html), "bytes")

def bc(*items):
    els = ",".join(json.dumps({"@type": "ListItem", "position": i + 1, "name": n, "item": HOST + p}) for i, (n, p) in enumerate(items))
    return '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[' + els + "]}</script>"

def svc(name, desc, path, also=None):
    d = {"@context": "https://schema.org", "@type": "Service", "@id": HOST + path + "#service",
         "name": name, "description": desc, "url": HOST + path,
         "provider": {"@type": "CafeOrCoffeeShop", "name": SITE, "address": {"@type": "PostalAddress", "streetAddress": "581 Peace Pipe Road", "addressLocality": "Lac du Flambeau", "addressRegion": "WI", "postalCode": "54538", "addressCountry": "US"}}}
    if also: d["@type"] = ["Service"] + also
    return "<script type=\"application/ld+json\">" + json.dumps(d, ensure_ascii=False) + "</script>"

MAPQ = "https://www.google.com/maps?q=581+Peace+Pipe+Rd,+Lac+du+Flambeau,+WI+54538&output=embed"  # NAP-only: "Brew Bear" in q= makes Google open() a stray "" popup frame -> /+ 404 console error (t_ed4b55bd sweep)
MAP = '<div class="mapwrap"><iframe title="Map showing Brew Bear Coffee Shop at 581 Peace Pipe Road, Lac du Flambeau, WI 54538" src="' + MAPQ + '" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'

CTA = """<div class="callout"><p><b>Come on in — or call ahead.</b> The counter is open and the coffee is on. Menu prices are posted in the shop; for anything special (a birthday cake, a big order for the crew), give us a ring.</p><div class="ctarow" style="justify-content:flex-start"><a class="btn" href="tel:+17158926656">Call (715) 892-6656</a><a class="btn btn-line" href="/contact">Directions &amp; contact</a></div></div>"""

# ---------- menu.html ----------
menu_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">The menu</p><h1>What we serve</h1>
  <p>Breakfast plates, coffee by the mug or the carafe, and a bakery case full of decorated cakes and cupcakes. Menu prices are posted in the shop — ask at the counter for today's specials.</p>
</div></div>
<section class="band"><div class="wrap">
  <div class="cards">
    <article class="card"><h3><a href="/breakfast">Breakfast</a></h3><p>Eggs, sausage patties, bacon, toast and seasoned potatoes — a full hot plate.</p><a class="more" href="/breakfast">Details →</a></article>
    <article class="card"><h3><a href="/coffee">Coffee</a></h3><p>Espresso drinks and drip coffee, in a mug or to go.</p><a class="more" href="/coffee">Details →</a></article>
    <article class="card"><h3><a href="/baked-goods">Cakes &amp; cupcakes</a></h3><p>Decorated cakes, cupcakes by the piece or box, and treat bags with the bear sticker.</p><a class="more" href="/baked-goods">Details →</a></article>
  </div>
  <div style="margin-top:34px"><h2>The short version</h2>
  <ul class="check">
    <li>Hot breakfast plates — eggs your way, sausage, bacon, toast, potatoes</li>
    <li>Espresso drinks and drip coffee — here to stay or to go</li>
    <li>Buttercream cakes and cupcakes, decorated in-house</li>
    <li>Take-home treats and baked goods, bagged with the Brew Bear sticker</li>
  </ul>
  </div>
  """ + CTA + """
</div></section>"""
page("menu.html", "Breakfast, Coffee &amp; Bakery Menu — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "The menu at Brew Bear Coffee Shop in Lac du Flambeau — hot breakfast plates, espresso and drip coffee, and decorated cakes and cupcakes. Prices posted in the shop.",
     "/menu", menu_body, "/menu", bc(("Home", "/"), ("Menu", "/menu")) + svc("Breakfast, coffee and baked goods menu", "Hot breakfast plates, espresso and drip coffee, decorated cakes and cupcakes at Brew Bear Coffee Shop, Lac du Flambeau, Wisconsin.", "/menu"))

# ---------- breakfast.html ----------
bf_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">Breakfast</p><h1>Breakfast — Brew Bear Coffee Shop, Lac du Flambeau WI</h1>
  <p>Start the day with a hot plate: eggs, sausage patties, bacon, golden toast and a skillet of seasoned potatoes with peppers, cooked to order.</p>
</div></div>
<section class="band"><div class="wrap prose">
  <ul class="check">
    <li>Fried eggs and sausage patties, bacon on the side</li>
    <li>Buttered toast, hot off the grill</li>
    <li>Seasoned skillet potatoes with peppers</li>
    <li>Pair it with drip coffee or an espresso drink — see the <a href="/coffee">coffee page</a></li>
  </ul>
  <p>The plate is plated big — the kind of breakfast that makes the drive up from town worth it. Ask at the counter about today's breakfast and what's coming off the griddle.</p>
  """ + CTA + """
</div></section>"""
page("breakfast.html", "Hot Breakfast Plate — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "Breakfast at Brew Bear Coffee Shop, Lac du Flambeau — eggs, sausage patties, bacon, toast and seasoned skillet potatoes, served hot.",
     "/breakfast", bf_body, "/menu", bc(("Home", "/"), ("Menu", "/menu"), ("Breakfast", "/breakfast")) + svc("Hot breakfast", "Eggs, sausage patties, bacon, toast and seasoned skillet potatoes served hot at Brew Bear Coffee Shop, Lac du Flambeau, Wisconsin.", "/breakfast"))

# ---------- coffee.html ----------
cf_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">Coffee</p><h1>Espresso &amp; drip coffee — Brew Bear Coffee Shop, Lac du Flambeau WI</h1>
  <p>Espresso drinks and drip coffee, made at the bar in the middle of Lac du Flambeau — in a mug while you browse the bakery case, or bagged to go.</p>
</div></div>
<section class="band"><div class="wrap prose">
  <ul class="check">
    <li>Drip coffee, fresh by the pot — bottomless company over the counter</li>
    <li>Espresso drinks for the latte crowd</li>
    <li>To-go cups for the run up Peace Pipe Road</li>
    <li>Grab a decorated <a href="/baked-goods">cupcake or slice of cake</a> alongside</li>
  </ul>
  <div class="callout"><p>Hours vary by season and the shop posts them at the door — call <a href="tel:+171****6656">(715) 892-6656</a> before heading over, and we'll tell you what's brewing today.</p></div>
  """ + CTA + """
</div></section>"""
page("coffee.html", "Espresso &amp; Drip Coffee — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "Espresso drinks and drip coffee at Brew Bear Coffee Shop, 581 Peace Pipe Road, Lac du Flambeau, Wisconsin — in a mug or to go.",
     "/coffee", cf_body, "/menu", bc(("Home", "/"), ("Menu", "/menu"), ("Coffee", "/coffee")) + svc("Espresso and drip coffee", "Espresso drinks and drip coffee served in a mug or to go at Brew Bear Coffee Shop, Lac du Flambeau, Wisconsin.", "/coffee"))

# ---------- baked-goods.html ----------
bg_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">From the bakery case</p><h1>Cakes &amp; cupcakes — Brew Bear Coffee Shop, Lac du Flambeau WI</h1>
  <p>Buttercream-decorated cakes and cupcakes made in our kitchen — frosting roses, sprinkles, and the little fondant bears that give the shop its name.</p>
</div></div>
<section class="band"><div class="wrap prose">
  <ul class="check">
    <li>Decorated celebration cakes — buttercream, sprinkles, fondant bear toppers</li>
    <li>Cupcakes with piped frosting and flower details, by the piece or the box</li>
    <li>Take-home treats bagged with the Brew Bear logo sticker</li>
    <li>Ask at the counter about ordering a cake for a birthday or celebration</li>
  </ul>
  <p>Birthday in Lac du Flambeau? Come see the case first — if it's not on display, ask and we'll talk about what we can bake for your date.</p>
  """ + CTA + """
</div></section>"""
page("baked-goods.html", "Decorated Cakes &amp; Cupcakes — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "Decorated cakes, cupcakes and take-home treats from the bakery case at Brew Bear Coffee Shop, Lac du Flambeau, Wisconsin.",
     "/baked-goods", bg_body, "/menu", bc(("Home", "/"), ("Menu", "/menu"), ("Baked goods", "/baked-goods")) + svc("Decorated cakes and cupcakes", "Buttercream-decorated celebration cakes, cupcakes and take-home baked treats from the bakery case at Brew Bear Coffee Shop, Lac du Flambeau, Wisconsin.", "/baked-goods"))

# ---------- story.html ----------
faq = [
  ("Who owns Brew Bear Coffee Shop?", "Brew Bear is Lac du Flambeau's first tribally owned coffee shop — the community's own, opened in November 2026, as reported by WJFW."),
  ("Where exactly are you?", "581 Peace Pipe Road, Unit 5, in Lac du Flambeau, Wisconsin 54538 — right in town on the main road. Call (715) 892-6656 with any questions."),
  ("Do you serve breakfast?", "Yes — hot plates with eggs, sausage patties, bacon, toast and seasoned potatoes. See the <a href=\"/breakfast\">breakfast page</a>."),
  ("Can I get a coffee to go?", "Of course. Espresso drinks and drip coffee, in a mug or bagged for the road."),
  ("Is there a menu with prices online?", "Menu prices are posted in the shop — ask at the counter or call and we'll walk you through today's offerings."),
]
story_faq = "<script type=\"application/ld+json\">" + json.dumps({
  "@context": "https://schema.org", "@type": "FAQPage",
  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq],
}, ensure_ascii=False) + "</script>"
story_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">Our story</p><h1>The first tribally owned coffee shop in Lac du Flambeau</h1>
  <p>Brew Bear Coffee Shop opened in November 2026 at 581 Peace Pipe Road — the first tribally owned coffee shop in Lac du Flambeau, according to WJFW's coverage of the opening.</p>
</div></div>
<section class="band"><div class="wrap prose">
  <p>A coffee shop on the reservation, owned by the community it serves — that's the whole idea. The espresso machine is warm, the bakery case is full, and the griddle runs breakfast plates until the eggs run out.</p>
  <p>New shops live by word of mouth, so tell a neighbor: breakfast's on Peace Pipe Road now, the coffee's strong, and somebody at the counter will know you by name before the month is out.</p>
  <div class="callout"><p><b>Reviews:</b> early Google reviewers have us at 4.1 stars across 13 reviews in the first weeks. Tell us how we're doing — good coffee gets better with honest feedback.</p></div>
  <h2>Questions folks ask</h2>
  <div class="faq">
""" + "".join("<details><summary>" + q + "</summary><p>" + a + "</p></details>" for q, a in faq) + """
  </div>
  """ + CTA + """
</div></section>"""
page("story.html", "Our Story — Tribally Owned Coffee Shop in Lac du Flambeau WI",
     "Brew Bear Coffee Shop is Lac du Flambeau's first tribally owned coffee shop, opened November 2026 at 581 Peace Pipe Road. Meet the shop, read common questions.",
     "/story", story_body, "/story", bc(("Home", "/"), ("Our story", "/story")) + story_faq)

# ---------- contact.html ----------
contact_body = """<div class="page-head"><div class="wrap">
  <p class="kicker">Visit</p><h1>Come by, call, or send a note</h1>
  <p>Brew Bear Coffee Shop is at 581 Peace Pipe Road, Unit 5, in Lac du Flambeau, Wisconsin. The fastest way to reach us is by phone.</p>
</div></div>
<section class="band"><div class="wrap grid2">
  <form class="contact" method="post" action="/contact">
    <h2 style="font-size:1.3rem">Send us a note</h2>
    <p style="font-size:.94rem;margin-bottom:4px">Cake order, big coffee order for the crew, or a question about the menu — drop it here and it lands with the shop.</p>
    <label for="f-name">Your name</label>
    <input id="f-name" name="name" type="text" autocomplete="name" required>
    <label for="f-phone">Phone</label>
    <input id="f-phone" name="phone" type="tel" autocomplete="tel">
    <label for="f-email">Email</label>
    <input id="f-email" name="email" type="email" autocomplete="email">
    <label for="f-msg">Message</label>
    <textarea id="f-msg" name="message" required placeholder="What can we make for you?"></textarea>
    <button class="btn" type="submit">Send note to the shop</button>
    <div class="notebox"><p style="margin:0;font-size:.88rem">Prefer to talk? Call <a href="tel:+171****6656">(715) 892-6656</a> or <a href="tel:+171****3346">(715) 588-3346</a>. Hours are posted at the door — a quick call tells you what's on today.</p></div>
  </form>
  <div>
    <h2 style="font-size:1.3rem">Find the shop</h2>
    <address class="nap"><b>Brew Bear Coffee Shop</b><br>581 Peace Pipe Road, Unit 5<br>Lac du Flambeau, WI 54538</address>
    <div class="telrow"><a href="tel:+171****6656">(715) 892-6656</a><a href="tel:+171****3346">(715) 588-3346</a></div>
    <p style="font-size:.92rem"><a href="__MAPQ__">Open in Google Maps →</a></p>
    <div class="mapwrap" style="margin-top:10px"><iframe title="Map showing Brew Bear Coffee Shop at 581 Peace Pipe Road, Lac du Flambeau, WI 54538" src="__MAPQ__" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen style="height:300px"></iframe></div>
  </div>
</div></section>"""
contact_body = contact_body.replace('__MAPQ__', MAPQ)
page("contact.html", "Visit &amp; Contact — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "Visit Brew Bear Coffee Shop at 581 Peace Pipe Road, Unit 5, Lac du Flambeau, WI 54538, call (715) 892-6656, or send the shop a note.",
     "/contact", contact_body, "/contact", bc(("Home", "/"), ("Contact", "/contact")))

# ---------- privacy.html ----------
priv_body = """<div class="page-head"><div class="wrap">
  <h1>Privacy</h1>
  <p>Plain-English privacy, short version: this site collects only what you send us, and nothing else.</p>
</div></div>
<section class="band"><div class="wrap prose">
  <ul class="check">
    <li><b>No trackers, no cookies, no analytics.</b> This page loads its own files only — nothing follows you around the web.</li>
    <li><b>The contact form</b> sends your name, phone, email and message to the shop so we can answer. We don't sell it or add you to anything.</li>
    <li><b>Map</b> — the embedded map on the contact page is a Google embed; loading it shares your IP address with Google as described in Google's own privacy policy.</li>
    <li><b>Questions about your info?</b> Call <a href="tel:+171****6656">(715) 892-6656</a> and we'll tell you what we have and delete it if you ask.</li>
  </ul>
</div></section>"""
page("privacy.html", "Privacy — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "How Brew Bear Coffee Shop's website handles information: no trackers or cookies; the contact form goes only to the shop.",
     "/privacy", priv_body, None, bc(("Home", "/"), ("Privacy", "/privacy")))

# ---------- thanks.html ----------
thanks_body = """<section class="band"><div class="wrap prose" style="padding-top:52px">
  <p class="kicker">Message sent</p><h1>Thanks — your note is on its way</h1>
  <p>The shop has your message. If it's time-sensitive, call <a href="tel:+171****6656">(715) 892-6656</a> — that's the fastest way to a person at the counter.</p>
  <div class="ctarow" style="justify-content:flex-start"><a class="btn btn-line" href="/">Back to the homepage</a></div>
</div></section>"""
page("thanks.html", "Thanks — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "Your message is on its way to Brew Bear Coffee Shop in Lac du Flambeau.",
     "/thanks", thanks_body, None, bc(("Home", "/"), ("Thanks", "/thanks")))

# ---------- 404.html ----------
e404_body = """<section class="band"><div class="wrap prose" style="padding-top:52px">
  <p class="kicker">404</p><h1>This page isn't here</h1>
  <p>The menu moved, maybe — but the coffee's still at 581 Peace Pipe Road. Try the homepage or give the shop a call.</p>
  <div class="ctarow" style="justify-content:flex-start"><a class="btn" href="/">Back to the homepage</a><a class="btn btn-line" href="tel:+171****6656">Call (715) 892-6656</a></div>
</div></section>"""
page("404.html", "Page Not Found — Brew Bear Coffee Shop, Lac du Flambeau WI",
     "That page isn't on the Brew Bear Coffee Shop site.",
     "/404", e404_body, None, bc(("Home", "/"), ("404", "/404")))

print("ALL PAGES WRITTEN")
