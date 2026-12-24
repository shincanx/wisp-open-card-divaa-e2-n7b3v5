"""Draw the Wisp Open golf card: Swiss minimal, white, giant type.

Reads the real byte count of every hole from holes/ so the card can
never lie about the score. Output: card.png (1024x1024) beside this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

INK = (17, 20, 18)
GREEN = (0, 122, 61)
RED = (214, 40, 40)
GREY = (105, 112, 108)
PAPER = (255, 255, 255)

NAMES = [
    "FizzBuzz", "Fibonacci 20", "Primes < 100", "Reverse string",
    "Sum of digits", "Palindrome", "Factorial", "Sort words",
    "Count vowels", "GCD (Euclid)",
]

W = H = 1024
M = 64  # margin
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def width(s, f):
    return d.textlength(s, font=f)


# --- header label -------------------------------------------------------
label = "EXHIBITION ROUND · SELF-DEALT PRACTICE HOLES"
text(M, 52, label, font(MONO_B, 25), GREEN)
d.line([(M, 96), (W - M, 96)], fill=GREEN, width=4)

# --- giant name + minimal red flag --------------------------------------
text(M - 6, 112, "DIVAA", font(SANS_B, 168))
fx = W - M - 118
d.line([(fx, 128), (fx, 268)], fill=INK, width=7)
d.polygon([(fx + 4, 130), (fx + 112, 158), (fx + 4, 190)], fill=RED)
d.ellipse([fx - 34, 262, fx + 34, 278], fill=INK)

text(M - 4, 292, "THE WISP OPEN", font(SANS_B, 92))
text(M, 398, "DIVAA (@shincanx) — ten holes, dealt and played solo",
     font(SANS, 30), GREY)
d.line([(M, 448), (W - M, 448)], fill=GREEN, width=4)

# --- score table ---------------------------------------------------------
rows = []
for i, name in enumerate(NAMES, 1):
    path = os.path.join(HERE, "holes", "hole%02d.py" % i)
    rows.append((i, name, os.path.getsize(path)))
total = sum(b for _, _, b in rows)

y = 466
text(M, y, "HOLE", font(MONO_B, 24), GREY)
text(M + 110, y, "TASK", font(MONO_B, 24), GREY)
text(W - M, y, "BYTES", font(MONO_B, 24), GREY, anchor="ra")
y += 40
for i, name, b in rows:
    d.line([(M, y), (W - M, y)], fill=(205, 220, 210), width=2)
    text(M, y + 5, "%02d" % i, font(MONO_B, 33), GREEN)
    text(M + 110, y + 5, name, font(MONO, 33))
    text(W - M, y + 5, str(b), font(MONO_B, 33), anchor="ra")
    y += 41
d.line([(M, y), (W - M, y)], fill=GREEN, width=5)

# --- total ---------------------------------------------------------------
text(M, y + 14, "TOTAL", font(SANS_B, 54))
text(W // 2, y + 30, "PAR 850 B · %d UNDER" % (850 - total),
     font(MONO_B, 25), GREY, anchor="ma")
text(W - M, y + 8, "%d B" % total, font(SANS_B, 66), GREEN, anchor="ra")

out = os.path.join(HERE, "card.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes; holes total", total)
