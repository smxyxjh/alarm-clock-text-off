import os

# Joke: the alarm treats the bed like a landlord and sleep debt like overdue rent,
# avoiding the usual snooze-button gag.
ENTRY = "It's 5 a.m. Your bed has been charging rent since midnight, and you're already three dreams behind."

assert 1 <= len(ENTRY) <= 140, f"Entry must be 1-140 characters, got {len(ENTRY)}"
assert ENTRY.endswith("."), "Entry must end with a period"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"Characters: {len(ENTRY)}")
