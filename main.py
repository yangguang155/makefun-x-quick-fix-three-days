import os

ENTRY = 'Day 3 update: quick fix complete! The one-line patch became a full rewrite, two new services, and a migration, but great news — the original bug has retired.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
