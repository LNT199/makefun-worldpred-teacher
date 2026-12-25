"""Print the prediction and save it to /output/entry.txt when possible."""

prediction = "In 2030, my son's teacher will send my apology note home marked 'Nice try. See me.' — in handwriting she no longer teaches anyone to read."
print(prediction)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(prediction)
except OSError:
    pass
