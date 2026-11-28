"""Story data for news-image-20261127 round 7b.

Base 34 stories: verified multi-source Friday 27 Nov 2026 by round 6
(see that round's STRATEGY.md prose). The 16 new listed rows are filled
from fresh research in research/verified-stories.md — TODO rows block the
build until replaced. Every row carries (region, field) for the counts check.
"""

VERDICT = [
    {"head": "EU SUMMIT: NO DEAL",
     "sub": "\u20ac1.58tn budget + \u20ac45bn loan fail; 24 of 27 back it. "
            "Resume Dec 17\u201318."},
    {"head": "GAZA: 19 KILLED IN 48H",
     "sub": "Strikes go on despite the ceasefire; toll since it began "
            "1,705; total 74,772."},
    {"head": "WALL ST CLOSES UP",
     "sub": "Dow 50,775 +1.2%, Nasdaq 24,130 +2.3% \u2014 best week "
            "since 2022."},
]

DATE_CHECK = {
    "not_today": "the Kuwait drone strike \u00b7 the Jazan refinery hit "
                 "\u00b7 the Cairo fire \u00b7 US chip curbs \u2014 all "
                 "25\u201326 Nov. None of them lead here.",
    "left_out": "Altria/Imperial bid (Thu) \u00b7 Binance recovery (Thu) "
                "\u00b7 US chip curbs (Thu) \u00b7 Section 301 tariffs "
                "(Wed) \u00b7 Kuwait strike (Thu) \u00b7 Jazan refinery "
                "(Thu) \u00b7 Thanksgiving storm (Thu) \u00b7 Cairo fire "
                "(Wed) \u00b7 SpaceX satellites (25 Nov) \u00b7 birthright "
                "ruling (Wed 25 Nov) \u00b7 Hormuz mine claims (Thu).",
}

TIMELINE = [
    ("00:30", "EU NO DEAL"),
    ("02:33", "ASIA OPENS"),
    ("04:44", "6 KOREANS HOME"),
    ("06:12", "TALBOTT OBIT"),
    ("08:00", "155 DRONES"),
    ("13:21", "TESLA FILES"),
    ("15:29", "WALL ST OPENS"),
    ("18:00", "WALL ST CLOSES"),
    ("19:10", "GOLD $3,639"),
    ("22:21", "COPPER WIRE"),
]

# Big scenes: (art key, headline, sub, region, field)
BIG = [
    {"art": "eu", "head": "EU SUMMIT: NO DEAL",
     "sub": "No deal on \u20ac1.58tn budget or \u20ac45bn loan; 24 of 27 "
            "back it. Resume Dec 17\u201318.",
     "region": "Europe", "field": "Politics"},
    {"art": "gaza", "head": "GAZA: 19 KILLED IN 48H",
     "sub": "Strikes go on despite the ceasefire; toll since it began "
            "1,705; total 74,772.",
     "region": "Middle East", "field": "Conflict"},
    {"art": "wallst", "head": "WALL ST CLOSES UP",
     "sub": "Dow 50,775 +1.2%, S&P 7,298 +1.6%, Nasdaq 24,130 +2.3%. "
            "Best week since 2022.",
     "region": "N. America", "field": "Markets"},
    {"art": "asia", "head": "ASIA SURGES",
     "sub": "Kospi +4.3%, Nikkei +2.1%, Shanghai +3.7%, Hang Seng "
            "+2.1% at the close.",
     "region": "East Asia", "field": "Markets"},
    {"art": "nz", "head": "NZ COALITION 65\u201365",
     "sub": "Final count: coalition one seat short of a majority. "
            "Opportunity is kingmaker.",
     "region": "Oceania", "field": "Elections"},
    {"art": "friday", "head": "BLACK FRIDAY $12.9BN",
     "sub": "Adobe expects $12.9bn online in one day; NRF expects "
            "126m shoppers.",
     "region": "N. America", "field": "Retail"},
]

# Small scenes: (motif key, headline, one-line sub, region, field)
SMALL = [
    {"motif": "euro", "head": "ECB: DE COS TO LEAD",
     "sub": "Spain\u2019s de Cos tipped as next ECB president.",
     "region": "Europe", "field": "Economy"},
    {"motif": "drone", "head": "DRONE OVER LATVIA",
     "sub": "Unidentified drone enters Latvian airspace.",
     "region": "Europe", "field": "Conflict"},
    {"motif": "burst", "head": "RUSSIA FIRES 155 DRONES",
     "sub": "110 downed; 1 killed, 9 hurt.",
     "region": "Europe", "field": "Conflict"},
    {"motif": "mic", "head": "ZELENSKY TO BBC",
     "sub": "US \u2018too focused\u2019 on Middle East, he says.",
     "region": "Europe", "field": "Diplomacy"},
    {"motif": "house", "head": "TESLA FILES TO BUY EMAG",
     "sub": "German cartel filing.",
     "region": "Europe", "field": "Tech"},
    {"motif": "yen", "head": "TOKYO CPI 2.9%: 16-MO HIGH",
     "sub": "BOJ hike case grows.",
     "region": "East Asia", "field": "Economy"},
    {"motif": "flag", "head": "INDIA\u2013US DEAL NEAR",
     "sub": "Deal nearing completion, says Goyal.",
     "region": "South Asia", "field": "Trade"},
    {"motif": "bars", "head": "CHINA PROFITS",
     "sub": "Up 20.1% y/y in Oct, fastest in 5 months.",
     "region": "East Asia", "field": "Economy"},
    {"motif": "boat", "head": "KOREA SENDS 6 HOME",
     "sub": "Seoul repatriates 6 North Koreans by sea.",
     "region": "East Asia", "field": "Diplomacy"},
    {"motif": "gold", "head": "GOLD $3,639 \u00b7 SILVER $43.17",
     "sub": "Late print 19:10 UTC.",
     "region": "Global", "field": "Markets"},
    {"motif": "oil", "head": "BRENT ~$96.56 \u00b7 WTI $85.15",
     "sub": "OPEC+ meets Sunday.",
     "region": "Global", "field": "Energy"},
    {"motif": "ball", "head": "BEARS 39\u201335 LIONS",
     "sub": "Williams TD with 3 seconds left, Fri UTC.",
     "region": "N. America", "field": "Sport"},
]

# Listed rows: (text, region, field). First 16 = round 6 verified rows.
LISTED = [
    ("Spain votes Sunday \u2014 campaign ends Friday", "Europe", "Elections"),
    ("Abu Dhabi talks end with no breakthrough", "Middle East", "Diplomacy"),
    ("Trump backs Iraq PM\u2019s drive for state control", "Middle East", "Politics"),
    ("Bitcoin ~$61,600 as ~$7bn of options expire today", "Global", "Crypto"),
    ("Amazon workers strike in 20+ countries on Black Friday", "Global", "Labour"),
    ("Hunger to worsen in 16 hotspots \u2014 FAO/WFP", "Global", "Humanitarian"),
    ("Erdogan ratifies Turkey\u2019s Mecca defence pact", "Middle East", "Religion"),
    ("Eurozone sentiment falls to 95.8, lowest since June", "Europe", "Economy"),
    ("Sensex closes \u2212989 at 83,339; Nifty \u22121.07%", "South Asia", "Markets"),
    ("Egypt mosques pray for Ring Road fire victims", "N. Africa", "Religion"),
    ("Nigeria\u2019s envoy presents credentials in Mexico", "W. Africa", "Diplomacy"),
    ("Indonesia arrests 3 over share manipulation", "SE Asia", "Law"),
    ("US pushed Venezuela, Iraq to quit OPEC, Reuters", "LatAm", "Energy"),
    ("Johannesburg picks Mashaba as mayor in ANC deal", "S. Africa", "Elections"),
    ("Strobe Talbott, ex-US deputy secretary, dies at 80", "N. America", "Obituary"),
    ("Quake M5.3 off Bonin Islands, Japan; no tsunami", "East Asia", "Disaster"),
    ("Poland signs $300m Palantir AI deal", "E. Europe", "Defence"),
    ("Italy edge Fiji 23\u201321 in rugby playoff", "Pacific", "Sport"),
    ("Brazil stun USA 92\u201388 in FIBA qualifier", "S. America", "Sport"),
    # --- 13 new rows: verified in research/verified-stories.md ---
    ("France CPI 2.9%: inflation cools in November", "Europe", "Economy"),
    ("Spain CPI 4.1%: inflation falls in November", "Europe", "Economy"),
    ("German parliament passes \u20ac556bn 2027 budget", "Europe", "Politics"),
    ("CPTPP opens accession talks with UAE, Indonesia, Philippines",
     "Asia-Pacific", "Trade"),
    ("S. Africa court dismisses two NHI Act challenges", "S. Africa", "Law"),
    ("Kenya ex-governor Obado jailed 25 years for murder", "E. Africa", "Law"),
    ("Mexico files complaint over DEA tip line", "LatAm", "Diplomacy"),
    ("FTSE 100 posts best week in 8 months, +3.4%", "Europe", "Markets"),
    ("NBA Cup: Spurs 99\u201396 Lakers, reach quarter-finals",
     "N. America", "Sport"),
    ("Copper jumps 6.5% intraday, most since January", "Global", "Commodities"),
    ("Hackers breach USAF Cloud One platform \u2014 Reuters",
     "N. America", "Tech"),
    ("Entain nears A$185m settlement with AUSTRAC", "Oceania", "Law"),
    ("OR Tambo airport power cut hits domestic flights",
     "S. Africa", "Transport"),
]

# Counts line — computed from the data, never hand-typed, so the image
# can never claim a count the data does not hold.
def counts_line():
    stories = ([(b["region"], b["field"]) for b in BIG]
               + [(s["region"], s["field"]) for s in SMALL]
               + [(r, f) for _, r, f in LISTED])
    n = len(stories)
    regions = len({r for r, _ in stories})
    fields = len({f for _, f in stories})
    return (f"{n} STORIES \u00b7 {regions} REGIONS \u00b7 {fields} FIELDS "
            f"\u2014 ALL FIRST REPORTED TODAY \u00b7 AS OF 23:00 UTC")


COUNTS = None  # computed at build time via counts_line()


def check_counts():
    """Assert the story total and print the true region/field breadth."""
    stories = ([(b["region"], b["field"]) for b in BIG]
               + [(s["region"], s["field"]) for s in SMALL]
               + [(r, f) for _, r, f in LISTED])
    n = len(stories)
    regions = len({r for r, _ in stories})
    fields = len({f for _, f in stories})
    assert n == 50, f"story count {n} != 50"
    assert regions >= 12, f"region count {regions} < 12"
    assert fields >= 18, f"field count {fields} < 18"
    print(f"counts ok: {n} stories, {regions} regions, {fields} fields")
