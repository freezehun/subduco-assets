"""Builds the Subduco faction page as one line of inline-styled HTML (SWC turns newlines into <br>)."""
import sys

OUT = sys.argv[1]
MAP_IMG = sys.argv[2] if len(sys.argv) > 2 else "MAP_IMAGE_URL"

# palette / type
SERIF = "Georgia,serif"
SANS = "Trebuchet MS,sans-serif"
MONO = "Courier New,monospace"
RED, GOLD, GOLD_T = "#c0392b", "#b8923a", "#d4ab4e"
TXT, DIM, MUTED, HI = "#cfc6bf", "#b9aea6", "#7a6a63", "#f2ebe5"
LINE, LINE2, PANEL = "#2b1c1a", "#1e1513", "#151010"

def h3(title):
    return (f'<h3 style="margin:34px 0 16px;padding:0 0 8px;font-family:{SANS};font-size:17px;font-weight:bold;color:{HI};'
            f'letter-spacing:0.14em;text-transform:uppercase;border-bottom:1px solid {LINE};">'
            f'<span style="color:{RED};font-size:12px;margin-right:12px;">&#9632;</span>{title}</h3>')

def label(text, color=GOLD_T, size=11):
    return (f'<div style="margin:0 0 6px;font-family:{SANS};font-size:{size}px;font-weight:bold;letter-spacing:0.22em;'
            f'text-transform:uppercase;color:{color};">{text}</div>')

BADGE = {
    "ok":   ("#6fcf7f", "#2e6b3a", "#0f1d12"),
    "low":  (GOLD_T, "#6b5420", "#1d170b"),
    "no":   ("#e05a4a", "#5e2620", "#1d0e0c"),
}
def badge(kind, text):
    c, b, bg = BADGE[kind]
    return (f'<span style="padding:2px 7px;font:bold 10px {SANS};letter-spacing:.14em;white-space:nowrap;color:{c};border:1px solid {b};background:{bg};">{text}</span>')

def a(href, text, color=GOLD_T, extra=""):
    return f'<a target="_blank" rel="noopener noreferrer" href="{href}" style="color:{color};text-decoration:none;{extra}">{text}</a>'

def button(href, text, primary):
    bg, border, color = ("#8e2a20", RED, "#ffffff") if primary else (PANEL, GOLD, GOLD_T)
    return (f'<td align="center" bgcolor="{bg}" style="background:{bg};border:1px solid {border};padding:10px;text-align:center;">'
            f'{a(href, text, color, f"font-family:{SANS};font-size:12px;font-weight:bold;letter-spacing:0.2em;text-transform:uppercase;display:block;")}</td>')

GAP = '<td width="12" style="width:12px;font-size:0;line-height:0;">&nbsp;</td>'
TABLE = '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;font-size:14px;color:#cfc6bf;">'
P = f'margin:0 0 14px;font-size:15.5px;line-height:1.8;color:{DIM};'
TH = (f'padding:10px 12px;background:{PANEL};border-bottom:1px solid {LINE};font-family:{SANS};font-size:10px;font-weight:bold;'
      f'letter-spacing:0.2em;text-transform:uppercase;color:{MUTED};')
TD = f'padding:9px 10px;border-bottom:1px solid {LINE2};'
NUM = f'font:13px {MONO};color:{HI};'
NONE = f'<span style="font-family:{MONO};font-size:12px;color:#4e3f3a;">&mdash;</span>'

IMG = "https://img.swcombine.com/"
TRAVEL_ICON = "https://images.swcombine.com//client/icons/travel-planner.png"
MAP = "https://www.swcombine.com/rules/?Galaxy_Map&amp;"
ASSETS = "https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/"
thumb = lambda src, alt, s=40: f'<img src="{IMG}/{src}" alt="{alt}" width="{s}" height="{s}" style="margin-right:3px;vertical-align:middle;">'
cr = lambda v: f'<span style="{NUM}">{v}&nbsp;&#8377;</span>'

h = []
h.append(f'<div style="margin:0 auto;padding:0;width:100%;background:#0c0909;color:{TXT};font-family:{SERIF};'
         f'border:1px solid {LINE};border-top:3px solid {RED};">')

# masthead (the faction page already shows the banner)
h.append(f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;margin:0;background:#120d0c;border-bottom:1px solid {LINE};"><tr>'
         f'<td style="padding:10px 20px;font-family:{MONO};font-size:10px;letter-spacing:0.2em;text-transform:uppercase;color:{RED};font-weight:bold;white-space:nowrap;">Corporate Profile</td>'
         f'<td align="right" style="padding:10px 20px;text-align:right;font-family:{MONO};font-size:10px;letter-spacing:0.2em;text-transform:uppercase;color:{MUTED};white-space:nowrap;">Shownar &middot; Torch Nebula</td></tr></table>')

# title + lede
h.append(f'<div style="margin:0;padding:26px 20px 22px;border-bottom:1px solid {LINE};">'
         f'<h2 style="margin:0 0 10px;padding:0;font-family:{SANS};font-size:28px;font-weight:bold;color:{HI};letter-spacing:0.03em;line-height:1.2;text-transform:uppercase;">'
         f'Subduco Syndicate, <span style="color:{RED};">the</span> premier make-a-wish foundation.</h2>'
         f'<div style="margin:0 0 18px;font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.3em;text-transform:uppercase;color:{GOLD};">'
         f'<span style="color:#5e2620;letter-spacing:0;">&mdash;&mdash;</span> For people, with money <span style="color:#5e2620;letter-spacing:0;">&mdash;&mdash;</span></div>'
         f'<p style="margin:0;padding:0 0 0 16px;font-size:17px;line-height:1.65;color:#e6dcd4;border-left:3px solid {RED};">'
         f'The Subduco Syndicate has transformed from its shadowy origins into a legitimate corporate entity, recognizing that greater profits can be achieved through legal channels while maintaining its extensive influence throughout the galaxy. With roots stretching from the bustling streets of Coruscant to the remote expanses of Tatooine, the Syndicate has evolved into a multifaceted organization operating within the bounds of the law.</p></div>')

h.append('<div style="margin:0;padding:4px 20px 24px;">')

# about
h.append(h3("Who We Are"))
for t in [
    "Emphasizing a strict code of conduct, the Syndicate fosters loyalty among its members, who are encouraged to pursue not only wealth and power, but also strategic partnerships that enhance their standing in the corporate world. While the organization has shed its purely clandestine activities, it continues to engage in high-stakes endeavors, including resource acquisition and market manipulation, all while adhering to the principles of corporate governance.",
    "The Syndicate&rsquo;s expertise spans a variety of sectors, including logistics, industrial development, and technology procurement. Their vast network enables them to secure rare and valuable commodities, from unique artifacts to cutting-edge innovations. While they operate within the public eye, their strategic maneuvers often allow them to stay one step ahead of competitors and regulatory bodies alike.",
]:
    h.append(f'<p style="{P}">{t}</p>')
h.append(f'<div style="margin:24px 0;padding:20px 26px;background:{PANEL};border-top:1px solid {RED};border-bottom:1px solid {RED};text-align:center;" align="center">'
         f'<div style="margin:0;font-size:20px;font-style:italic;line-height:1.5;color:{HI};">Elite custodians of order, striving to maintain stability in a tumultuous universe.</div></div>')
for t in [
    "Though the Subduco Syndicate is now positioned as a corporate powerhouse, its members still perceive themselves as elite custodians of order. However, their methods often tread a fine line between ambition and moral ambiguity, with a willingness to push boundaries in pursuit of their goals.",
    "With a reputation as one of the most formidable corporate entities in the galaxy, the Subduco Syndicate&rsquo;s influence is felt across various sectors. Those who oppose them find themselves facing significant challenges, as the Syndicate&rsquo;s reach and power continue to expand in the ever-evolving landscape of intergalactic commerce.",
]:
    h.append(f'<p style="{P}">{t}</p>')

# services: two blocks that sit side by side when there is room and stack on phones
h.append(h3("Services"))
services = ["Production Management", "Facility &amp; Station Construction", "Datacard Rentals", "Personalized Production Orders"]
def grid2(cells, gap=12):
    """Two equal columns as a table: SWC strips display/flex, tables survive."""
    rows = []
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2] + [""] * (2 - len(cells[i:i + 2]))
        rows.append(f'<tr><td valign="top" width="50%" style="width:50%;vertical-align:top;padding:0 0 {gap}px;">{pair[0]}</td>'
                    f'<td width="{gap}" style="width:{gap}px;font-size:0;">&nbsp;</td>'
                    f'<td valign="top" width="50%" style="width:50%;vertical-align:top;padding:0 0 {gap}px;">{pair[1]}</td></tr>')
    return '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;table-layout:fixed;">' + "".join(rows) + '</table>'
h.append(grid2([f'<div style="padding:12px 14px;background:{PANEL};border:1px solid {LINE};border-left:3px solid {RED};">'
                f'<div style="font-family:{SANS};font-size:14px;font-weight:bold;color:{HI};letter-spacing:0.04em;margin:0 0 6px;">{s_}</div>{badge("ok", "Available")}</div>' for s_ in services], 10))

# point of sale
h.append(h3("Point of Sale"))
h.append(f'<p style="{P}">Order directly through our Discord, or buy off the shelf at the Trade Federation Market.</p>')
pos = [
    ("https://discord.gg/HEP5vn5TD8", '<img src="https://cdn.discordapp.com/embed/avatars/0.png" alt="Discord" width="40" height="40" style="border:0;display:block;width:40px;height:40px;">',
     "Discord", "Custom orders, quotes &amp; datacard rentals", "Join", True),
    ("https://market.swc-tf.com/shops/shops.php?shop=318&amp;mode=listings", None, "Ships &amp; Equipment", "Trade Federation Market", "Shop", False),
    ("https://market.swc-tf.com/shops/shops.php?shop=313&amp;mode=listings", None, "Raw Materials", "Trade Federation Market", "Shop", False),
]
TFM_LOGO = ('<div style="background:#ece7e1;padding:5px 6px;width:86px;">'
            '<img src="https://market.swc-tf.com/images/tfm-logo.png" alt="Trade Federation Market" width="86" height="18" style="border:0;display:block;width:86px;height:18px;"></div>')
for href, logo, title, sub, cta, primary in pos:
    logo = logo or TFM_LOGO
    ctacolor, ctaborder, ctabg = ("#ffffff", RED, "#8e2a20") if primary else (GOLD_T, GOLD, PANEL)
    h.append(f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;margin:0 0 10px;background:{PANEL};border:1px solid {LINE};border-left:3px solid {RED if primary else GOLD};"><tr>'
             f'<td width="98" style="width:98px;padding:10px 0 10px 12px;"><a target="_blank" rel="noopener noreferrer" href="{href}">{logo}</a></td>'
             f'<td style="padding:10px 8px;"><div style="font-family:{SANS};font-size:14px;font-weight:bold;letter-spacing:0.05em;text-transform:uppercase;color:{HI};">{title}</div>'
             f'<div style="font-size:12px;font-style:italic;color:{MUTED};margin-top:2px;">{sub}</div></td>'
             f'<td align="right" style="padding:10px 12px 10px 0;text-align:right;">'
             f'{a(href, cta, ctacolor, f"display:inline-block;padding:6px 12px;border:1px solid {ctaborder};background:{ctabg};font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.18em;text-transform:uppercase;")}</td></tr></table>')

# vendors: callout boxes above and below the map; the map's lead lines run into them
h.append(h3("Vendor Locations"))
TRAVEL = "https://www.swcombine.com/members/cockpit/travel/directed.php?"
V = {
    "Csilla": (1942, "Chiss Space", ("low", "Restricted"), [("System", a(MAP + "systemID=385", "Csilla") + " (-320, 200)"), ("Planet", a(MAP + "planetID=1957", "Csilla") + " (6, 14)"), ("City", "Ac`siel (5, 4)"), ("Ground", "(8, 6)")],
               "Access regulated by the Chiss Ascendancy.", "travelClass=0&amp;supplied=1&amp;galX=-320&amp;galY=200&amp;sysX=6&amp;sysY=14&amp;surfX=5&amp;surfY=4&amp;groundX=8&amp;groundY=6"),
    "Nimban": (2026, "Hutt Space", ("ok", "Public"), [("System", a(MAP + "systemID=1488", "Nimban") + " (340, 60)"), ("Planet", a(MAP + "planetID=5648", "Nimban") + " (10, 6)"), ("City", "Nelvaan (8, 2)"), ("Ground", "(17, 15)")],
               "Open to all visitors.", "travelClass=0&amp;supplied=1&amp;galX=340&amp;galY=60&amp;sysX=10&amp;sysY=6&amp;surfX=8&amp;surfY=2&amp;groundX=17&amp;groundY=15"),
    "Shownar": (1840, "Torch Nebula", ("ok", "Public"), [("System", a(MAP + "systemID=1346", "Shownar") + " (194, -368)"), ("Orbit", "(9, 15)"), ("Station", "[SSS] Yeh olde Subduco Home Shop!"), ("Type", "Space station")],
               "Home shop &amp; vehicle pickup.", "travelClass=2&amp;supplied=1&amp;galX=194&amp;galY=-368&amp;sysX=9&amp;sysY=15"),
    "Tatooine": (1839, "Arkanis", ("ok", "Public"), [("System", a(MAP + "systemID=178", "Tatoo") + " (296, -248)"), ("Planet", a(MAP + "planetID=632", "Tatooine") + " (6, 12)"), ("City", "Mos Espa Grand Arena (9, 8)"), ("Ground", "(4, 11)")],
               "Open to all visitors.", "travelClass=0&amp;supplied=1&amp;galX=296&amp;galY=-248&amp;sysX=6&amp;sysY=12&amp;surfX=9&amp;surfY=8&amp;groundX=4&amp;groundY=11"),
}
NUMS = {"Csilla": 1, "Nimban": 2, "Shownar": 3, "Tatooine": 4}
CELL = f'width:50%;vertical-align:top;background:{PANEL};border-left:1px solid {LINE};border-right:1px solid {LINE};'
def vhead(name):
    """Name, access and details: one template for all four, labels in a fixed column so values line up."""
    vid, sector, (bk, bt), rows, note, travel = V[name]
    href = f"https://www.swcombine.com/members/vendor/view.php?vendorID={vid}"
    lines = "".join(f'<tr><td width="62" valign="top" style="color:{MUTED};font-size:10px;letter-spacing:.12em;text-transform:uppercase;">{k}</td><td valign="top">{v}</td></tr>' for k, v in rows)
    return (f'<td valign="top" width="50%" style="{CELL}border-top:1px solid {LINE};padding:12px 12px 0;">'
            f'<div style="margin:0 0 4px;font-family:{SANS};font-size:15px;font-weight:bold;letter-spacing:0.06em;text-transform:uppercase;">'
            f'<a target="_blank" rel="noopener noreferrer" href="{href}"><img src="{ASSETS}num-{NUMS[name]}.png" alt="{NUMS[name]}" width="24" height="24" style="border:0;width:24px;height:24px;vertical-align:middle;margin-right:8px;"></a>'
            f'{a(href, name, HI, "vertical-align:middle;")}</div>'
            f'<div style="margin:0 0 8px;">{badge(bk, bt)} <span style="font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.1em;text-transform:uppercase;color:{GOLD_T};">{sector}</span></div>'
            f'<table cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;font-size:12px;line-height:18px;color:{TXT};">{lines}</table>'
            f'<div style="margin:6px 0 0;font-size:11px;font-style:italic;color:{GOLD_T};line-height:16px;">{note}</div></td>')
def vfoot(name):
    """Set Destination sits in its own row, so it lines up across a pair whatever the text above."""
    travel = V[name][5]
    return (f'<td valign="bottom" width="50%" style="{CELL}border-bottom:1px solid {LINE};padding:0 12px 10px;">'
            f'<div style="margin:8px 0 0;padding:7px 0 0;border-top:1px solid {LINE};">'
            f'<a target="_blank" rel="noopener noreferrer" href="{TRAVEL}{travel}" style="font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.12em;text-transform:uppercase;color:{GOLD_T};text-decoration:none;">'
            f'<img src="{TRAVEL_ICON}" alt="" width="18" height="18" style="border:0;vertical-align:middle;margin-right:5px;width:18px;height:18px;">Set Destination</a></div></td>')
VT = '<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;table-layout:fixed;">'
vpair = lambda l, r: VT + '<tr>' + vhead(l) + vhead(r) + '</tr><tr>' + vfoot(l) + vfoot(r) + '</tr></table>'
h.append(vpair("Csilla", "Nimban"))
POS = {"Csilla": (-320, 200, "r"), "Nimban": (340, 60, "l"), "Tatooine": (296, -248, "l"), "Shownar": (194, -368, "l")}
LBL_W = {"Csilla": 74, "Nimban": 78, "Tatooine": 92, "Shownar": 92}   # label widths, so left-hand labels end at the pin
pins, prev = [], 0.0
for i, (name, (gx, gy, side)) in enumerate(sorted(POS.items(), key=lambda kv: -kv[1][1])):
    vid = V[name][0]
    x, y = (500 + gx) / 10, (500 - gy) / 10
    href = f"https://www.swcombine.com/members/vendor/view.php?vendorID={vid}"
    lw = LBL_W[name]
    pin_td = (f'<td width="38" style="width:38px;padding:0;text-align:center;" align="center">{a(href, f"<img src=\"{ASSETS}num-{NUMS[name]}.png\" alt=\"{NUMS[name]}\" width=\"28\" height=\"28\" style=\"border:0;width:28px;height:28px;vertical-align:middle;\">")}</td>')
    lbl_td = (f'<td width="{lw}" style="width:{lw}px;padding:0;">{a(href, name, HI, f"padding:2px 6px;background:#0c0909;border:1px solid #46281f;font:bold 12px {SANS};letter-spacing:0.08em;text-transform:uppercase;white-space:nowrap;")}</td>')
    inner = (pin_td + lbl_td) if side == "r" else (lbl_td + pin_td)
    shift = -19 if side == "r" else -(19 + lw)
    pull = "margin-top:-100%;" if i == 0 else ""
    pins.append(f'<div style="height:0;{pull}padding-top:{y - prev:g}%;margin-left:{x:g}%;line-height:28px;">'
                f'<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;margin:-14px 0 0 {shift}px;height:28px;"><tr>{inner}</tr></table></div>')
    prev = y
pins.append(f'<div style="height:0;padding-top:{100 - prev:g}%;"></div>')
h.append(f'<div style="line-height:0;">'
         f'<img src="{MAP_IMG}" alt="Map of Subduco vendor locations" width="100%" style="border:0;width:100%;height:auto;vertical-align:top;">'
         + "".join(pins) + '</div>')
h.append(vpair("Shownar", "Tatooine"))

# raw materials: two halves that stack on phones
h.append(h3("Raw Materials"))
h.append(f'<p style="{P}">Prices per unit.</p>')
mats = [(1, "Quantum", "1,405"), (2, "Meleenium", "140"), (3, "Ardanium", "1,100"), (4, "Rudic", "2,000"),
        (6, "Duracrete", "320"), (10, "Rockivory", "1,000"), (11, "Tibanna Gas", "700"), (12, "Nova", "4,975"),
        (13, "Varium", "4,200"), (14, "Varmigio", "499"), (15, "Lommite", "700"), (16, "Hibridium", "27,000"),
        (17, "Durelium", "3,000")]
half = (len(mats) + 1) // 2
cols = []
for part in (mats[:half], mats[half:]):
    rows = "".join(f'<tr><td width="40" style="{TD}width:40px;padding-right:0;">{thumb(f"materials/{mid}/main.png", nm, 30)}</td>'
                   f'<td style="{TD}font-family:{SANS};font-weight:bold;color:{HI};">{nm}</td>'
                   f'<td align="right" style="{TD}text-align:right;">{cr(pr)}</td></tr>' for mid, nm, pr in part)
    cols.append(TABLE + f'{rows}</table>')
h.append(grid2(cols))

# products: picture | name + stock | prices stacked, so it works narrow
h.append(h3("Products"))
ok, low = ("ok", "In stock"), ("low", "Limited")
products = [
    ("ships/253/main.png", "Colossal-class Heavy Carrier", ok, "61,500,000", None),
    ("ships/137/main.png", "Kaloth-class Battlecruiser", low, "61,990,000", None),
    ("ships/65/main.png", "YT-2000", ok, "8,000,000", None),
    ("ships/43/main.png", "YT-510", ok, "13,000,000", None),
    ("vehicles/81/main.jpg", "Personnel Skiff Model IV", ok, "1,300,000", "250,000"),
    ("ships/254/main.png", "Class-A Cargo Container Mk II", ok, "1,000,000", "150,000"),
    ("items/1/main.jpg", "Keycard", low, "On demand", "150"),
]
SMALL = f'font-family:{SANS};font-size:9px;font-weight:bold;letter-spacing:0.16em;color:{MUTED};'
h.append(TABLE + f'<tr><td style="{TH}" colspan="2">Product</td><td style="{TH}text-align:right;" align="right">MSRP / Datacard</td></tr>')
for img, name, stock, msrp, dc in products:
    msrp_html = cr(msrp) if msrp[0].isdigit() else f'<span style="font-family:{MONO};font-size:12px;font-style:italic;color:{DIM};">{msrp}</span>'
    h.append(f'<tr><td width="60" style="{TD}width:60px;padding-right:0;"><img src="{IMG}/{img}" alt="{name}" width="52" height="52" style="border:1px solid {LINE};display:block;width:52px;height:52px;background:#000;"></td>'
             f'<td style="{TD}"><div style="font-family:{SANS};font-weight:bold;color:{HI};letter-spacing:0.03em;margin:0 0 4px;">{name}</div>{badge(*stock)}</td>'
             f'<td style="{TD}text-align:right;" align="right"><div>{msrp_html}</div>'
             f'<div style="margin-top:3px;"><span style="{SMALL}">DC </span>{cr(dc) if dc else NONE}</div></td></tr>')
h.append('</table>')

# bounty hunter packages: two columns (one per vehicle), three rows each; stack on phones
h.append(h3("Bounty Hunter Starter Packages"))
h.append(f'<p style="{P}">A YT-2000 with one to three ground vehicles aboard &mdash; ready to hunt from day one.</p>')
YT, PSM, BANTHA = "ships/65/main.png", "vehicles/81/main.jpg", "vehicles/13/main.png"
prices = [(1, "Single Pack", "13,800,000"), (2, "Double Pack", "15,100,000"), (3, "Triple Pack", "16,400,000")]
cols = []
for veh, src in (("Personnel Skiff", PSM), ("Bantha", BANTHA)):
    rows = "".join(
        f'<tr><td style="padding:9px 10px 0;"><div style="font-family:{SANS};font-weight:bold;color:{HI};letter-spacing:0.03em;">{name} <span style="font-family:{MONO};font-weight:normal;font-size:11px;color:{MUTED};">+{n}&times;</span></div></td>'
        f'<td style="padding:9px 10px 0;text-align:right;" align="right">{cr(price)}</td></tr>'
        f'<tr><td colspan="2" style="{TD}padding-top:6px;white-space:nowrap;">{thumb(YT, "YT-2000", 34)}' + thumb(src, veh, 30) * n + '</td></tr>' for n, name, price in prices)
    cols.append(TABLE + f'<tr><td colspan="2" style="{TH}">YT-2000 + {veh}</td></tr>{rows}</table>')
h.append(grid2(cols))

# vacancies
h.append(h3("Vacant Positions"))
h.append(f'<p style="{P}">We offer guidance to all of our employees, new and old alike, with optimal skill development, training, gear and knowledge.</p>')
jobs = [
    ("https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/job-gofer.jpg",
     "Gofer / Jack of All Trades", []),
    ("https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/job-prospector.jpg", "Prospector", [["CompOps 4+"]]),
    ("https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/job-enforcement.jpg", "Peace Enforcement Agent", [["Dexterity 3+"]]),
    ("https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/job-pirate-prevention.jpg", "Pirate Prevention Agent",
     [["Freighter Piloting 2+", "Freighter Combat 2+"], ["Capital Ship Piloting 2+", "Capital Ship Combat 2+"]]),
    ("https://raw.githubusercontent.com/freezehun/subduco-assets/dev/images/job-blind-application.jpg", "Blind Application", []),
]
skill = lambda s: (f'<span style="display:inline-block;margin:0 6px 6px 0;padding:3px 9px;font-family:{MONO};font-size:12px;'
                   f'color:{HI};background:#1f1412;border:1px solid #5e2620;">{s}</span>')
for img, title, req in jobs:
    if not req:
        req_html = f'<div style="font-size:14px;font-style:italic;color:{MUTED};">No skills required &mdash; just ambition.</div>'
    else:
        groups = [ "".join(skill(s) for s in g) for g in req ]
        req_html = f'<div style="font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.2em;text-transform:uppercase;color:{RED};margin:4px 0 6px;">or</div>'.join(
            f'<div>{g}</div>' for g in groups)
    h.append(f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;margin:0 0 12px;background:{PANEL};border:1px solid {LINE};border-left:3px solid {RED};"><tr>'
             f'<td width="100" valign="top" style="width:100px;vertical-align:top;padding:0;line-height:0;">'
             f'<img src="{img}" alt="{title}" width="100" height="100" style="border:0;display:block;width:100px;height:100px;background:#000;"></td>'
             f'<td valign="middle" style="vertical-align:middle;padding:10px 14px;">'
             f'<div style="margin:0 0 8px;font-family:{SANS};font-size:15px;font-weight:bold;letter-spacing:0.08em;text-transform:uppercase;color:{HI};">{title}</div>'
             + (label("Highly recommended", MUTED, 10) if req else "") + req_html + '</td></tr></table>')

# closing buttons
h.append('<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:separate;border-spacing:0;margin:22px 0 0;"><tr>'
         + button("https://www.swcombine.com/members/faction/index.php?mode=join1&amp;selected=1465", "Apply to the Syndicate", True) + GAP
         + button("https://discord.gg/HEP5vn5TD8", "Syndicate Discord", False) + '</tr></table>')

h.append('</div>')

# footer
h.append(f'<table width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;margin:0;background:#120d0c;border-top:1px solid {LINE};"><tr>'
         f'<td valign="middle" style="vertical-align:middle;padding:12px 20px;"><div style="font-family:{MONO};font-size:10px;letter-spacing:0.2em;text-transform:uppercase;color:#5e4a44;">Updated Year 27 &middot; Day 229</div></td>'
         f'<td valign="middle" style="vertical-align:middle;padding:12px 20px;text-align:right;" align="right"><div style="font-family:{SANS};font-size:11px;font-weight:bold;letter-spacing:0.28em;text-transform:uppercase;color:#7a3a32;">Results &middot; Ambition &middot; Loyalty</div></td>'
         f'</tr></table></div>')

html = "".join(h)
# SWC drops these properties when it saves, so don't spend bytes on them
import re
html = re.sub(r'display:(?:block|inline-block);', '', html)
html = html.replace(":0.", ":.")   # letter-spacing:0.1em -> .1em
assert "\n" not in html
open(OUT, "w", encoding="utf-8", newline="").write(html)
print(len(html))
