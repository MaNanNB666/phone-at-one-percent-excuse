LINE = 'I am at 1% because your flashlight, maps, and 47 open tabs held a rave while you slept; plug me in or say goodbye.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
