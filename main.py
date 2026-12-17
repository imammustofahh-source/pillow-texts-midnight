import os

ENTRY = (
    "12:00 text from your pillow: 'Nia, 19 flips tonight. I'm keeping "
    "the cold side, and your 6 a.m. alarm is mine now'."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
