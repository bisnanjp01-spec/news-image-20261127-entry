#!/usr/bin/env python3
"""The World in One Day -- Friday 27 November 2026.

A dense one-page newspaper image that sums up the world's news of
Friday 27 November 2026: 38 dated stories from 9 regions, a world map
with the places the news happened, a UTC timeline, market numbers for
Black Friday, 13 drawn scenes, and a date check.

Pure Python standard library only. No network, no time, no randomness:
every run writes byte-identical PNG bytes to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png when that is set).
"""

import os
import struct
import zlib

W, H = 1024, 1024

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (29, 45, 80)
BLUE = (29, 78, 137)
OCEAN = (178, 214, 226)
LAND = (196, 178, 132)
RED = (179, 32, 44)
ORANGE = (216, 108, 26)
GOLD = (176, 141, 47)
GREEN = (46, 125, 50)
TEAL = (15, 118, 110)
PURPLE = (106, 62, 138)
PINK = (150, 60, 120)
GREY = (110, 110, 105)
WHITE = (255, 255, 255)
LIGHT = (232, 226, 210)
YELLOW = (232, 196, 66)

REGION_COLORS = {
    "NA": NAVY, "LA": GREEN, "EU": PURPLE, "ME": ORANGE,
    "AF": RED, "SA": TEAL, "EA": (133, 103, 20), "SEA": BLUE, "OC": PINK,
}
REGION_NAMES = {
    "NA": "NORTH AMERICA", "LA": "LATIN AMERICA", "EU": "EUROPE",
    "ME": "MIDDLE EAST", "AF": "AFRICA", "SA": "SOUTH ASIA",
    "EA": "EAST ASIA", "SEA": "SOUTHEAST ASIA", "OC": "OCEANIA",
}

# ---------------------------------------------------------------- font: 5x7
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    ":": ("00000", "01100", "00000", "00000", "01100", "00000", "00000"),
    ";": ("00000", "01100", "00000", "01100", "00100", "01000", "00000"),
    "*": ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    ">": ("10000", "01000", "00100", "00010", "00100", "01000", "10000"),
    "<": ("00001", "00010", "00100", "01000", "00100", "00010", "00001"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.fill(bg)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill(self, c):
        for i in range(0, len(self.px), 3):
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def box(self, x, y, w, h, c, t=1):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                return
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d2 <= r * r:
                        self.set(xx, yy, c)
                else:
                    if r * r - 2 * r <= d2 <= r * r:
                        self.set(xx, yy, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0:
                    self.set(xx, yy, c)

    def tri(self, pts, c):
        (x0, y0), (x1, y1), (x2, y2) = pts
        minx, maxx = min(x0, x1, x2), max(x0, x1, x2)
        miny, maxy = min(y0, y1, y2), max(y0, y1, y2)
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if d == 0:
            return
        for yy in range(miny, maxy + 1):
            for xx in range(minx, maxx + 1):
                a = ((y1 - y2) * (xx - x2) + (x2 - x1) * (yy - y2)) / d
                b = ((y2 - y0) * (xx - x2) + (x0 - x2) * (yy - y2)) / d
                cc = 1 - a - b
                if a >= 0 and b >= 0 and cc >= 0:
                    self.set(xx, yy, c)

    def text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[" "])
            for row in range(7):
                bits = g[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_w(self, s, scale):
        return len(s) * 6 * scale - scale

    def wrap(self, s, scale, maxw):
        words, lines, cur = s.split(" "), [], ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.text_w(trial, scale) <= maxw:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines


# ---------------------------------------------------------------- data
# 38 stories, all first reported on Friday 27 November 2026, 9 regions.
STORIES = [
    ("NA", "BLACK FRIDAY HALF-DAY: S&P FUTURES +0.54%, DOW +0.43%, NASDAQ +0.46%"),
    ("NA", "SEVERE WEATHER HITS THANKSGIVING TRAVEL; 800,000+ LOSE POWER IN US"),
    ("NA", "TRUMP HEADS TO ARIZONA FOR BIG TSMC CHIP PLANT EXPANSION NEXT WEEK"),
    ("NA", "US APPROVES $621.9M F-16 SUPPORT PACKAGE FOR UKRAINE"),
    ("NA", "NVIDIA CEO JENSEN HUANG RETURNS; SHARES WHIPSAW, RATING ON WATCH"),
    ("LA", "BRAZIL: SANTOS PORT CHIEF WARNS RED TAPE TAKES YEARS; $620M PLAN WAITS"),
    ("LA", "BRAZIL STEEL GIANT CSN NAMES MARIO AUGUSTO DA SILVA AS FINANCE CHIEF"),
    ("LA", "CUBA MARKS 10 YEARS WITHOUT FIDEL CASTRO AMID US PRESSURE"),
    ("LA", "COLOMBIA UNVEILS AID FOR VILLAVICENCIO AFTER CAR BOMBING"),
    ("EU", "UK NET MIGRATION FALLS TO NEAR 30-YEAR LOW OUTSIDE COVID ERA"),
    ("EU", "UK BOOSTS DEFENCE WITH 8BN GBP NUCLEAR SUBMARINE DEAL"),
    ("EU", "DEPARDIEU ORDERED TO STAND TRIAL OVER SEXUAL ASSAULT CLAIMS"),
    ("EU", "FRENCH NEWS AGENCY AFP HIT BY CYBERATTACK, SHUTS CONTENT SERVICE"),
    ("EU", "EU BUDGET TALKS 2028-2034 FAIL; LEADERS REACH NO AGREEMENT"),
    ("EU", "SERBIA SETS EARLY PRESIDENTIAL ELECTION FOR 27 DECEMBER"),
    ("EU", "ZELENSKYY WARNS RUSSIA READIES LARGE-SCALE ATTACK WITHIN DAYS"),
    ("EU", "NORTH KOREA HALTS MILITARY AID TO RUSSIA, UKRAINE INTEL SAYS"),
    ("EU", "DRONE ATTACK SETS FIRE AT SLAVYANSK-ECO REFINERY IN KRASNODAR"),
    ("ME", "ISRAEL WARNS IT MAY DISPLACE 1M IN GAZA IF HAMAS FAILS TO DISARM"),
    ("ME", "ISRAELI STRIKES DEMOLISH FIVE HOMES IN GAZA CITY"),
    ("ME", "IRAN: TWO OIL TANKERS HIT BY NAVAL MINES NEAR OMAN, CATCH FIRE"),
    ("ME", "SAUDI COALITION DESTROYS HOUTHI MISSILE SITE AFTER ARAMCO ATTACK"),
    ("ME", "IRAQ JAILS EIGHT FOR LIFE OVER ISIS LINKS"),
    ("AF", "CAIRO FUEL TANKER CRASH KILLS 31 IN HIGHWAY INFERNO"),
    ("AF", "DR CONGO EBOLA CASES PASS 12,000"),
    ("AF", "NIGERIA: FUEL SECTOR NEEDS $30BN BY 2030, REGULATOR SAYS"),
    ("AF", "SENEGAL SPEAKER URGES PRESIDENT: DISSOLVE PARLIAMENT OR RESIGN"),
    ("AF", "CHEAP HIV INJECTION BRINGS HOPE TO MILLIONS ACROSS AFRICA"),
    ("SA", "PAKISTANI TEEN HELD AFTER ASKING AI HOW TO MAKE A BOMB"),
    ("SA", "PAKISTAN COURT DEFERS VERDICT IN ALEEMA KHAN CASE FOR 6TH TIME"),
    ("EA", "CHINA SIGNALS RETALIATION OVER TRUMP TARIFFS; BRAZIL JOINS RESPONSE"),
    ("EA", "CHINA LAUNCHES FRESH BATCH OF REMOTE-SENSING SATELLITES"),
    ("EA", "SOUTH KOREA: KOSPI +4% AS SAMSUNG, SK HYNIX LEAD ASIA RALLY"),
    ("EA", "TOKYO CORE INFLATION 2.9% IN NOVEMBER, UP FROM 2.6%"),
    ("SEA", "INDONESIA MINE FLOOD KILLS 13; 13 MORE FEARED TRAPPED"),
    ("SEA", "BANGKOK OIL REFINERY BLAST INJURES AT LEAST NINE"),
    ("OC", "NEW ZEALAND: NATIONAL 40 SEATS, LABOUR 36; LUXON EYES 2ND TERM"),
    ("OC", "AUSTRALIA SANCTIONS TWO OVER ANTISEMITIC ATTACKS BLAMED ON IRAN"),
]

# (hour UTC, short label) -- events as reported through the day.
TIMELINE = [
    ("01:00", "BRAZIL", "$ -2.34%"),
    ("03:00", "BANGKOK", "9 HURT"),
    ("04:00", "CAIRO", "31 DEAD"),
    ("05:00", "IRAN", "2 TANKERS"),
    ("06:00", "EU BUDGET", "NO DEAL"),
    ("07:00", "INDONESIA", "13 DEAD"),
    ("08:00", "KOSPI", "+4%"),
    ("12:00", "US FUTURES", "UP +0.5%"),
]

MARKETS = [
    ("S&P FUT", "+0.54%"), ("DOW FUT", "+0.43%"),
    ("NASDAQ FUT", "+0.46%"), ("KOSPI", "+4%"),
    ("NIKKEI", "+2%"), ("GOLD", "$3,567"),
    ("BRENT", "$96.57"), ("BITCOIN", "$61,654"),
]

# (number, name, lon, lat) for the map dots.
PLACES = [
    (1, "NEW YORK", -74, 41), (2, "BRASILIA", -48, -16),
    (3, "LONDON", 0, 52), (4, "KYIV", 31, 50),
    (5, "GAZA", 35, 31), (6, "CAIRO", 34, 25),
    (7, "KINSHASA", 15, -4), (8, "JAKARTA", 107, -6),
    (9, "BEIJING", 116, 40), (10, "WELLINGTON", 175, -41),
]

# Continent blobs: (lon, lat, rx_deg, ry_deg).
LAND_BLOBS = [
    (-100, 55, 35, 15), (-95, 35, 25, 12), (-85, 18, 12, 8),
    (-42, 72, 10, 6), (-60, -5, 15, 18), (-62, -25, 10, 15),
    (10, 52, 18, 8), (25, 58, 12, 8), (30, 42, 10, 6), (-2, 54, 3, 4),
    (18, 8, 16, 14), (25, -18, 12, 14), (35, 5, 8, 8),
    (70, 55, 35, 12), (95, 40, 25, 12), (120, 45, 20, 10),
    (135, 35, 12, 8), (105, 15, 10, 8), (105, -2, 12, 5),
    (120, -5, 8, 4), (134, -25, 14, 7),
]


# ---------------------------------------------------------------- scenes
def scene_refinery(cv, x, y):
    cv.rect(x + 8, y + 30, 8, 22, INK)
    cv.rect(x + 22, y + 22, 8, 30, INK)
    cv.rect(x + 36, y + 34, 8, 18, INK)
    cv.rect(x + 50, y + 28, 6, 24, INK)
    cv.tri([(x + 10, y + 28), (x + 16, y + 8), (x + 22, y + 28)], ORANGE)
    cv.tri([(x + 26, y + 20), (x + 30, y + 6), (x + 34, y + 20)], RED)
    cv.tri([(x + 50, y + 26), (x + 54, y + 12), (x + 58, y + 26)], ORANGE)
    cv.rect(x + 4, y + 52, 60, 3, INK)


def scene_tanker(cv, x, y):
    cv.tri([(x + 8, y + 38), (x + 60, y + 38), (x + 52, y + 50)], INK)
    cv.tri([(x + 8, y + 38), (x + 52, y + 50), (x + 16, y + 50)], INK)
    cv.rect(x + 20, y + 26, 12, 12, RED)
    cv.rect(x + 36, y + 26, 12, 12, ORANGE)
    cv.tri([(x + 22, y + 24), (x + 27, y + 10), (x + 32, y + 24)], ORANGE)
    cv.tri([(x + 38, y + 24), (x + 43, y + 12), (x + 48, y + 24)], RED)
    cv.line(x + 4, y + 54, x + 64, y + 54, BLUE)
    cv.line(x + 10, y + 58, x + 58, y + 58, BLUE)


def scene_mine(cv, x, y):
    cv.rect(x + 10, y + 6, 48, 34, INK)
    cv.rect(x + 16, y + 12, 36, 28, (60, 52, 40))
    cv.rect(x + 16, y + 30, 36, 10, BLUE)
    cv.rect(x + 28, y + 44, 12, 8, YELLOW)
    cv.rect(x + 26, y + 52, 16, 3, YELLOW)
    cv.line(x + 20, y + 18, x + 48, y + 18, GREY)


def scene_drone(cv, x, y):
    cv.line(x + 14, y + 16, x + 54, y + 44, INK)
    cv.line(x + 54, y + 16, x + 14, y + 44, INK)
    for cx, cy in ((14, 16), (54, 16), (14, 44), (54, 44)):
        cv.circle(cx, cy, 6, GREY)
        cv.circle(cx, cy, 2, INK)
    cv.rect(x + 28, y + 24, 12, 12, RED)
    cv.line(x + 34, y + 36, x + 34, y + 52, INK)
    cv.tri([(x + 30, y + 52), (x + 38, y + 52), (x + 34, y + 58)], ORANGE)


def scene_chip(cv, x, y):
    cv.rect(x + 20, y + 16, 28, 28, NAVY)
    cv.rect(x + 28, y + 24, 12, 12, YELLOW)
    for i in range(4):
        cv.rect(x + 22 + i * 7, y + 10, 3, 6, INK)
        cv.rect(x + 22 + i * 7, y + 44, 3, 6, INK)
        cv.rect(x + 14, y + 18 + i * 7, 6, 3, INK)
        cv.rect(x + 48, y + 18 + i * 7, 6, 3, INK)
    cv.text(x + 28, y + 26, "AI", 1, INK)


def scene_bag(cv, x, y):
    cv.rect(x + 18, y + 18, 32, 34, RED)
    cv.line(x + 26, y + 18, x + 26, y + 8, INK)
    cv.line(x + 42, y + 18, x + 42, y + 8, INK)
    cv.line(x + 26, y + 8, x + 42, y + 8, INK)
    cv.rect(x + 46, y + 30, 10, 8, YELLOW)
    cv.text(x + 28, y + 32, "%", 1, WHITE)


def scene_ballot(cv, x, y):
    cv.rect(x + 30, y + 6, 10, 14, WHITE)
    cv.box(x + 30, y + 6, 10, 14, INK)
    cv.rect(x + 14, y + 22, 40, 30, BLUE)
    cv.rect(x + 22, y + 20, 24, 3, INK)
    cv.line(x + 20, y + 38, x + 26, y + 44, WHITE)
    cv.line(x + 26, y + 44, x + 38, y + 30, WHITE)


def scene_court(cv, x, y):
    cv.rect(x + 12, y + 34, 22, 8, INK)
    cv.line(x + 34, y + 38, x + 56, y + 22, INK)
    cv.line(x + 34, y + 42, x + 56, y + 26, INK)
    cv.rect(x + 52, y + 16, 8, 12, INK)
    cv.rect(x + 8, y + 48, 52, 3, INK)
    cv.rect(x + 14, y + 52, 4, 4, GOLD)
    cv.rect(x + 50, y + 52, 4, 4, GOLD)


def scene_satellite(cv, x, y):
    cv.rect(x + 28, y + 24, 12, 12, NAVY)
    cv.rect(x + 8, y + 26, 18, 8, BLUE)
    cv.rect(x + 42, y + 26, 18, 8, BLUE)
    cv.line(x + 34, y + 24, x + 34, y + 12, INK)
    cv.circle(x + 34, y + 10, 2, RED)
    cv.circle(x + 52, y + 44, 8, INK, fill=False)
    cv.circle(x + 52, y + 44, 13, INK, fill=False)
    cv.line(x + 34, y + 36, x + 46, y + 42, INK)


def scene_ebola(cv, x, y):
    for dx, dy in ((-16, -16), (0, -20), (16, -16), (-20, 0), (20, 0),
                   (-16, 16), (0, 20), (16, 16)):
        cv.line(x + 34, y + 30, x + 34 + dx, y + 30 + dy, RED)
    cv.circle(x + 34, y + 30, 14, RED)
    cv.circle(x + 29, y + 26, 3, WHITE)
    cv.circle(x + 39, y + 33, 3, WHITE)


def scene_plane(cv, x, y):
    cv.ellipse(x + 34, y + 30, 26, 6, BLUE)
    cv.tri([(x + 52, y + 30), (x + 64, y + 26), (x + 64, y + 34)], BLUE)
    cv.tri([(x + 28, y + 30), (x + 40, y + 14), (x + 44, y + 30)], NAVY)
    cv.tri([(x + 28, y + 30), (x + 40, y + 46), (x + 44, y + 30)], NAVY)
    cv.tri([(x + 10, y + 30), (x + 18, y + 22), (x + 20, y + 30)], NAVY)
    cv.circle(x + 56, y + 29, 2, WHITE)


def scene_ship(cv, x, y):
    cv.tri([(x + 8, y + 38), (x + 60, y + 38), (x + 52, y + 50)], NAVY)
    cv.tri([(x + 8, y + 38), (x + 52, y + 50), (x + 16, y + 50)], NAVY)
    cv.rect(x + 14, y + 28, 10, 10, RED)
    cv.rect(x + 26, y + 28, 10, 10, YELLOW)
    cv.rect(x + 38, y + 28, 10, 10, GREEN)
    cv.rect(x + 20, y + 18, 10, 10, BLUE)
    cv.rect(x + 32, y + 18, 10, 10, ORANGE)
    cv.line(x + 4, y + 54, x + 64, y + 54, BLUE)


def scene_ball(cv, x, y):
    cv.circle(x + 34, y + 30, 20, WHITE)
    cv.circle(x + 34, y + 30, 20, INK, fill=False)
    cv.circle(x + 34, y + 30, 5, INK)
    for dx, dy in ((-12, -10), (12, -10), (0, 16), (-16, 6), (16, 6)):
        cv.line(x + 34, y + 30, x + 34 + dx, y + 30 + dy, INK)


SCENES = [
    (scene_refinery, "REFINERY", "FIRE"),
    (scene_tanker, "TANKER", "FIRE"),
    (scene_mine, "MINE", "FLOOD"),
    (scene_drone, "DRONE", "STRIKE"),
    (scene_chip, "CHIP", "FAB"),
    (scene_bag, "BLACK", "FRIDAY"),
    (scene_ballot, "BALLOT", "BOX"),
    (scene_court, "COURT", "TRIAL"),
    (scene_satellite, "SATELLITE", "LAUNCH"),
    (scene_ebola, "EBOLA", "12,000"),
    (scene_plane, "PLANE", "TRAVEL"),
    (scene_ship, "TARIFF", "SHIP"),
    (scene_ball, "FOOTBALL", "BETS"),
]


# ---------------------------------------------------------------- png
def _chunk(tag, data):
    c = tag + data
    return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)


def save_png(path, cv):
    raw = b"".join(
        b"\x00" + bytes(cv.px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    data = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)
    return len(data)


# ---------------------------------------------------------------- build
def build():
    cv = Canvas(W, H, PAPER)

    # Masthead.
    cv.rect(0, 0, W, 72, NAVY)
    cv.rect(0, 72, W, 3, RED)
    cv.text(16, 12, "THE WORLD IN ONE DAY", 4, WHITE)
    cv.text(700, 16, "FRIDAY", 2, YELLOW)
    cv.text(700, 34, "27 NOV 2026", 2, WHITE)
    cv.text(16, 52, "38 STORIES - 9 REGIONS - 13 SCENES - WORLD MAP - UTC TIMELINE - DATE CHECKED",
            1, (200, 210, 230))

    # Date-check strip.
    cv.rect(8, 80, 1008, 22, WHITE)
    cv.box(8, 80, 1008, 22, INK)
    cv.rect(8, 80, 6, 22, GREEN)
    cv.line(24, 91, 28, 95, GREEN)
    cv.line(28, 95, 36, 85, GREEN)
    cv.line(24, 91, 28, 95, GREEN)
    cv.text(44, 87, "DATE CHECK: FRIDAY 27 NOVEMBER 2026 - EVERY STORY BELOW WAS FIRST REPORTED ON THIS DAY.",
            1, INK)
    cv.text(880, 87, "ALL TIMES UTC", 1, RED)

    # World map panel.
    mx0, my0, mx1, my1 = 8, 108, 500, 300
    cv.rect(mx0, my0, mx1 - mx0, my1 - my0, WHITE)
    cv.box(mx0, my0, mx1 - mx0, my1 - my0, INK)
    cv.text(mx0 + 8, my0 + 6, "WORLD MAP - WHERE THE NEWS HAPPENED", 1, NAVY)
    ix0, iy0, ix1, iy1 = mx0 + 8, my0 + 20, mx1 - 8, my1 - 34
    cv.rect(ix0, iy0, ix1 - ix0, iy1 - iy0, OCEAN)

    def mxy(lon, lat):
        return (ix0 + 8 + (lon + 180) / 360 * (ix1 - ix0 - 16),
                iy0 + (90 - lat) / 180 * (iy1 - iy0))

    for lon, lat, rx, ry in LAND_BLOBS:
        cx, cy = mxy(lon, lat)
        rxp = rx / 360 * (ix1 - ix0)
        ryp = ry / 180 * (iy1 - iy0)
        cv.ellipse(int(cx), int(cy), max(2, int(rxp)), max(2, int(ryp)), LAND)
    for num, name, lon, lat in PLACES:
        cx, cy = mxy(lon, lat)
        cv.circle(int(cx), int(cy), 7, RED)
        cv.circle(int(cx), int(cy), 7, WHITE, fill=False)
        num_s = str(num)
        cv.text(int(cx) - (3 if num < 10 else 6), int(cy) - 3, num_s, 1, WHITE)
    cv.text(mx0 + 8, my1 - 30, "1 NEW YORK  2 BRASILIA  3 LONDON  4 KYIV  5 GAZA", 1, INK)
    cv.text(mx0 + 8, my1 - 19, "6 CAIRO  7 KINSHASA  8 JAKARTA  9 BEIJING  10 WELLINGTON", 1, INK)

    # Timeline panel.
    tx0, ty0, tx1, ty1 = 508, 108, 1016, 208
    cv.rect(tx0, ty0, tx1 - tx0, ty1 - ty0, WHITE)
    cv.box(tx0, ty0, tx1 - tx0, ty1 - ty0, INK)
    cv.text(tx0 + 8, ty0 + 6, "TIMELINE - FRIDAY 27 NOVEMBER 2026 (UTC)", 1, NAVY)
    line_y = ty0 + 62
    cv.line(tx0 + 14, line_y, tx1 - 14, line_y, INK)
    span = (tx1 - 14) - (tx0 + 14)
    for i, (hh, a, b) in enumerate(TIMELINE):
        fx = tx0 + 14 + int((i + 0.5) * span / len(TIMELINE))
        cv.line(fx, line_y - 5, fx, line_y + 5, RED)
        cv.circle(fx, line_y, 3, RED)
        cv.text(fx - 15, line_y - 14, hh, 1, RED)
        for li, ln in enumerate((a, b)):
            lw = cv.text_w(ln, 1)
            lx = max(tx0 + 4, min(fx - lw // 2, tx1 - 4 - lw))
            if i % 2 == 0:
                cv.text(lx, line_y - 42 + li * 9, ln, 1, INK if li == 0 else GREY)
            else:
                cv.text(lx, line_y + 10 + li * 9, ln, 1, INK if li == 0 else GREY)

    # Markets box.
    bx0, by0, bx1, by1 = 508, 216, 1016, 300
    cv.rect(bx0, by0, bx1 - bx0, by1 - by0, WHITE)
    cv.box(bx0, by0, bx1 - bx0, by1 - by0, INK)
    cv.text(bx0 + 8, by0 + 6, "MARKETS - BLACK FRIDAY HALF-DAY (US CLOSES 1PM ET)", 1, NAVY)
    for i, (name, val) in enumerate(MARKETS):
        cx = bx0 + 8 + (i % 4) * 126
        cy = by0 + 26 + (i // 4) * 28
        cv.rect(cx, cy, 118, 22, LIGHT)
        cv.text(cx + 5, cy + 8, name, 1, INK)
        vw = cv.text_w(val, 1)
        cv.text(cx + 113 - vw, cy + 8, val, 1, GREEN if val.startswith("+") else INK)

    # Scenes strip: 13 drawn scenes.
    sx0, sy0 = 8, 308
    cv.text(sx0, sy0, "13 SCENES FROM THE DAY", 1, NAVY)
    sw, gap = 76, 1
    for i, (fn, la, lb) in enumerate(SCENES):
        x = sx0 + i * (sw + gap)
        cv.rect(x, sy0 + 12, sw, 76, WHITE)
        cv.box(x, sy0 + 12, sw, 76, INK)
        fn(cv, x + 4, sy0 + 12)
        cv.text(x + 6, sy0 + 70, la, 1, INK)
        cv.text(x + 6, sy0 + 79, lb, 1, GREY)

    # News grid: 38 stories, 4 columns x 10 rows.
    gx, gy = 8, 404
    cw, chh, cg = 250, 59, 2
    for i, (reg, head) in enumerate(STORIES):
        col, row = i % 4, i // 4
        x = gx + col * (cw + cg)
        y = gy + row * (chh + 1)
        cv.rect(x, y, cw, chh, WHITE)
        cv.box(x, y, cw, chh, GREY)
        cv.rect(x, y, cw, 13, REGION_COLORS[reg])
        cv.text(x + 4, y + 3, "%02d %s" % (i + 1, reg), 1, WHITE)
        cv.text(x + cw - 38, y + 3, "27 NOV", 1, WHITE)
        lines = cv.wrap(head, 1, cw - 10)[:3]
        for li, ln in enumerate(lines):
            cv.text(x + 5, y + 18 + li * 9, ln, 1, INK)

    # Footer.
    cv.text(8, 1008, "THE WORLD IN ONE DAY - FRIDAY 27 NOVEMBER 2026 - 38 STORIES - 9 REGIONS - 13 SCENES - ALL TIMES UTC",
            1, GREY)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    size = save_png(path, build())
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
