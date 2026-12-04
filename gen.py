#!/usr/bin/env python3
"""Cobalt Vault: Friday 4 December 2026 world-news front page (1024x1024)."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (7, 22, 61)
PANEL = (13, 42, 107)
PANEL2 = (18, 58, 143)
GOLD = (232, 185, 62)
CREAM = (246, 239, 220)
PAPER = (250, 246, 233)
INK = (16, 34, 77)
MUT = (84, 96, 128)
RED = (214, 69, 65)
TEAL = (43, 179, 163)
SKY = (126, 184, 232)
WHITE = (255, 255, 255)
FD = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def f(size, bold=False, serif=False):
    if serif:
        return ImageFont.truetype(FS, size)
    return ImageFont.truetype(FD % ("Bold" if bold else "Regular"), size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")
for yy in range(H):
    t = yy / H
    d.line([(0, yy), (W, yy)], fill=(int(7 + 10 * t), int(22 + 22 * t), int(61 + 40 * t)))
# faint vault arches across the whole page
for cx in range(-80, W + 160, 170):
    d.arc([cx, -260, cx + 340, 420], 180, 360, fill=(90, 140, 230, 46), width=3)
    d.arc([cx + 26, -234, cx + 314, 394], 180, 360, fill=(232, 185, 62, 34), width=2)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, fill, width, leading, max_lines=9):
    for i, line in enumerate(wrap(s, font, width)[:max_lines]):
        text(x, y + i * leading, line, font, fill)
    return y + min(len(wrap(s, font, width)), max_lines) * leading

def rrect(box, rad, fill, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)

def chip(x, y, s, fill, fg=WHITE):
    font = f(10, True)
    w = d.textlength(s, font=font) + 12
    rrect([x, y, x + w, y + 16], 8, fill)
    text(x + w / 2, y + 8, s, font, fg, "mm")
    return x + w

# ---------------- masthead dome (left) ----------------
rrect([8, 8, 560, 166], 26, PANEL2, GOLD, 3)
d.pieslice([58, -58, 510, 150], 180, 360, fill=(24, 76, 178))
d.arc([58, -58, 510, 150], 180, 360, fill=GOLD, width=4)
for ang in range(195, 346, 25):
    x2 = 284 + 205 * math.cos(math.radians(ang))
    y2 = 46 + 96 * math.sin(math.radians(ang))
    d.line([(284, 46), (x2, y2)], fill=(232, 185, 62, 120), width=2)
d.ellipse([272, 34, 296, 58], fill=GOLD)
text(284, 66, "THE WORLD IN ONE DAY", f(15, True), SKY, "ma")
text(284, 86, "Friday 4 December 2026", f(36, True, serif=True), WHITE, "ma")
text(284, 132, "41 verified stories  ·  13 main panels  ·  claims labelled", f(15, True), GOLD, "ma")
text(284, 150, "COBALT VAULT EDITION", f(11, True), SKY, "ma")

# ---------------- map (right) ----------------
rrect([568, 8, 1016, 166], 18, (9, 34, 88), GOLD, 2)
text(584, 14, "WHERE IT HAPPENED", f(13, True), GOLD)
LAND = (52, 104, 178)
continents = [
    [(596, 52), (648, 40), (676, 58), (660, 84), (632, 92), (618, 112), (600, 96), (590, 70)],
    [(640, 104), (664, 102), (672, 126), (656, 150), (644, 132)],
    [(700, 46), (760, 38), (792, 52), (778, 74), (724, 78), (700, 64)],
    [(716, 82), (756, 80), (770, 108), (748, 142), (726, 128), (712, 104)],
    [(792, 44), (880, 36), (936, 52), (922, 86), (852, 92), (800, 76)],
    [(838, 96), (884, 94), (896, 118), (862, 132), (840, 118)],
    [(918, 112), (962, 106), (978, 128), (940, 142), (916, 130)],
]
for poly in continents:
    d.polygon(poly, fill=LAND, outline=(126, 184, 232))
pins = {1: (934, 122), 2: (812, 54), 3: (782, 62), 4: (748, 92), 5: (792, 88),
        6: (724, 56), 7: (626, 72), 8: (852, 104), 9: (664, 66), 10: (600, 84),
        11: (918, 78), 12: (904, 66), 13: (772, 104)}
for n, (px, py) in pins.items():
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=GOLD, outline=INK, width=1)
    text(px, py - 6, str(n), f(10, True), INK, "ma")
text(792, 150, "pins = main stories 1-13", f(11, True), SKY, "ma")

# ---------------- ALSO today (top band) ----------------
ALSO = [
    (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 (OECD/Reuters)"),
    (15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs (Reuters)"),
    (16, "Mercosur leaders meet in Montevideo; Milei-Lula tension (Reuters/CNA)"),
    (17, "Abby Choi ex-husband + 2 ex-in-laws jailed for life in Hong Kong (AP/BBC)"),
    (18, "Ethiopia amended constitution effective 8 Dec; passed Thu (Fana/EBC)"),
    (19, "Paris: ~40 nations act on Russia 'shadow fleet' (Reuters/Le Monde)"),
    (20, "Estonia: would close Baltic to Russia if it attacks EU/NATO (DW)"),
    (21, "Kyiv mourning day; 700 MW of 1,600 MW needed at times (Reuters)"),
    (22, "4 Syrian officers' bodies reach Damascus; died Thu in Saudi (SANA/MEE)"),
    (23, "Trump: Putin not expected at Florida G20, 14-15 Dec (AP/NYP)"),
    (24, "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m (Reuters/AP)"),
    (25, "Japan weighs 70tn yen ($439bn) 5-yr defence budget vs 43tn plan (Reuters)"),
    (26, "France to back Tesla assisted-driving approval in EU; vote 15 Dec (Reuters)"),
    (27, "6 EU public banks plan 500m+ euro defence-infrastructure funds (Reuters)"),
    (28, "Tesla sends assisted-driving upgrade to some China models Fri (Reuters)"),
    (29, "Kioxia files US listing; buyback up to 25%, 2.2tn yen (Reuters)"),
    (30, "AirAsia carbon surcharge RM2-RM15 intl from 15 Jan (Reuters/AFP)"),
    (31, "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 (HBL)"),
    (32, "STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains (Reuters)"),
    (33, "Brent ~$93; gold ~$3,735/oz in Friday snapshot (Moneycontrol/HBL)"),
    (34, "Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 (BBC/F1i)"),
    (35, "Real Madrid extend captain Valverde to 30 June 2031 (RM/Reuters)"),
    (36, "Andhra 204/5 chase Punjab 203/8 into first SMAT final (IANS)"),
    (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain (Reuters)"),
    (38, "Amarinder Singh quits BJP, returns to Congress after 5 yrs (HBL)"),
    (39, "Esther Wanja Muthoni home in Kenya with baby; sentence quashed 28 Nov (PD)"),
    (40, "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Is, 10 km deep (USGS)"),
    (41, "Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final Sun (HTS)"),
]
rrect([8, 174, 1016, 356], 14, PAPER, GOLD, 2)
rrect([8, 174, 1016, 198], 14, INK)
d.rectangle([8, 188, 1016, 198], fill=INK)
text(18, 178, "ALSO TODAY 14-41", f(15, True), GOLD)
text(1008, 179, "28 more Friday stories, each with its source", f(12, True), WHITE, "ra")
col_w = 248
for i, (n, s) in enumerate(ALSO):
    cx = 14 + (i % 4) * col_w
    cy = 204 + (i // 4) * 21.5
    d.ellipse([cx, cy, cx + 17, cy + 17], fill=PANEL2)
    text(cx + 8.5, cy + 2.5, str(n), f(9, True), WHITE, "ma")
    para(cx + 21, cy - 1, s, f(10), INK, col_w - 27, 11, 2)

# ---------------- ticker strip ----------------
rrect([8, 362, 1016, 390], 8, GOLD)
ticker = ("TICKER  BTC ~$51,100 tests $50k  |  Brent ~$93  |  Gold ~$3,735/oz  |  "
          "Sensex 83,796.94 +0.52%  |  STOXX 654.91 -0.25%  |  RBI 6.00%  |  US payrolls -6,000")
text(512, 369, ticker, f(13, True), INK, "ma")

# ---------------- timeline + date check (middle) ----------------
rrect([8, 396, 640, 462], 12, PANEL, SKY, 2)
text(18, 401, "TIMELINE - WHAT IS FRIDAY, WHAT IS NOT", f(13, True), GOLD)
d.line([(34, 436), (614, 436)], fill=SKY, width=3)
stops = [(70, "1-2 Dec", "Papua riots"), (210, "Thu 3 Dec", "Sarov blast, night"),
         (350, "Thu 3 Dec", "Gaza tents figure"), (490, "FRI 4 DEC", "announced + happened"),
         (592, "8 / 14-15 Dec", "Ethiopia / G20")]
for sx, when, what in stops:
    hot = "FRI" in when
    d.ellipse([sx - 8, 428, sx + 8, 444], fill=RED if hot else GOLD, outline=WHITE, width=2)
    text(sx, 414, when, f(11, True), RED if hot else WHITE, "ma")
    text(sx, 446, what, f(10), SKY, "ma")
rrect([648, 396, 1016, 462], 12, (255, 243, 214), RED, 2)
text(658, 401, "DATE CHECK - excluded as Friday news:", f(12.5, True) if False else f(13, True), RED)
para(658, 420, "Kyiv mall strike, Kim Jong Un leaving China, WMO El Nino warning, "
               "one-tanker Hormuz claim, UBS billionaires - all Thu 3 Dec, not today.",
     f(11), INK, 348, 13, 3)

# ---------------- story icons ----------------
def icon(kind, x, y, w, h, hue):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=hue)
    cx, cy = x + w / 2, y + h / 2
    if kind == "mountain":
        d.polygon([(x + 8, y + h - 6), (cx - 14, y + 8), (cx + 8, y + h - 6)], fill=(46, 110, 84))
        d.polygon([(cx - 4, y + h - 6), (cx + 22, y + 14), (x + w - 8, y + h - 6)], fill=(70, 140, 104))
        d.polygon([(cx - 21, y + 20), (cx - 14, y + 8), (cx - 7, y + 20)], fill=WHITE)
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=GOLD)
    elif kind == "atom":
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=GOLD)
        for a in (0, 60, 120):
            pts = []
            for t in range(0, 361, 12):
                ex, ey = 34 * math.cos(math.radians(t)), 13 * math.sin(math.radians(t))
                pts.append((cx + ex * math.cos(math.radians(a)) - ey * math.sin(math.radians(a)),
                            cy + ex * math.sin(math.radians(a)) + ey * math.cos(math.radians(a))))
            d.line(pts, fill=WHITE, width=2)
    elif kind == "factory":
        d.rectangle([x + 14, cy, x + w - 14, y + h - 7], fill=(120, 84, 60))
        d.rectangle([x + 20, y + 8, x + 32, cy], fill=(90, 64, 46))
        d.rectangle([x + 40, y + 14, x + 50, cy], fill=(90, 64, 46))
        for i in range(4):
            d.rectangle([x + 20 + i * 18, cy + 8, x + 30 + i * 18, cy + 18], fill=GOLD)
        d.ellipse([x + 16, y + 2, x + 34, y + 14], fill=(200, 200, 205))
    elif kind == "tent":
        d.polygon([(x + 10, y + h - 8), (cx, y + 10), (x + w - 10, y + h - 8)], fill=(226, 214, 184))
        d.polygon([(cx - 11, y + h - 8), (cx, y + 26), (cx + 11, y + h - 8)], fill=(120, 96, 64))
        for i in range(3):
            yy = y + h - 5 + i * 0
            d.arc([x + 6, yy - 8, x + w - 6, yy + 8], 0, 180, fill=SKY, width=3)
    elif kind == "tanker":
        d.polygon([(x + 8, cy + 8), (x + w - 8, cy + 8), (x + w - 20, cy + 22), (x + 20, cy + 22)], fill=(40, 52, 78))
        d.rectangle([x + 18, cy - 6, x + w - 34, cy + 8], fill=(176, 60, 52))
        d.rectangle([x + w - 30, cy - 16, x + w - 16, cy + 8], fill=WHITE)
        for fx in (cx - 18, cx + 2):
            d.polygon([(fx, cy - 8), (fx + 7, cy - 26), (fx + 14, cy - 8)], fill=(240, 130, 40))
            d.polygon([(fx + 4, cy - 8), (fx + 7, cy - 18), (fx + 10, cy - 8)], fill=GOLD)
        d.arc([x + 4, y + h - 16, x + w - 4, y + h + 2], 0, 180, fill=SKY, width=3)
    elif kind == "phone":
        d.rounded_rectangle([cx - 15, y + 6, cx + 15, y + h - 6], 5, fill=(30, 34, 44))
        d.rectangle([cx - 11, y + 12, cx + 11, y + h - 14], fill=SKY)
        d.line([(cx - 20, y + 10), (cx + 20, y + h - 10)], fill=RED, width=4)
        d.line([(cx + 20, y + 10), (cx - 20, y + h - 10)], fill=RED, width=4)
    elif kind == "chart":
        pts = [(x + 12, y + 12), (x + 34, y + 20), (x + 52, y + 16), (x + 72, y + 32), (x + w - 12, y + h - 12)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(x + w - 12, y + h - 12), (x + w - 26, y + h - 14), (x + w - 14, y + h - 26)], fill=RED)
        for gx in range(x + 12, x + w - 8, 18):
            d.line([(gx, y + 8), (gx, y + h - 8)], fill=(255, 255, 255, 70), width=1)
    elif kind == "bank":
        d.polygon([(x + 10, y + 16), (cx, y + 6), (x + w - 10, y + 16)], fill=WHITE)
        for i in range(4):
            d.rectangle([x + 16 + i * 20, y + 20, x + 24 + i * 20, y + h - 14], fill=WHITE)
        d.rectangle([x + 10, y + h - 12, x + w - 10, y + h - 6], fill=GOLD)
    elif kind == "coin":
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=GOLD, outline=(160, 116, 20), width=3)
        text(cx, cy - 13, "B", f(24, True), (120, 84, 8), "ma")
        d.line([(cx - 26, y + 8), (cx - 14, y + 20)], fill=RED, width=3)
    elif kind == "chip":
        d.rounded_rectangle([cx - 18, cy - 18, cx + 18, cy + 18], 4, fill=(24, 90, 74))
        d.rounded_rectangle([cx - 9, cy - 9, cx + 9, cy + 9], 3, outline=GOLD, width=2)
        for i in range(-1, 2):
            d.line([(cx + i * 12, cy - 18), (cx + i * 12, cy - 26)], fill=GOLD, width=3)
            d.line([(cx + i * 12, cy + 18), (cx + i * 12, cy + 26)], fill=GOLD, width=3)
            d.line([(cx - 18, cy + i * 12), (cx - 26, cy + i * 12)], fill=GOLD, width=3)
            d.line([(cx + 18, cy + i * 12), (cx + 26, cy + i * 12)], fill=GOLD, width=3)
    elif kind == "scales":
        d.line([(cx, y + 8), (cx, y + h - 12)], fill=GOLD, width=4)
        d.line([(x + 14, y + 16), (x + w - 14, y + 16)], fill=GOLD, width=4)
        for px in (x + 18, x + w - 18):
            d.line([(px, y + 16), (px - 11, y + 34)], fill=WHITE, width=2)
            d.line([(px, y + 16), (px + 11, y + 34)], fill=WHITE, width=2)
            d.arc([px - 13, y + 26, px + 13, y + 44], 0, 180, fill=WHITE, width=3)
        d.rectangle([cx - 16, y + h - 12, cx + 16, y + h - 6], fill=GOLD)
    elif kind == "sub":
        d.rounded_rectangle([x + 10, cy - 4, x + w - 16, cy + 16], 10, fill=(44, 58, 84))
        d.rectangle([cx - 12, cy - 18, cx + 10, cy - 2], fill=(44, 58, 84))
        d.line([(cx - 2, cy - 18), (cx - 2, cy - 26), (cx + 8, cy - 26)], fill=WHITE, width=3)
        d.polygon([(x + w - 16, cy + 6), (x + w - 4, cy - 6), (x + w - 4, cy + 18)], fill=(44, 58, 84))
        for i in range(4):
            d.ellipse([x + 22 + i * 16, cy + 2, x + 30 + i * 16, cy + 10], fill=SKY)
    elif kind == "missile":
        d.polygon([(x + 14, y + h - 12), (x + w - 24, y + 14), (x + w - 12, y + 10), (x + 26, y + h - 8)], fill=WHITE)
        d.polygon([(x + w - 24, y + 14), (x + w - 12, y + 10), (x + w - 18, y + 24)], fill=RED)
        d.polygon([(x + 14, y + h - 12), (x + 8, y + h - 24), (x + 24, y + h - 20)], fill=GOLD)
        d.arc([cx - 6, cy - 22, cx + 34, cy + 18], 300, 80, fill=TEAL, width=3)

# ---------------- vault cards (bottom strip) ----------------
MAIN = [
    (1, "INDONESIA - PAPUA", "62 + 2 = 64 dead; 11,111 displaced",
     "Police Fri: 62 dead in Papua + 2 in Kendari = 64 in the unrest, 69 hurt, "
     "11,111 displaced; Wamena alone 39 dead. Riots were 1-2 Dec.", "Reuters/AP", "OFFICIAL", "mountain", (168, 216, 196)),
    (2, "RUSSIA - SAROV", "5 dead at nuclear-weapons centre",
     "Five staff died Thu night at Sarov, disclosed Fri: powder charge exploded in a "
     "conventional ammo plant. Fire out, radiation normal, no public threat.", "Reuters/AP", "OFFICIAL", "atom", (70, 90, 160)),
    (5, "IRAN - HORMUZ", "IRGC: 3 tankers hit mines, burned",
     "Claim Fri: three tankers struck mines overnight - 2 north of Khasab, 1 near "
     "Musandam. No names or casualties; NOT independently verified.", "AP/Arab News", "CLAIM", "tanker", (250, 205, 170)),
    (3, "UKRAINE WAR", "Explosives plant hit overnight",
     "Kyiv: Sverdlov explosives plant in Dzerzhinsk hit into Fri; 53rd GRAU "
     "Arsenal also targeted.", "Reuters/UA Staff", "REPORTED", "factory", (240, 220, 190)),
    (4, "GAZA - AID", "Camps are 'disaster zones'",
     "Winter committee Fri urges move to higher ground; 22,500 tents "
     "flooded/damaged (Thu figure).", "Anadolu/ANTARA", "REPORTED", "tent", (196, 222, 240)),
    (6, "RUSSIA - UK/FRANCE", "Transcript row escalates",
     "UK envoy Nigel Casey in Moscow Fri calls the transcript fake; Paris "
     "summons a Russian official.", "Reuters/AP", "CONFIRMED", "phone", (214, 204, 238)),
    (7, "UNITED STATES - JOBS", "Payrolls -6,000 in November",
     "Far below +90,000 expected; jobless 4.1% to 4.0% as workforce shrank; "
     "Oct revised +144,000.", "Reuters/BLS", "OFFICIAL", "chart", (250, 226, 200)),
    (8, "INDIA - RATES", "RBI hikes 50 bp to 6.00%",
     "MPC votes 5-1 Fri; Oct inflation 6.09%, above the 6% cap; stance: "
     "'calibrated tightening'.", "RBI/Reuters", "OFFICIAL", "bank", (196, 236, 214)),
    (9, "MARKETS - CRYPTO", "Bitcoin tests $50,000",
     "Near $51,100 Fri, lowest since Aug 2024; US spot ETFs lost $715.6m "
     "Thu. Snapshot only.", "CoinDesk/Reuters", "TODAY", "coin", (250, 238, 190)),
    (10, "TECH - OPENAI", "~$50bn revenue, flat 2 months",
     "WSJ Fri: revenue to Nov ~20% below Q4 target; Nvidia down ~4% in "
     "early trade.", "WSJ/Investopedia", "REPORTED", "chip", (190, 230, 220)),
    (11, "SOUTH KOREA - COURTS", "Yoon sentence cut 30 to 23 yrs",
     "Seoul appeals court Fri, drone/North Korea case; Kim Yong-hyun 23 "
     "yrs, Yeo In-hyung 10.", "Reuters/Yonhap", "CONFIRMED", "scales", (226, 214, 246)),
    (12, "NORTH KOREA - SUBMARINE", "Nuclear sub nearing completion",
     "Seoul intel Fri: 8,700-ton exterior in final construction; reactor "
     "fitting unclear.", "Reuters/Yonhap", "REPORTED", "sub", (180, 208, 238)),
    (13, "SAUDI ARABIA - HOUTHI", "Missile toward Riyadh intercepted",
     "Air defence stops Houthi cruise missile Fri, 2nd night running; 4 "
     "hurt by debris was Thu.", "Al Jazeera/SPA", "REPORTED", "missile", (248, 214, 196)),
]
STATUS_FILL = {"OFFICIAL": (24, 120, 74), "CLAIM": RED, "REPORTED": (196, 124, 20),
               "CONFIRMED": PANEL2, "TODAY": (140, 60, 160)}

def card(x, y, w, h, story, hero=False):
    n, tag, title, deck, src, status, kind, hue = story
    rrect([x, y, x + w, y + h], 16, CREAM, GOLD, 2)
    d.pieslice([x + 18, y - h * 0.52, x + w - 18, y + h * 0.48], 180, 360, fill=(232, 185, 62, 90))
    if hero:
        icon(kind, x + 10, y + 10, 104, 58, hue)
        text(x + 122, y + 12, tag, f(13, True), MUT)
        para(x + 122, y + 30, title, f(19, True), INK, w - 168, 21, 2)
        para(x + 12, y + 78, deck, f(13), INK, w - 24, 16, 4)
    else:
        icon(kind, x + 10, y + 8, w - 20, 36, hue)
        text(x + 12, y + 47, tag, f(10, True), MUT)
        tlines = wrap(title, f(15, True), w - 24)[:2]
        for i, line in enumerate(tlines):
            text(x + 12, y + 60 + i * 17, line, f(15, True), INK)
        para(x + 12, y + 62 + len(tlines) * 17, deck, f(11), INK, w - 24, 13, 3)
    d.ellipse([x + w - 40, y + 8, x + w - 8, y + 40], fill=PANEL2, outline=GOLD, width=2)
    text(x + w - 24, y + 24, str(n), f(16, True), WHITE, "mm")
    chip(x + 12, y + h - 24, status, STATUS_FILL[status])
    text(x + w - 12, y + h - 21, src, f(11, True), MUT, "ra")

for i, story in enumerate(MAIN[:3]):
    card(8 + i * 340, 468, 332, 168, story, hero=True)
for i, story in enumerate(MAIN[3:]):
    card(8 + (i % 5) * 204, 642 + (i // 5) * 162, 196, 156, story)

# ---------------- footer ----------------
rrect([8, 972, 1016, 1016], 10, INK)
text(512, 978, "Every story above happened or was first reported on Friday 4 December 2026; earlier events carry their real date.",
     f(13, True), WHITE, "ma")
text(512, 996, "Sources on each panel - Reuters, AP, BLS, RBI, CoinDesk, WSJ, Yonhap, Al Jazeera and more.  Claims are labelled CLAIM.",
     f(12), SKY, "ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
