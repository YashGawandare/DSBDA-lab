import sys

for line in sys.stdin:
    line = line.strip()              # remove newline
    words = line.split(',')          # split by comma

    for word in words:
        word = word.strip()          # clean spaces/newlines
        if word:                     # skip empty values
            print(f"{word}\t1")
