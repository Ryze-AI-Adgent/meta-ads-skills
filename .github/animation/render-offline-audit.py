"""Render the synthetic CSV audit walkthrough with Pillow."""
import csv
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests/meta-ads-audit/input"
OUTPUT = ROOT / "assets/features/offline-audit.gif"
FILES = ("adsets-28d.csv", "ads-weekly-8w.csv")
PURCHASE = "actions:offsite_conversion.fb_pixel_purchase"
MAIN_WINDOW = "7-day click or 1-day view"
SECOND_WINDOW = "1-day click"

INK = "#14322c"
MUTED = "#49645d"
TEAL = "#086b56"
WHITE = "#ffffff"
WASH = "#edf6f1"
LINE = "#cbdfd4"

with (FIXTURE / FILES[0]).open(encoding="utf-8", newline="") as source:
    ad_sets = list(csv.DictReader(source))
with (FIXTURE / FILES[1]).open(encoding="utf-8", newline="") as source:
    weekly_ad_sets = {row["Ad set name"] for row in csv.DictReader(source)}
purchase_rows = [row for row in ad_sets if row["Result indicator"] == PURCHASE]


def totals(window):
    rows = [row for row in purchase_rows if row["Attribution setting"] == window]
    spend = sum(float(row["Amount spent (EUR)"] or 0) for row in rows)
    purchases = sum(int(row["Results"] or 0) for row in rows)
    return spend, purchases


main_spend, main_purchases = totals(MAIN_WINDOW)
second_spend, second_purchases = totals(SECOND_WINDOW)


@lru_cache
def font(size):
    for name in ("DejaVuSans.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    raise OSError("Install DejaVu Sans or Arial to render the audit preview.")


def frame(attached=0, motion=None, stage="ready"):
    canvas = Image.new("RGB", (880, 480), WASH)
    draw = ImageDraw.Draw(canvas)

    def label(x, y, value, size=17, color=INK):
        draw.text((x, y), value, font=font(size), fill=color)

    def card(bounds, fill=WHITE, outline=LINE):
        draw.rounded_rectangle(bounds, radius=14, fill=fill, outline=outline, width=2)

    def file_card(x, y, index):
        card((x, y, x + 215, y + 51), fill="#f3faf6")
        label(x + 14, y + 15, "CSV", 15, TEAL)
        label(x + 54, y + 14, FILES[index], 17)

    label(32, 24, "Offline Meta Ads audit", 34)
    card((680, 27, 848, 64), fill="#dcf1e4")
    label(703, 35, "Synthetic data", 18, TEAL)
    label(34, 72, "From Ads Manager exports to purchase CPA", 18, MUTED)

    card((32, 117, 280, 441))
    card((302, 117, 848, 441))
    label(50, 135, "Input files", 22)
    label(322, 135, "CSV audit", 22)

    for index, name in enumerate(FILES):
        y = 178 + 65 * index
        if index < attached:
            label(50, y + 10, name, 16, MUTED)
            label(50, y + 31, "Read by the audit", 14, TEAL)
        elif motion is None or motion[0] != index:
            file_card(48, y, index)
    if attached == 2:
        label(50, 337, "Weekly coverage", 16, MUTED)
        label(50, 360, f"{len(weekly_ad_sets)} of {len(ad_sets)} ad sets", 21)

    if stage == "result":
        label(322, 172, MAIN_WINDOW, 20, TEAL)
        label(320, 198, f"\u20ac{main_spend / main_purchases:.2f}", 51)
        label(521, 227, "per purchase", 22, MUTED)
        label(324, 264, f"\u20ac{main_spend:,.0f} spend / {main_purchases} purchases", 21)
        label(324, 300, "Provisional until performance goals are confirmed", 17, MUTED)
        draw.line((323, 335, 826, 335), fill=LINE, width=2)
        label(324, 353, SECOND_WINDOW, 18)
        label(324, 383, f"\u20ac{second_spend:,.0f} / {second_purchases} purchases", 18)
        label(532, 383, "Separate attribution window", 17, MUTED)
    else:
        card((320, 171, 829, 305), fill="#f7fcf9")
        label(338, 182, "Files for this audit", 16, MUTED)
        for index in range(attached):
            file_card(335 + 235 * index, 228, index)
        label(324, 326, "Report purchase CPA by attribution setting.", 18)
        card((322, 367, 478, 415), fill=TEAL if attached == 2 else "#69867b")
        label(338, 378, "Running audit" if stage == "running" else "Run audit", 18, WHITE)
        if stage == "running":
            draw.ellipse((461, 384, 469, 392), fill="#aae3c2")

    if motion is not None:
        index, fraction = motion
        x = round(48 + (335 + 235 * index - 48) * fraction)
        start_y = 178 + 65 * index
        y = round(start_y + (228 - start_y) * fraction)
        file_card(x, y, index)

    return canvas.quantize(colors=64)


frames = [frame()]
durations = [950]
for index in range(len(FILES)):
    for step in range(1, 8):
        frames.append(frame(attached=index, motion=(index, step / 8)))
        durations.append(70)
    frames.append(frame(attached=index + 1))
    durations.append(400)
frames.extend((frame(attached=2, stage="running"), frame(attached=2, stage="result")))
durations.extend((850, 4200))
frames[0].save(OUTPUT, save_all=True, append_images=frames[1:], duration=durations, loop=0, disposal=1, optimize=True)
