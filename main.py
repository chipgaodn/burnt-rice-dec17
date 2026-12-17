import os

ENTRY = """1. Off the heat, lid ajar 2 minutes. Never stir — it drags char through every grain.
2. Spoon the pale top into a wide bowl, stopping a finger above the scorch; leave that buffer behind.
3. Spread thin, fork-fluff, rest a bread slice on top 5 minutes to drink the smoke; serve.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
