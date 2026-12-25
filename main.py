import os

LINE = "Toast a soft plain bun, sear a thin salt-and-pepper beef patty, melt American cheese on top, add pickle, diced onion, ketchup and mustard, wrap 1 minute."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
