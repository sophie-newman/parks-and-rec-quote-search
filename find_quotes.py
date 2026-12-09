import os
import csv
import re

# Directory with your CSV files
script_dir = "./scripts/"
output_file = "space_references.csv"

# Space-related keywords
space_words = [
    "space", "planet", "moon", "mars", "satellite", "alien", "rocket",
    "astronaut", "galaxy", "universe", "asteroid", "orbit", "comet",
    "meteor", "cosmos", "launch", "spaceship", "extraterrestrial", "black hole", "stars", "star", "gravity"
]
space_pattern = re.compile(r"\b(" + "|".join(re.escape(word) for word in space_words) + r")\b", re.IGNORECASE)

# Gather all csv files like s1e01.csv
csv_files = [f for f in os.listdir(script_dir) if re.match(r"s\d+e\d+\.csv", f)]

# Prepare output
with open(output_file, "w", newline="", encoding="utf-8") as out_csv:
    writer = csv.writer(out_csv)
    writer.writerow(["Series", "Episode", "Character", "Line"])

    for filename in sorted(csv_files):
        match = re.match(r"s(\d+)e(\d+)\.csv", filename)
        if not match:
            continue
        series, episode = match.groups()

        with open(os.path.join(script_dir, filename), "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                line = row.get("Line", "")
                character = row.get("Character", "Unknown")
                if space_pattern.search(line):
                    writer.writerow([series, episode, character.strip(), line.strip()])
