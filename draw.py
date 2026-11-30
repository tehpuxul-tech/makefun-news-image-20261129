#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news image: 35 dated stories, 1024x1024 PNG.

Layout: navy masthead naming the day, two dense columns of story cards,
each with a region tag, a bold headline and one supporting line. Claims the
source could not verify are marked CLAIM in the headline itself.
Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---- palette ---------------------------------------------------------------
INK = (18, 24, 38)
PAPER = (250, 248, 243)
NAVY = (13, 32, 66)
RED = (178, 34, 34)
MUTED = (92, 96, 104)
RULE = (214, 210, 200)
CARD = (255, 255, 255)

TAG_COLOURS = {
    "SPAIN": (178, 34, 34),
    "TAIWAN": (0, 110, 110),
    "EUROPE": (31, 82, 160),
    "UKRAINE": (176, 124, 0),
    "HORMUZ": (13, 32, 66),
    "MIDDLE EAST": (104, 52, 130),
    "MYANMAR": (122, 74, 22),
    "ISRAEL": (24, 64, 140),
    "GAZA": (34, 110, 66),
    "AFRICA": (196, 94, 10),
    "AMERICAS": (70, 90, 120),
    "SPORT": (28, 122, 64),
    "MARKETS": (150, 108, 8),
    "INDIA": (140, 40, 70),
    "RUSSIA": (150, 24, 24),
    "AUSTRALIA": (0, 110, 110),
    "UK": (80, 84, 96),
}

# (tag, headline, supporting line)
STORIES = [
    ("SPAIN", "PP wins Spain snap election", "PP 132 + Vox 52 = 184, majority of 176"),
    ("SPAIN", "Sánchez concedes after 8 years", "PM calls Feijóo to congratulate him"),
    ("SPAIN", "Spain turnout hits 79.5%", "Highest in recent years; 99.95% counted"),
    ("TAIWAN", "Beijing: reunification 'unstoppable'", "China reacts to DPP's local-election gains"),
    ("TAIWAN", "Taipei urges pragmatic dialogue", "Calls on Beijing to talk, no preconditions"),
    ("EUROPE", "Swiss ease arms-export rules", "54.3% vote yes; 36 Western partners"),
    ("EUROPE", "Swiss back fireworks ban", "59.8% vote to ban loud fireworks"),
    ("UKRAINE", "Guided bombs hit Zaporizhzhia", "Mother killed, girl 14 pulled from rubble"),
    ("UKRAINE", "Russia launches 140 drones overnight", "93 jet-powered Shaheds hit Kyiv, Odesa"),
    ("UKRAINE", "Russia claims 1,000+ drones downed", "CLAIM — Moscow's figure, not verified"),
    ("UKRAINE", "Kyiv curbs strike-damage reporting", "Decree bans media reports on grid damage"),
    ("HORMUZ", "US destroys IRGC mine drone", "CENTCOM: vessel hit before any mines laid"),
    ("HORMUZ", "IRGC claims 3 tankers hit mines", "CLAIM — not independently confirmed"),
    ("MIDDLE EAST", "Pakistan sends troops to Saudi", "First deployment under Mecca pact"),
    ("MIDDLE EAST", "3 Houthi missiles downed Sunday", "1 at Riyadh, 2 at Eastern Province"),
    ("MIDDLE EAST", "Houthis claim 5 attacks in 48 hours", "CLAIM — group claims airport hits"),
    ("MYANMAR", "Myanmar weekend toll rises to ~50", "Wedding venue, market hit Sat"),
    ("ISRAEL", "Netanyahu–Eisenkot talks collapse", "2-hour meeting ends with no deal"),
    ("GAZA", "Israel approves Gaza force pilot", "Pilot force; Hamas disarm first"),
    ("AFRICA", "Ebola deaths pass 6,000", "6,025 dead, 12,254 cases; worst ever"),
    ("AMERICAS", "LA aftershocks top 100", "After Sat 5.0 quake off Manhattan Beach"),
    ("AMERICAS", "Beach Boys' Mike Love dies at 85", "Died Sat night; co-wrote 'California Girls'"),
    ("SPORT", "Arsenal 2–2 Man City in VAR storm", "Gyokeres handball denied; City fume"),
    ("HORMUZ", "Iran claims US drone hit fishing boat", "CLAIM — 2 wounded off Sirik, owner missing"),
    ("MARKETS", "Brent $95.44 ahead of OPEC+", "Oil settles at $95.44; OPEC+ meets"),
    ("MIDDLE EAST", "Sanaa strike wounds 13", "Coalition strike on Yemen capital"),
    ("INDIA", "Congress races over delimitation bill", "DMK backs 50% seat rise"),
    ("RUSSIA", "Kremlin seizes firms to fund war", "Seized assets = 40% of M&A value — WSJ"),
    ("AUSTRALIA", "Victoria: Wilson gets to work", "Coalition landslide; One Nation surges"),
    ("UK", "England: digital skills from age five", "Curriculum revamp; new GCSEs"),
    ("UK", "BBC licence fee may hit streamers", "£180 fee for Netflix users; £1.6bn for BBC"),
    ("UK", "London: man charged over girl's murder", "Wania Islam, 16; suspect held at Stansted"),
    ("AMERICAS", "Utah: suspect held after club shooting", "Woman killed Sat; suspect arrested"),
    ("AMERICAS", "Congress faces Dec 11 shutdown clock", "Returns Mon; 0 of 12 spending bills law"),
    ("AMERICAS", "Thanksgiving travel peaks", "TSA screens 3m+ Sunday; 6,400 delayed"),
]

# ---- fonts -----------------------------------------------------------------
def load(name, size):
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
        f"/usr/share/fonts/{name}.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)

F_TITLE = load("DejaVuSans-Bold", 40)
F_DATE = load("DejaVuSans-Bold", 18)
F_KICK = load("DejaVuSans-Bold", 13)
F_TAG = load("DejaVuSans-Bold", 12)
F_HEAD = load("DejaVuSans-Bold", 15)
F_BODY = load("DejaVuSans", 13)
F_FOOT = load("DejaVuSans", 12)


def wrap(draw, text, font, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, width, tag, headline, detail):
    """One story card; returns the y just below it."""
    colour = TAG_COLOURS.get(tag, INK)
    # tag chip
    tw = draw.textlength(tag, font=F_TAG) + 14
    draw.rounded_rectangle([x, y, x + tw, y + 18], radius=4, fill=colour)
    draw.text((x + 7, y + 3), tag, font=F_TAG, fill=(255, 255, 255))
    # headline, up to two lines
    hy = y + 24
    for line in wrap(draw, headline, F_HEAD, width)[:2]:
        draw.text((x, hy), line, font=F_HEAD, fill=INK)
        hy += 19
    # supporting line
    for line in wrap(draw, detail, F_BODY, width)[:1]:
        draw.text((x, hy), line, font=F_BODY, fill=MUTED)
        hy += 17
    return hy + 7


def check_fits():
    """Fail loudly if any headline needs >2 lines or any detail >1 line,
    so text is never silently truncated."""
    probe = Image.new("RGB", (10, 10))
    d = ImageDraw.Draw(probe)
    bad = []
    for tag, head, det in STORIES:
        if len(wrap(d, head, F_HEAD, 309)) > 2:
            bad.append(f"headline too long: {head}")
        if len(wrap(d, det, F_BODY, 309)) > 1:
            bad.append(f"detail too long: {det}")
    if bad:
        raise SystemExit("TEXT DOES NOT FIT:\n" + "\n".join(bad))


def main():
    check_fits()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.text((26, 12), "THE WORLD IN ONE DAY", font=F_KICK, fill=(232, 190, 90))
    d.text((26, 34), "Sunday 29 November 2026", font=F_TITLE, fill=(255, 255, 255))
    d.text((26, 82), "35 stories — elections, war, votes, sport and markets",
           font=F_DATE, fill=(190, 200, 220))
    d.rectangle([0, 108, W, 112], fill=RED)

    # three columns: 12 + 12 + 11 stories, so every story fits above the footer
    columns = [STORIES[:12], STORIES[12:24], STORIES[24:]]
    col_w = 309
    x_starts = [26, 357, 688]
    for stories, x0 in zip(columns, x_starts):
        y = 122
        for tag, head, det in stories:
            y = draw_story(d, x0, y, col_w, tag, head, det)
            d.line([x0, y - 2, x0 + col_w, y - 2], fill=RULE)

    # footer
    d.rectangle([0, 994, W, H], fill=NAVY)
    d.text((26, 1002),
           "All events of Sunday 29 November 2026 · Sources: Reuters, AP, BBC, Guardian, Al Jazeera, WSJ, CENTCOM",
           font=F_FOOT, fill=(190, 200, 220))

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {W}x{H}, {len(STORIES)} stories")


if __name__ == "__main__":
    main()
