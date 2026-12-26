LINE = "I'm at 1%: you made me flashlight, map, DJ, therapist and 47 open tabs at once—plug me in or start memorizing your own passwords."

assert 1 <= len(LINE) <= 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
