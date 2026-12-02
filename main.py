import os

TEXT = "Would not recommend: I folded one fitted sheet correctly and now the government owes me a parade."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
