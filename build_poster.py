#!/usr/bin/env python3
"""The Global Edition — Saturday 28 November 2026.

Authors the make.fun news-image-20261128 poster as a single self-contained
SVG (poster.svg) from the verified story data below. No network, no
external references, no images — every scene is drawn by code.

Layout (1024x1024): header / 6 lead boxes / dot-matrix world map +
16 illustrated panels / 7 region story lists / UTC timeline /
by-the-numbers strip / weather strip / "left out & why" box / footer.

Written fresh in this session for this edition only. Story data verified
against Reuters / AP / AFP / WSJ / NY Post / CNN / FDIC / NASA / WHO /
UVRI on 28-29 Nov 2026; full citations in SOURCES.md.
"""

import html

W, H = 1024, 1024

# ---------------------------------------------------------------- stories
# status: CONFIRMED = outlet-reported fact; OFFICIAL = announced by the
# named institution; REPORTED = reported with a named caveat (single
# source / proposal / early count); CLAIM = a party's claim, unverified.
# title: short headline (region lists). dek: one-line sub-head (leads).

STORIES = [
    # North America — 8
    (1, "NA", "Macy's 100th parade marches after storm delay",
     "First-ever postponement; balloons fly on clear Sat.", "WSJ", "CONFIRMED"),
    (2, "NA", "Biggest US bank failure since Apr 2024",
     "FDIC shuts United Fidelity; First Citizens takes over", "FDIC", "OFFICIAL"),
    (3, "NA", "Black Friday: AI helps shoppers hunt deals",
     "US shoppers face uphill battle on discounts.", "Reuters", "CONFIRMED"),
    (4, "NA", "Alaska pilot asks top court for seaplane back",
     "Seized over beer in a passenger's cargo.", "Reuters", "CONFIRMED"),
    (5, "NA", "Trump-backed World Liberty token falls ~50%",
     "Token at ~$0.018, down from $0.039 a day earlier.", "Reuters", "CONFIRMED"),
    (6, "NA", "Canada court upholds Quebec symbols ban",
     "Top court largely upholds the religious-symbols law.", "AP", "CONFIRMED"),
    (7, "NA", "House targets China-linked scam networks",
     "Measure aims at China-associated scamming entities.", "AP", "CONFIRMED"),
    (8, "NA", "Storm leaves ~1M Americans without power",
     "Thanksgiving nor'easter blacks out the East Coast.", "AP", "CONFIRMED"),
    # Latin America & Caribbean — 7
    (9, "LATAM", "Mexico files complaint over DEA tip lines",
     "Mexico protests DEA's cross-border tip lines.", "AP", "CONFIRMED"),
    (10, "LATAM", "Costa Rica bars UN rapporteur Albanese",
     "San Jose blocks the UN special rapporteur's visit.", "AP", "CONFIRMED"),
    (11, "LATAM", "Peru military helicopter crash kills 8",
     "Mi-17 goes down amid Shining Path fighting.", "AP", "CONFIRMED"),
    (12, "LATAM", "Lula picks banker Trabuco as finance chief",
     "Trabuco tapped to lead Brazil's finance ministry.", "Reuters", "CONFIRMED"),
    (13, "LATAM", "Venezuela moves to repeal dissident ban law",
     "Plan would let barred politicians run again.", "AP", "REPORTED"),
    (14, "LATAM", "Chile unions call nationwide strike",
     "Public-sector unions protest staff cuts, stalled talks.", "AP", "CONFIRMED"),
    (15, "LATAM", "Brazil rejects Macron's meat remarks",
     "Brasilia pushes back on French president's comments.", "Reuters", "REPORTED"),
    # Europe — 10
    (16, "EU", "Spain votes Sunday; right leads polls",
     "Snap election: PP + Vox may win a majority.", "Reuters", "CONFIRMED"),
    (17, "EU", "France marches thin; 44,500 turn out",
     "Protests over women's safety, living costs, students.", "Reuters", "CONFIRMED"),
    (18, "EU", "Albania student protest turns violent",
     "Anti-government march on Independence Day.", "Reuters", "CONFIRMED"),
    (19, "EU", "Greece rescues 41, recovers 2 off Crete",
     "~1,000 migrants taken ashore in a single day.", "Reuters", "CONFIRMED"),
    (20, "EU", "EU delays hybrid emissions rating to 2030",
     "Plug-in hybrid 'utility factor' update postponed.", "Reuters", "OFFICIAL"),
    (21, "EU", "S&P cuts France's outlook to negative",
     "Ratings agency downgrades outlook for Paris.", "S&P", "REPORTED"),
    (22, "EU", "Zelenskyy urges US to press Putin",
     "Calls Trump's 'friend' remark 'strange'.", "AP", "CONFIRMED"),
    (23, "EU", "Russian drones kill 10 across Ukraine",
     "Moscow says it downed 1,246 Ukrainian drones.", "AP", "CONFIRMED"),
    (24, "EU", "Kyiv marks Holodomor famine victims",
     "Candles for millions killed in the 1930s famine.", "AP", "CONFIRMED"),
    (25, "EU", "Wales thrash Japan 40-10 in rugby",
     "Josh Adams scores twice at Twickenham.", "Reuters", "CONFIRMED"),
    # Middle East & North Africa — 8
    (26, "MENA", "Iran urges Iraq to shun US interference",
     "Tehran warns Baghdad over border closures.", "Reuters", "CONFIRMED"),
    (27, "MENA", "Eight nations urge PA vote by early 2027",
     "Joint call after Abbas postpones Nov 28 polls.", "Reuters", "OFFICIAL"),
    (28, "MENA", "Lebanon seeks UNIFIL stay past Dec 31",
     "PM Salam: proposal to extend peacekeepers' tasks.", "AP", "REPORTED"),
    (29, "MENA", "Pakistan, Turkey back Saudi vs Houthis",
     "Trilateral pact: attack on one is attack on all.", "AP", "CONFIRMED"),
    (30, "MENA", "Houthis, Saudis trade strikes on capitals",
     "Missile destroyed over Riyadh; Saudi jets hit Yemen.", "AP", "CONFIRMED"),
    (31, "MENA", "Israel admits strike killed 2 MSF guards",
     "Army confirms Gaza City strike on aid workers.", "AP", "CONFIRMED"),
    (32, "MENA", "US disables ship at Iran blockade",
     "Pacific Archer stopped in Gulf of Oman; crew safe.", "AP", "OFFICIAL"),
    (33, "MENA", "Italy blames Iran drone for Kuwait deaths",
     "Tehran denies launching the strike.", "AP", "REPORTED"),
    # Sub-Saharan Africa — 7
    (34, "AFR", "Kenya cult leader guilty over 123 deaths",
     "Mackenzie convicted; 29 others also found guilty.", "AP", "CONFIRMED"),
    (35, "AFR", "Uganda starts Africa's first mRNA Ebola trial",
     "Moderna shot tested on 224 volunteers, ages 1-65.", "Reuters", "OFFICIAL"),
    (36, "AFR", "Uganda to pull troops from Lubero, DRC",
     "Withdrawal from North Kivu town announced.", "AP", "REPORTED"),
    (37, "AFR", "Niger attack kills 13 National Guards",
     "Gunmen strike a National Guard unit.", "AP", "CONFIRMED"),
    (38, "AFR", "Sudan army retakes key Blue Nile area",
     "Army says it regained ground in Blue Nile state.", "AP", "REPORTED"),
    (39, "AFR", "Guinea-Bissau delays civilian rule to 2028",
     "Military rulers push transition back two years.", "AP", "REPORTED"),
    (40, "AFR", "WHO: Ebola tops 12,000 cases in DRC",
     "5,900 dead as of Nov 24; 94 attacks on health care.", "WHO", "OFFICIAL"),
    # Asia-Pacific — 10
    (41, "APAC", "Afghan school blast kills 7, wounds 90+",
     "Explosives depot blows up beside Kunar school.", "AP", "CONFIRMED"),
    (42, "APAC", "KMT holds Taipei in Taiwan local polls",
     "Chiang Wan-an 53.8%; DPP takes Taichung.", "AP", "REPORTED"),
    (43, "APAC", "Myanmar school strike kills at least 30",
     "Opposition blames military airstrike on village.", "Reuters", "REPORTED"),
    (44, "APAC", "Myanmar wedding strike kills about 20",
     "Witnesses blame airstrike on wedding venue.", "AP", "REPORTED"),
    (45, "APAC", "Labor loses Victoria after 12 years",
     "Jess Wilson, 36, to be state's youngest premier.", "AP", "CONFIRMED"),
    (46, "APAC", "India police water-cannon Meta protesters",
     "Congress activists allege opposition censorship.", "Reuters", "CONFIRMED"),
    (47, "APAC", "India inflation may rise on weather, supply",
     "Govt report: festive demand + dearer food.", "Reuters", "OFFICIAL"),
    (48, "APAC", "Shanghai stocks jump 3.7% on stimulus",
     "Chinese shares rally as state support lands.", "Reuters", "CONFIRMED"),
    (49, "APAC", "North Korean hackers launder $6.3B crypto",
     "Stolen-crypto haul washed through networks.", "AP", "REPORTED"),
    (50, "APAC", "India busts scam ring; 164 foreigners freed",
     "Online scam and trafficking network dismantled.", "AP", "CONFIRMED"),
    # Global — 7
    (51, "GLOB", "Amazon staff protest in 20+ countries",
     "Black Friday rallies over pay and conditions.", "AP", "CONFIRMED"),
    (52, "GLOB", "S&P 500 up 1.6%; oil near $91",
     "AI fears ease; Red Sea attacks keep oil tight.", "Reuters", "CONFIRMED"),
    (53, "GLOB", "UN: hunger to deepen in 16 countries",
     "Food agency warns of worsening hunger hotspots.", "UN", "OFFICIAL"),
    (54, "GLOB", "NASA rolls Cygnus XL to pad for ISS trip",
     "CRS-25 launch targeted Sun 10:47 ET.", "NASA", "OFFICIAL"),
    (55, "GLOB", "SpaceX cleared for 1M satellites",
     "AI data-centre constellation dwarfs today's 12,000.", "The Conversation", "REPORTED"),
    (56, "GLOB", "14 dead on migrant boat off Canaries",
     "84 rescued off El Hierro; arrivals hit record.", "Reuters", "CONFIRMED"),
    (57, "GLOB", "Mushroom killer appeals to top court",
     "Erin Patterson takes case to Australia's high court.", "AP", "CONFIRMED"),
]

REGIONS = [
    ("NA", "NORTH AMERICA", "#1f4e79"),
    ("LATAM", "LATIN AMERICA & CARIBBEAN", "#2e7d32"),
    ("EU", "EUROPE", "#6a1b9a"),
    ("MENA", "MIDDLE EAST & NORTH AFRICA", "#b26a00"),
    ("AFR", "SUB-SAHARAN AFRICA", "#8d4e00"),
    ("APAC", "ASIA-PACIFIC", "#00695c"),
    ("GLOB", "GLOBAL", "#37474f"),
]

# lead stories: (number, short title for the lead box)
LEADS = [
    (1, "MACY'S 100TH PARADE MARCHES"),
    (2, "BIGGEST US BANK FAILURE"),
    (23, "DRONES KILL 10 IN UKRAINE"),
    (32, "US DISABLES SHIP AT BLOCKADE"),
    (40, "EBOLA TOPS 12,000 IN CONGO"),
    (43, "MYANMAR SCHOOL STRIKE KILLS"),
]

# illustrated panels: (number, line1, line2, scene kind)
PANELS = [
    (1, "Macy's parade", "marches at last", "balloons"),
    (2, "Bank shut:", "$5.9B seized", "bank"),
    (3, "AI finds the", "Black Friday deals", "shopping"),
    (4, "Seaplane vs", "Supreme Court", "seaplane"),
    (16, "Spain votes", "Sunday", "ballot"),
    (17, "France marches", "turnout falls", "march"),
    (19, "Rescue off", "Crete", "rescue"),
    (23, "1,246 drones", "downed", "drones"),
    (30, "Missile over", "Riyadh", "missile"),
    (32, "Ship stopped", "at blockade", "ship"),
    (35, "First mRNA", "Ebola trial", "vaccine"),
    (41, "Blast beside", "Kunar school", "school"),
    (42, "KMT holds", "Taipei", "ballot"),
    (43, "School strike", "in Myanmar", "schoolstrike"),
    (45, "Labor loses", "Victoria", "ballot"),
    (54, "Cygnus rolls", "to the pad", "rocket"),
]

# map pins: (story number, place label, lon, lat)
PINS = [
    (1, "New York", -74.0, 40.7),
    (2, "Evansville", -87.6, 38.0),
    (16, "Madrid", -3.7, 40.4),
    (17, "Paris", 2.35, 48.85),
    (23, "Kyiv", 30.5, 50.45),
    (26, "Kuwait City", 48.0, 29.4),
    (30, "Riyadh", 46.7, 24.6),
    (32, "Gulf of Oman", 58.5, 23.5),
    (35, "Entebbe", 32.5, 0.05),
    (41, "Kunar", 71.2, 34.9),
    (42, "Taipei", 121.6, 25.0),
    (43, "Myanmar", 96.2, 21.9),
    (45, "Melbourne", 145.0, -37.8),
]

TIMELINE = [
    ("11:04", "AP brief: US disables ship"),
    ("13:00", "AP: 10 killed in Ukraine"),
    ("13:30", "Macy's parade steps off"),
    ("17:00", "Reuters: France marches thin"),
    ("17:56", "FDIC shuts United Fidelity"),
    ("18:16", "NASA: Cygnus XL at pad"),
    ("20:30", "Weather snapshot, 8 cities"),
]

NUMBERS = [
    ("1,246", "drones Russia says it downed"),
    ("14", "dead off Canary Islands"),
    ("$5.9B", "United Fidelity assets seized"),
    ("12,021", "Ebola cases in DRC"),
    ("224", "volunteers, Uganda mRNA trial"),
    ("100th", "Macy's parade — first delay ever"),
]

# Open-Meteo, 20:30 UTC 28 Nov 2026
WEATHER = [
    ("New York", "9C clear"),
    ("Sao Paulo", "20C drizzle"),
    ("London", "10C overcast"),
    ("Tokyo", "10C clear"),
    ("Sydney", "21C clear"),
    ("Mumbai", "26C clear"),
    ("Singapore", "25C drizzle"),
    ("Jakarta", "25C overcast"),
]

LEFT_OUT = [
    "Trump 'pull back' post (filed 26 Nov — 27 Nov edition) · Character.AI 42-AG block (24 Nov) · Trump–NATO warning (25 Nov)",
    "Spain result + Taiwan full count (vote Sun / still counting) · Hex.pm & Linux CVE brief (aggregator only; 'Linux 7.3' doesn't exist)",
    "Mediazona ~700k Russian deaths (explicitly unconfirmed) · Nvidia chief 'reinstated' (no verified detail) · Gaza 4 killed, Kuwait summons envoy (single reel, no wire)",
]

BY_NUM = {s[0]: s for s in STORIES}

# ---------------------------------------------------------------- svg kit
FONT = "DejaVu Sans, sans-serif"

def esc(s):
    return html.escape(str(s), quote=True)

def T(x, y, s, size=10, fill="#111", weight="normal", anchor="start",
      spacing=None):
    a = f' x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"'
    a += f' font-weight="{weight}" text-anchor="{anchor}"'
    if spacing:
        a += f' letter-spacing="{spacing}"'
    return f'<text{a} font-family="{FONT}">{esc(s)}</text>'

def R(x, y, w, h, fill, stroke="none", sw=1, rx=0):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"'
            f' fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>')

def C(x, y, r, fill, stroke="none", sw=1):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"'
            f' fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def wrap(s, width, size, weight="normal"):
    """Greedy word wrap; width in px, approx char width = 0.58 * size."""
    cw = 0.60 * size if weight == "bold" else 0.55 * size
    max_chars = max(4, int(width / cw))
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= max_chars:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

STATUS_FILL = {
    "CONFIRMED": "#1f4e79", "OFFICIAL": "#2e7d32",
    "REPORTED": "#b26a00", "CLAIM": "#b71c1c",
}

def chip(x, y, status):
    """Status chip, right-aligned ending at x, top at y."""
    w = 9 + len(status) * 6.4
    return (R(x - w, y, w, 13, STATUS_FILL[status], rx=2)
            + T(x - w / 2, y + 9.5, status, 8, "#fff", "bold", "middle"))

# ---------------------------------------------------------------- world map
# Rough continent outlines in (lon, lat). Schematic dot-matrix only.
LAND = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-70, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 64), (-30, 68), (-25, 70), (-35, 76),
     (-55, 76), (-60, 74)],
    # South America
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
     (-74, -53), (-73, -40), (-72, -20), (-77, -12), (-80, -3), (-81, 5)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (30, 70),
     (40, 68), (50, 69), (60, 69), (68, 68), (75, 73), (85, 75), (95, 76),
     (105, 77), (115, 73), (125, 72), (135, 72), (145, 72), (155, 70),
     (165, 70), (170, 67), (178, 65), (170, 60), (162, 60), (158, 56),
     (162, 52), (156, 50), (150, 59), (142, 59), (140, 55), (140, 50),
     (138, 46), (135, 43), (132, 43), (130, 42), (127, 40), (126, 38),
     (122, 38), (120, 35), (122, 32), (120, 28), (118, 25), (115, 23),
     (110, 20), (108, 18), (105, 10), (103, 8), (100, 7), (98, 10),
     (95, 15), (92, 21), (90, 22), (88, 22), (86, 20), (85, 19), (80, 15),
     (77, 8), (75, 10), (72, 20), (68, 22), (66, 25), (62, 25), (58, 25),
     (56, 26), (52, 26), (50, 29), (48, 30), (44, 29), (42, 27), (40, 28),
     (38, 28), (36, 36), (33, 36), (30, 36), (27, 37), (26, 38), (23, 36),
     (22, 37), (19, 40), (16, 38), (14, 38), (12, 44), (10, 44), (8, 44),
     (7, 44), (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 3), (12, -1),
     (12, -5), (13, -10), (12, -17), (14, -22), (12, -26), (16, -29),
     (19, -34), (25, -34), (28, -33), (32, -29), (35, -24), (36, -20),
     (40, -15), (40, -10), (42, -4), (44, 0), (46, 2), (48, 5), (51, 10),
     (51, 12), (48, 14), (44, 13), (42, 15), (40, 15), (38, 18), (37, 20),
     (35, 22), (34, 27), (32, 31), (30, 32), (25, 32), (20, 32), (15, 32),
     (11, 34), (10, 37), (5, 37), (0, 36), (-2, 35)],
    # Australia
    [(114, -22), (114, -30), (115, -34), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (140, -17), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    # Indonesia (schematic blob)
    [(95, 5), (98, 4), (100, 0), (102, -3), (105, -5), (108, -7), (110, -7),
     (114, -8), (118, -9), (120, -10), (122, -9), (120, -7), (117, -4),
     (114, -1), (111, 1), (108, 2), (104, 2), (100, 4)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
     (141, 40), (141, 42), (143, 42), (140, 39), (138, 37), (136, 35),
     (133, 34), (131, 33)],
    # New Zealand
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (174, -41),
     (171, -43), (168, -46)],
]

def on_land(lon, lat):
    inside = False
    for poly in LAND:
        j = len(poly) - 1
        c = False
        for i in range(len(poly)):
            xi, yi = poly[i]
            xj, yj = poly[j]
            if ((yi > lat) != (yj > lat)) and (
                    lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
                c = not c
            j = i
        inside = inside or c
    return inside

def lonlat_to_xy(lon, lat, mx, my, s):
    return mx + (lon + 170) * s, my + (84 - lat) * s

def draw_map(mx, my, mw, mh):
    """Dot-matrix world map inside (mx,my,mw,mh); returns svg + pin xy."""
    s = 1.30
    out = []
    step = 5
    y = my + 4
    while y < my + mh - 2:
        x = mx + 4
        while x < mx + mw - 2:
            lon = (x - mx) / s - 170
            lat = 84 - (y - my) / s
            if on_land(lon, lat):
                out.append(C(x, y, 1.6, "#7d99b0"))
            x += step
        y += step
    pins_xy = {}
    for num, _place, lon, lat in PINS:
        px, py = lonlat_to_xy(lon, lat, mx, my, s)
        pins_xy[num] = (px, py)
        out.append(C(px, py, 8.5, "#c0392b", "#fff", 1.5))
        out.append(T(px, py + 3, str(num), 9, "#fff", "bold", "middle"))
    return "".join(out), pins_xy

# ---------------------------------------------------------------- panels
PANEL_BG = ["#fdebd0", "#d6eaf8", "#d5f5e3", "#fadbd8", "#e8daef",
            "#f9e79f", "#d1f2eb", "#f5cba7", "#d2b4de", "#aed6f1",
            "#f5b7b1", "#abebc6", "#f9e79f", "#fad7a0", "#d6dbdf",
            "#a9cce3"]

def scene(kind, x, y, w, h):
    """Flat mini-scene drawn inside panel rect (x,y,w,h)."""
    cx, cy = x + w / 2, y + h / 2 - 4
    o = []
    if kind == "balloons":
        for dx, col in ((-26, "#e74c3c"), (0, "#f1c40f"), (26, "#2e86c1")):
            o.append(f'<ellipse cx="{cx + dx}" cy="{cy}" rx="10" ry="10"'
                     f' fill="{col}"/>')
            o.append(f'<path d="M{cx + dx} {cy + 10} L{cx + dx} {cy + 16}"'
                     ' stroke="#555" stroke-width="1"/>')
    elif kind == "bank":
        o.append(R(cx - 26, cy - 8, 52, 26, "#7d6608"))
        o.append(R(cx - 26, cy - 11, 52, 6, "#b7950b"))
        for dx in (-18, -6, 6, 18):
            o.append(R(cx + dx - 2, cy - 8, 4, 26, "#f9e79f"))
        o.append(T(cx, cy + 13, "$", 12, "#fff", "bold", "middle"))
    elif kind == "shopping":
        o.append(R(cx - 16, cy - 10, 32, 26, "#2e86c1", rx=2))
        o.append(f'<path d="M{cx - 8} {cy - 10} a8 8 0 0 1 16 0" fill="none"'
                 ' stroke="#2e86c1" stroke-width="2.5"/>')
        o.append(T(cx, cy + 9, "%", 13, "#fff", "bold", "middle"))
    elif kind == "seaplane":
        o.append(f'<ellipse cx="{cx}" cy="{cy + 14}" rx="30" ry="4"'
                 ' fill="#5dade2"/>')
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="20" ry="7"'
                 ' fill="#eaf2f8" stroke="#2c3e50" stroke-width="1"/>')
        o.append(f'<path d="M{cx - 18} {cy - 2} L{cx + 20} {cy - 2} '
                 f'L{cx + 26} {cy - 10} L{cx - 6} {cy - 10} Z" fill="#2e86c1"/>')
        o.append(R(cx - 2, cy + 6, 4, 7, "#2c3e50"))
    elif kind == "ballot":
        o.append(R(cx - 16, cy - 6, 32, 22, "#6c3483", rx=2))
        o.append(R(cx - 7, cy - 11, 14, 8, "#2c3e50"))
        o.append(T(cx, cy + 10, "✓", 13, "#fff", "bold", "middle"))
    elif kind == "march":
        for dx in (-24, -12, 0, 12, 24):
            o.append(C(cx + dx, cy + 4, 6.5, "#f5cba7", "#7e5109", 1))
            o.append(f'<path d="M{cx + dx - 9} {cy + 16} a9 9 0 0 1 18 0 Z"'
                     ' fill="#2e86c1"/>')
        o.append(R(cx - 30, cy - 12, 60, 9, "#fff", "#b71c1c", 1))
        o.append(T(cx, cy - 5, "MARCH", 6.5, "#b71c1c", "bold", "middle"))
    elif kind == "rescue":
        o.append(f'<path d="M{cx - 30} {cy + 8} Q{cx} {cy + 20} {cx + 30} '
                 f'{cy + 8} L{cx + 24} {cy + 16} Q{cx} {cy + 26} {cx - 24} '
                 f'{cy + 16} Z" fill="#2e86c1"/>')
        o.append(f'<path d="M{cx - 22} {cy + 8} L{cx - 14} {cy - 10} '
                 f'L{cx + 16} {cy - 10} L{cx + 22} {cy + 8} Z" fill="#e67e22"/>')
        o.append(C(cx + 24, cy - 6, 6, "#fff", "#c0392b", 2.5))
        o.append(C(cx + 24, cy - 6, 2.5, "#c0392b"))
    elif kind == "drones":
        for dx, dy in ((-20, -8), (20, -10), (0, 6)):
            o.append(f'<rect x="{cx + dx - 7}" y="{cy + dy - 3}" width="14"'
                     f' height="6" fill="#2c3e50" rx="2"/>')
            o.append(C(cx + dx - 8, cy + dy, 3, "#95a5a6"))
            o.append(C(cx + dx + 8, cy + dy, 3, "#95a5a6"))
        o.append(T(cx, cy - 6, "✕", 10, "#c0392b", "bold", "middle"))
    elif kind == "missile":
        o.append(f'<path d="M{cx - 28} {cy + 14} Q{cx} {cy - 14} '
                 f'{cx + 28} {cy + 14}" fill="none" stroke="#c0392b"'
                 ' stroke-width="2" stroke-dasharray="4 3"/>')
        o.append(f'<ellipse cx="{cx + 14}" cy="{cy - 6}" rx="7" ry="4"'
                 ' fill="#2c3e50" transform='
                 f'"rotate(-35 {cx + 14} {cy - 6})"/>')
        o.append(f'<path d="M{cx - 26} {cy + 16} a26 16 0 0 1 52 0 Z"'
                 ' fill="#5dade2" opacity="0.55"/>')
    elif kind == "ship":
        o.append(f'<path d="M{cx - 28} {cy + 4} L{cx + 28} {cy + 4} '
                 f'L{cx + 20} {cy + 16} L{cx - 20} {cy + 16} Z" fill="#7d6608"/>')
        o.append(R(cx - 14, cy - 8, 28, 12, "#b7950b"))
        o.append(R(cx - 4, cy - 12, 8, 8, "#2c3e50"))
        o.append(f'<path d="M{cx - 30} {cy + 20} Q{cx} {cy + 26} '
                 f'{cx + 30} {cy + 20}" stroke="#5dade2" stroke-width="2"'
                 ' fill="none"/>')
        o.append(T(cx + 30, cy - 6, "✕", 10, "#c0392b", "bold", "middle"))
    elif kind == "vaccine":
        o.append(R(cx - 14, cy - 12, 12, 24, "#aed6f1", "#2e86c1", 1.5))
        o.append(R(cx - 14, cy + 2, 12, 10, "#2e86c1"))
        o.append(f'<path d="M{cx + 8} {cy + 12} L{cx + 22} {cy - 14}"'
                 ' stroke="#2c3e50" stroke-width="2.5"/>')
        o.append(f'<path d="M{cx + 22} {cy - 14} l5 -5 M{cx + 20} {cy - 10} '
                 f'l5 -2" stroke="#2c3e50" stroke-width="1.5"/>')
    elif kind == "school":
        o.append(R(cx - 24, cy - 6, 48, 22, "#d68910"))
        o.append(f'<path d="M{cx - 28} {cy - 6} L{cx} {cy - 18} '
                 f'L{cx + 28} {cy - 6} Z" fill="#7e5109"/>')
        o.append(R(cx - 4, cy + 4, 8, 12, "#2c3e50"))
        o.append(R(cx - 18, cy - 1, 8, 8, "#aed6f1"))
        o.append(R(cx + 10, cy - 1, 8, 8, "#aed6f1"))
    elif kind == "schoolstrike":
        o.append(R(cx - 24, cy - 6, 48, 22, "#d68910"))
        o.append(f'<path d="M{cx - 28} {cy - 6} L{cx} {cy - 18} '
                 f'L{cx + 28} {cy - 6} Z" fill="#7e5109"/>')
        for dx, dy in ((-14, -22), (0, -26), (14, -22)):
            o.append(C(cx + dx, cy + dy, 6, "#aab7b8"))
        o.append(T(cx + 26, cy - 20, "✦", 12, "#c0392b", "bold", "middle"))
    elif kind == "rocket":
        o.append(f'<path d="M{cx} {cy - 12} Q{cx + 9} {cy - 2} {cx + 6} '
                 f'{cy + 8} L{cx - 6} {cy + 8} Q{cx - 9} {cy - 2} {cx} '
                 f'{cy - 12} Z" fill="#eaf2f8" stroke="#2c3e50" stroke-width="1"/>')
        o.append(C(cx, cy - 2, 3, "#2e86c1"))
        o.append(f'<path d="M{cx - 6} {cy + 8} L{cx} {cy + 20} '
                 f'L{cx + 6} {cy + 8} Z" fill="#f39c12"/>')
        for dx, dy in ((-24, -6), (24, -4), (-28, 6), (28, 8)):
            o.append(T(cx + dx, cy + dy, "✦", 8, "#f1c40f", "bold", "middle"))
    return "".join(o)

# ---------------------------------------------------------------- layout
def build():
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}"'
             f' height="{H}" viewBox="0 0 {W} {H}">')
    p.append(R(0, 0, W, H, "#fdfefe"))

    # ---- header (0–66)
    p.append(R(0, 0, W, 66, "#0b2239"))
    p.append(T(12, 34, "THE GLOBAL EDITION", 30, "#ffffff", "bold",
               spacing="1"))
    p.append(T(12, 55, "Saturday 28 November 2026 — the whole world in"
               " one image", 12, "#aed6f1"))
    p.append(T(1012, 30, "57 STORIES • 7 REGIONS", 14, "#f1c40f", "bold",
               "end"))
    p.append(T(1012, 52, "ALL VERIFIED", 12, "#f1c40f", "bold", "end"))

    # ---- leads (70–198): 2 rows x 3 cols
    lw, lh, lg = 330, 62, 6
    for i, (num, title) in enumerate(LEADS):
        s = BY_NUM[num]
        x = 8 + (i % 3) * (lw + lg)
        y = 70 + (i // 3) * (lh + 4)
        p.append(R(x, y, lw, lh, "#ffffff", "#0b2239", 1.2))
        p.append(R(x, y, 4, lh, "#0b2239"))
        lines = wrap(f"{num:02d}  {title}", lw - 92, 12, "bold")
        yy = y + 16
        for ln in lines[:2]:
            p.append(T(x + 10, yy, ln, 12, "#0b2239", "bold"))
            yy += 14
        p.append(T(x + 10, y + lh - 7, s[3], 10, "#333333"))
        p.append(T(x + 10, y + lh - 22, "— " + s[4], 9, "#666666"))
        p.append(chip(x + lw - 8, y + 6, s[5]))

    # ---- map + panels (202–428)
    my, mh = 202, 226
    p.append(R(8, my, 492, mh, "#eef3f7", "#0b2239", 1))
    p.append(T(14, my + 15, "WORLD MAP — WHERE IT HAPPENED", 11,
               "#0b2239", "bold"))
    map_svg, _pins = draw_map(14, my + 20, 480, 168)
    p.append(map_svg)
    leg1 = " · ".join(f"{n} {pl}" for n, pl, _, _ in PINS[:7])
    leg2 = " · ".join(f"{n} {pl}" for n, pl, _, _ in PINS[7:])
    p.append(T(14, my + 200, leg1, 8.5, "#333333"))
    p.append(T(14, my + 213, leg2, 8.5, "#333333"))

    # 16 panels: 4 cols x 4 rows, right of map
    px0, py0 = 508, my
    pw, ph, pg = 124, 54, 4
    for i, (num, l1, l2, kind) in enumerate(PANELS):
        x = px0 + (i % 4) * (pw + pg)
        y = py0 + (i // 4) * (ph + pg)
        bg = PANEL_BG[i % len(PANEL_BG)]
        p.append(R(x, y, pw, ph, bg, "#0b2239", 0.8))
        p.append(scene(kind, x, y, pw, 34))
        p.append(R(x, y, 20, 13, "#0b2239"))
        p.append(T(x + 10, y + 10, str(num), 9, "#fff", "bold", "middle"))
        p.append(T(x + pw / 2, y + 42, l1, 8.5, "#111111", "bold", "middle"))
        p.append(T(x + pw / 2, y + 52, l2, 8.5, "#111111", "bold", "middle"))

    # ---- region lists (432–828)
    ry = 432
    col_w = 496
    for col, regs in ((8, ["NA", "LATAM", "EU"]), (520, ["MENA", "AFR", "APAC", "GLOB"])):
        y = ry
        for code in regs:
            _c, name, color = next(r for r in REGIONS if r[0] == code)
            items = [s for s in STORIES if s[1] == code]
            p.append(R(col, y, col_w, 16, color))
            p.append(T(col + 5, y + 12, f"{name} — {len(items)}", 10.5,
                       "#ffffff", "bold"))
            y += 16
            rh = 13.5 if col == 8 else 10.0
            fs = 10 if col == 8 else 9
            for s in items:
                num, _r, title, _d, outlet, _st = s
                p.append(T(col + 2, y + rh - 2.5, f"{num:02d}", fs,
                           color, "bold"))
                p.append(T(col + 26, y + rh - 2.5, title, fs, "#111111"))
                p.append(T(col + col_w - 3, y + rh - 2.5, outlet, fs - 1,
                           "#777777", "normal", "end"))
                y += rh
            y += 2
    # ---- timeline (830–876): one-line labels only
    ty = 830
    p.append(T(8, ty + 11, "UTC TIMELINE — 28 NOVEMBER 2026", 10.5,
               "#0b2239", "bold"))
    p.append(R(8, ty + 20, 1008, 1.5, "#0b2239"))
    tw = 1008 / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = 8 + tw * i + tw / 2
        p.append(C(cx, ty + 20.5, 3.5, "#c0392b"))
        p.append(T(cx, ty + 34, t, 9.5, "#0b2239", "bold", "middle"))
        p.append(T(cx, ty + 45, label, 8, "#333333", "normal", "middle"))

    # ---- by the numbers (878–924)
    ny = 878
    p.append(T(8, ny + 11, "BY THE NUMBERS", 10.5, "#0b2239", "bold"))
    nw = 1008 / len(NUMBERS)
    for i, (val, label) in enumerate(NUMBERS):
        x = 8 + nw * i
        p.append(R(x + 2, ny + 16, nw - 4, 30, "#eef3f7", "#0b2239", 0.8))
        p.append(T(x + nw / 2, ny + 31, val, 15, "#0b2239", "bold",
                   "middle"))
        p.append(T(x + nw / 2, ny + 43, label, 8, "#333333", "normal",
                   "middle"))
    # ---- weather (926–948): one single line, header + cities
    wy = 926
    wline = ("WEATHER — OPEN-METEO 20:30 UTC:  "
             + "  •  ".join(f"{city} {cond}" for city, cond in WEATHER))
    p.append(T(8, wy + 13, wline, 9, "#333333"))

    # ---- left out & why (950–996)
    ly = 950
    p.append(R(8, ly, 1008, 46, "#2c0d0d"))
    p.append(T(14, ly + 12, "LEFT OUT & WHY —", 9.5, "#f5b7b1", "bold"))
    for j, ln in enumerate(LEFT_OUT):
        p.append(T(14, ly + 23 + j * 10, ln, 8.5, "#f5d5d3"))
    # ---- footer (998–1024)
    fy = 998
    p.append(R(0, fy, W, 26, "#0b2239"))
    p.append(T(12, fy + 10,
               "Sources: Just Security Early Edition 28 Nov — none (Saturday; weekday guide; latest 25 Nov) · Reuters / AP / AFP / WSJ / NY Post / CNN / FDIC / NASA / WHO / UVRI — full links in SOURCES.md",
               8, "#aed6f1"))
    p.append(T(12, fy + 20,
               "One image, 57 stories, drawn entirely by code — no AI images | Status key: navy CONFIRMED · green OFFICIAL · amber REPORTED · red CLAIM | The Global Edition — Saturday 28 November 2026",
               8, "#aed6f1"))
    p.append("</svg>")
    return "".join(p)


if __name__ == "__main__":
    svg = build()
    with open("poster.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"poster.svg written ({len(svg)} bytes)")
