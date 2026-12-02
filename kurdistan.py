
#!/usr/bin/env python3
import time
from pathlib import Path
from PIL import Image

filename = Path(__file__).with_name(
    "file_0000000097cc81f9a31c70b2ac4b8bca.webp"
)

img = Image.open(filename).convert("L")

img = img.crop((0, 0, img.width, 1320))
img.paste(255, (0, 1140, 1050, 1320))

width = 72
height = round(img.height * width / img.width / 2)

img = img.resize((width, height), Image.Resampling.LANCZOS)

pixels = img.load()

print("\033[2J\033[H", end="", flush=True)

for y in range(height):
    line = ""

    for x in range(width):
        line += "█" if pixels[x, y] < 128 else " "

    print("\033[97m" + line.rstrip() + "\033[0m", flush=True)
    time.sleep(0.018)

print("\n              KURDISTAN")
