import os

LINE = "★☆☆☆☆ Emptied me at 2 a.m. for a 'limited-edition' desk lamp, renewed a gym app he hasn't opened since spring, then blamed me for having no emergency fund."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
