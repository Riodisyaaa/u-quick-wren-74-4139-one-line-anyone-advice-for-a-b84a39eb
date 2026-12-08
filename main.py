import os

# One sentence of advice for someone starting over: a fresh start is
# proven by one small thing finished today, not by a grand gesture.
TEXT = "Finish one small thing before bed tonight, and let that finished thing be the proof you've already begun again."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
