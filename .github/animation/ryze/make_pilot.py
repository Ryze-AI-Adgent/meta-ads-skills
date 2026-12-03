from pathlib import Path
import re
import sys
import os

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import render

page = here / "meta-motion.html"
render.FRAMES = [(i / 6, 170) for i in range(41)] + [(6.85, 1800)]
browser = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
temp = here / "tmp"
temp.mkdir(exist_ok=True)
with render.browser(browser, temp) as chrome:
    frames = render.capture(page, chrome)
render.save_gif(frames, here / "meta-ads-drag-and-click.gif")
