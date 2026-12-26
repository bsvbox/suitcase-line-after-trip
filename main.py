import os
line = "Day seven by the door: your wet swimsuit, three unworn outfits, and a snow globe are fermenting in me, and somehow I am the one who smells guilty."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
