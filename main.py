import os

s = "Sorry, running 10 late — I tried to leave three times and each time unlocked a new side quest: keys, wallet, then my phone."
assert 1 <= len(s) <= 140

try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(s)
except OSError:
    os.makedirs("./output", exist_ok=True)
    open("./output/entry.txt", "w", encoding="utf-8").write(s)
