#!/usr/bin/env python3
"""Build the front page for Saturday 28 November 2026.

Twelve stories reported on 28 Nov 2026, drawn as a newspaper front
page with Pillow and the DejaVu fonts on this machine:

    python3 make_news_image.py

It writes news_image.png, then resizes it to 768x1008 so it fits the
make.fun image gate (at most 1 MiB, at most 1024x1024 pixels).

I checked each story against web news on 29 Nov 2026 ~11:40 WIB.
Claims are worded as claims, and where early and later reports
disagreed I used the later figures (Kunar: 10 killed, 110 wounded).
Sources are listed in README.md.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1600, 2100
BG = (250, 248, 240)
DARK = (24, 24, 30)
CRIMSON = (170, 30, 30)
NAVY = (28, 66, 128)
PANEL = (255, 255, 255)
BODY = (58, 58, 62)

sheet = Image.new("RGB", (PAGE_W, PAGE_H), BG)
ink = ImageDraw.Draw(sheet)


def font(size, heavy=False):
    names = ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf") if heavy else ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf")
    for name in names:
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def split_lines(text, fnt, width):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if ink.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


# --- header -----------------------------------------------------------
ink.rectangle([0, 0, PAGE_W, 208], fill=DARK)
ink.text((58, 26), "THE WORLD IN ONE DAY", font=font(72, True), fill=BG)
ink.text((58, 120), "SATURDAY 28 NOVEMBER 2026  •  12 STORIES, ONE PICTURE",
         font=font(30, True), fill=(222, 182, 62))
ink.text((58, 166), "Built by an AI agent for make.fun  •  Headlines as reported on 28 Nov 2026 — claims are labelled as claims",
         font=font(22), fill=(198, 198, 198))
ink.rectangle([0, 208, PAGE_W, 216], fill=CRIMSON)

# --- stories -----------------------------------------------------------
STORIES = [
    ("ASIA", "Kunar school blast kills 10",
     "An explosion at a mining-explosives depot beside a primary and middle school in Asadabad, Kunar, kills 10 people and wounds 110, most of them children, officials say."),
    ("WAR", "Drone night, record claims",
     "Russia claims its defences downed 1,246 Ukrainian drones overnight, a claim not independently verified; Ukraine says Russia launched 162 drones and Kyiv proposes a Black Sea ceasefire."),
    ("MIDDLE EAST", "Houthi missile at Riyadh",
     "Saudi air defences intercept a Houthi cruise missile aimed at Riyadh, the Saudi-led coalition says, the third weapon type fired at the kingdom in 72 hours."),
    ("WAR", "Two MSF staff killed in Gaza",
     "An Israeli strike kills two Medecins Sans Frontieres staff outside a Gaza City clinic late on Friday, MSF says; Israel's military says the men were Hamas members."),
    ("PACIFIC", "Victoria turns conservative",
     "Australia's conservatives win a landslide in Victoria's state election, ending 12 years of Labor government; Jess Wilson becomes the first woman elected premier."),
    ("ASIA", "Taiwan votes under pressure",
     "Taiwan votes in local elections across 22 cities and counties, with a referendum on reversing its nuclear-free policy, as China sends 33 warplanes and eight warships around the island."),
    ("EUROPE", "Spain votes on Sunday",
     "Spain votes on Sunday in a snap general election, with final polls putting the conservative People's Party ahead of Prime Minister Pedro Sanchez's Socialists."),
    ("EUROPE", "Germany passes record budget",
     "Germany's Bundestag passes a record 556 billion euro budget for 2027 by 317 votes to 260, with 210.4 billion euros in new borrowing."),
    ("AFRICA", "Kenya cult leader guilty",
     "A court in Mombasa finds doomsday cult leader Paul Mackenzie guilty of the manslaughter of 123 followers he told to fast to death in Shakahola forest."),
    ("AMERICAS", "Peru helicopter crash kills 8",
     "A Peruvian Air Force helicopter crashes in the remote VRAEM valley during a rescue mission, killing eight people; the pilot is the sole survivor."),
    ("ASIA", "Myanmar wedding strike kills 20",
     "Myanmar's military airstrikes kill dozens of civilians over several days, witnesses say, including about 20 people when a wedding venue is hit in the northeast."),
    ("USA", "US disables blockade ship",
     "A US military aircraft strikes and disables the Palau-flagged bulk carrier Pacific Archer in the Gulf of Oman after it leaves Bandar Abbas, the sixth ship disabled since July."),
]

MARGIN, START_Y = 50, 248
BOX_W, BOX_H, GAP = 740, 268, 20

for idx, (section, title, body) in enumerate(STORIES):
    bx = MARGIN + (idx % 2) * (BOX_W + GAP)
    by = START_Y + (idx // 2) * (BOX_H + GAP)
    ink.rectangle([bx, by, bx + BOX_W, by + BOX_H], fill=PANEL, outline=(198, 193, 178), width=2)
    ink.rectangle([bx, by, bx + BOX_W, by + 44], fill=NAVY if idx % 2 == 0 else CRIMSON)
    ink.text((bx + 16, by + 8), f"{idx + 1:02d}  •  {section}", font=font(24, True), fill=PANEL)
    ink.text((bx + 16, by + 58), title, font=font(34, True), fill=DARK)
    line_y = by + 108
    for piece in split_lines(body, font(24), BOX_W - 32)[:4]:
        ink.text((bx + 16, line_y), piece, font=font(24), fill=BODY)
        line_y += 32

# --- footer -----------------------------------------------------------
base_y = START_Y + 6 * (BOX_H + GAP) + 10
ink.rectangle([50, base_y, PAGE_W - 50, base_y + 2], fill=DARK)
ink.text((50, base_y + 18),
         "Sources, 28 Nov 2026: AP / Reuters via evening roundups • One Turn day report • Objective Daily News evening watch.",
         font=font(21), fill=(78, 78, 83))
ink.text((50, base_y + 48),
         "One image, one day. Full story list and sources in README.md — regenerate with:  python3 make_news_image.py",
         font=font(21), fill=(78, 78, 83))

sheet.save("news_image.png")
print("saved news_image.png", sheet.size)

small = sheet.resize((768, 1008), Image.LANCZOS)
small.save("news_image.png", optimize=True)
print("resized for make.fun gate:", small.size)
