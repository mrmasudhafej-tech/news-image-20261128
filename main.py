#!/usr/bin/env python3
"""Newspaper front page for 28 November 2026. Stdlib only, deterministic."""
import os
import struct
import zlib

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (176, 30, 30)
NAVY = (27, 42, 74)
SKY1 = (18, 28, 56)
SKY2 = (52, 74, 116)
GOLD = (212, 160, 32)
GREY = (90, 90, 90)
LIGHT = (255, 255, 255)
CREAM = (238, 230, 210)

GLYPHS = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11100", "10010", "10001", "10001", "10001", "10010", "11100"),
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
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "01010", "00100", "00100", "00100", "01010", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def border(self, x, y, w, h, c, t=2):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def tri(self, x1, y1, x2, y2, x3, y3, c):
        xs = sorted([x1, x2, x3])
        for yy in range(min(y1, y2, y3), max(y1, y2, y3) + 1):
            pts = []
            for (ax, ay, bx, by) in ((x1, y1, x2, y2), (x2, y2, x3, y3), (x3, y3, x1, y1)):
                if ay == by:
                    continue
                if min(ay, by) <= yy <= max(ay, by):
                    pts.append(ax + (bx - ax) * (yy - ay) / (by - ay))
            if len(pts) >= 2:
                for xx in range(int(min(pts)), int(max(pts)) + 1):
                    self.set(xx, yy, c)

    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale if s else 0

    def draw_text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = GLYPHS.get(ch, GLYPHS[" "])
            for r, row in enumerate(g):
                for col, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx + col * scale, y + r * scale, scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, cx, y, s, scale, c):
        self.draw_text(cx - self.text_width(s, scale) // 2, y, s, scale, c)

    def wrap(self, s, scale, max_w):
        words = s.upper().split()
        lines, cur = [], ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.text_width(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

    def block(self, x, y, s, scale, c, max_w, leading=None):
        if leading is None:
            leading = 9 * scale
        for i, line in enumerate(self.wrap(s, scale, max_w)):
            self.draw_text(x, y + i * leading, line, scale, c)
        return len(self.wrap(s, scale, max_w))


def drone(cv, x, y, s, c):
    cv.rect(x, y + s, 7 * s, s, c)
    cv.rect(x + 3 * s, y, s, 7 * s, c)
    for dx in (-2, 6):
        cv.rect(x + dx * s, y - s, 3 * s, s, c)
    cv.circle(x + 3 * s, y + 3 * s, s, c)


def burst(cv, cx, cy, r, core, mid):
    for k in range(8):
        ang = k * 0.785
        x2 = int(cx + r * 1.6 * (1 if k % 2 == 0 else 0.6) * (1 if k in (0, 1, 7) else -1 if k in (3, 4, 5) else 0))
        y2 = int(cy + r * 1.6 * (1 if k in (1, 2, 3) else -1 if k in (5, 6, 7) else 0))
        cv.tri(cx, cy, x2, y2, int(cx + (x2 - cx) * 0.3), int(cy + (y2 - cy) * 0.3), mid)
    cv.circle(cx, cy, r, core)
    cv.circle(cx, cy, max(2, r // 2), LIGHT)


def draw_page():
    cv = Canvas(W, H, PAPER)
    cv.rect(0, 0, W, H, PAPER)
    cv.border(10, 10, W - 20, H - 20, INK, 3)
    # Masthead
    cv.text_center(512, 34, "THE WORLD TODAY", 8, INK)
    cv.hline(30, 108, 964, INK, 3)
    cv.hline(30, 114, 964, INK, 1)
    cv.text_center(512, 124, "SATURDAY 28 NOVEMBER 2026", 3, INK)
    cv.text_center(512, 150, "ONE DAY  -  WORLD NEWS IN ONE PAGE", 2, GREY)
    # Red strip
    cv.rect(24, 178, 976, 34, RED)
    cv.text_center(512, 186, "DRONE WAR ESCALATES OVERNIGHT", 3, LIGHT)
    # Lead headline
    cv.text_center(512, 226, "1,246 DRONES DOWNED", 6, INK)
    cv.text_center(512, 272, "IN ONE NIGHT OF STRIKES", 5, INK)
    cv.hline(412, 312, 200, RED, 4)
    # Lead standfirst
    cv.block(64, 326, "RUSSIA SAYS IT SHOT DOWN 1,246 UKRAINIAN DRONES OVERNIGHT, "
        "INCLUDING MORE THAN 400 HEADED FOR MOSCOW. UKRAINE REPORTS 10 CIVILIANS "
        "KILLED IN RUSSIAN STRIKES AND SAYS IT HIT OIL SITES IN RUSSIA.", 2, INK, 896, 20)
    # Illustration: night skyline
    ix, iy, iw, ih = 24, 392, 976, 200
    for yy in range(ih):
        t = yy / ih
        r = int(SKY1[0] + (SKY2[0] - SKY1[0]) * t)
        g = int(SKY1[1] + (SKY2[1] - SKY1[1]) * t)
        b = int(SKY1[2] + (SKY2[2] - SKY1[2]) * t)
        cv.rect(ix, iy + yy, iw, 1, (r, g, b))
    cv.circle(ix + 880, iy + 44, 22, (240, 230, 190))
    heights = [120, 80, 150, 100, 170, 90, 130, 110, 160, 85, 140, 105, 175, 95, 125]
    bx = ix
    bw = iw // len(heights)
    for i, hh in enumerate(heights):
        cv.rect(bx, iy + ih - hh, bw - 4, hh, INK)
        for wy in range(iy + ih - hh + 12, iy + ih - 8, 22):
            for wx in range(bx + 6, bx + bw - 10, 14):
                if (wx + wy) % 3 == 0:
                    cv.rect(wx, wy, 5, 7, GOLD)
        bx += bw
    drone(cv, ix + 120, iy + 40, 3, LIGHT)
    drone(cv, ix + 330, iy + 70, 3, LIGHT)
    drone(cv, ix + 560, iy + 34, 3, LIGHT)
    drone(cv, ix + 720, iy + 78, 3, LIGHT)
    burst(cv, ix + 230, iy + 130, 16, (240, 120, 20), (240, 180, 40))
    burst(cv, ix + 640, iy + 110, 20, (240, 120, 20), (240, 180, 40))
    burst(cv, ix + 850, iy + 150, 13, (240, 120, 20), (240, 180, 40))
    cv.border(ix, iy, iw, ih, INK, 2)
    cv.text_center(512, 600, "SKYLINE UNDER DRONE ATTACK: KYIV WAS HIT; HUNDREDS OF DRONES", 2, GREY)
    cv.text_center(512, 618, "WERE AIMED AT MOSCOW, RUSSIA SAID.", 2, GREY)
    # Grid stories
    stories = [
        ("TAIWAN", "TAIWAN VOTES AS CHINA SENDS WARPLANES",
         "MAYORS AND COUNTY CHIEFS CHOSEN AS CHINA SENT 33 WARPLANES AROUND THE ISLAND."),
        ("AUSTRALIA", "LABOR ROUTED IN VICTORIA AFTER 12 YEARS",
         "LIBERAL-NATIONAL COALITION WON A MAJORITY. JESS WILSON, 36, TO BE PREMIER."),
        ("AFGHANISTAN", "SCHOOL BLAST KILLS 7 IN KUNAR",
         "BLAST AT A DEPOT BESIDE A SCHOOL KILLED 7 AND INJURED 97, OFFICIALS SAID."),
        ("MYANMAR", "30 KILLED IN MYANMAR AIRSTRIKES",
         "WITNESSES SAID A WEDDING VENUE AND A RAKHINE MARKET WERE HIT ON SATURDAY."),
        ("UNITED STATES", "STORM LEAVES 400,000 WITHOUT POWER",
         "MORE THAN 400,000 WITHOUT POWER AFTER A SEVERE THANKSGIVING STORM."),
        ("ALSO TODAY", "AMAZON STRIKES IN OVER 20 COUNTRIES",
         "WORKERS STAGED STRIKES IN OVER 20 COUNTRIES DEMANDING BETTER PAY."),
    ]
    gx, gy = 24, 640
    cw, chh, gap = 312, 158, 20
    for i, (kick, head, body) in enumerate(stories):
        x = gx + (i % 3) * (cw + gap)
        y = gy + (i // 3) * (chh + 12)
        cv.rect(x, y, cw, 5, RED)
        cv.border(x, y, cw, chh, INK, 1)
        cv.draw_text(x + 10, y + 12, kick, 2, RED)
        cv.block(x + 10, y + 34, head, 2, INK, cw - 20, 18)
        cv.hline(x + 10, y + 72, cw - 20, GREY, 1)
        cv.block(x + 10, y + 80, body, 2, INK, cw - 20, 17)
    # Footer
    cv.rect(24, 986, 976, 2, INK)
    cv.text_center(512, 994, "ALL EVENTS OF 28 NOVEMBER 2026  -  SOURCES: REUTERS, AP, AL JAZEERA, ABC, THE HINDU", 2, INK)
    return cv


def png_bytes(cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw.extend(cv.px[y * cv.w * 3:(y + 1) * cv.w * 3])
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b""))


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(outdir, exist_ok=True)
    except OSError:
        outdir = "out"
        os.makedirs(outdir, exist_ok=True)
    data = png_bytes(draw_page())
    with open(os.path.join(outdir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
