from pathlib import Path
from collections import Counter
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

solutions = []

# Find solutions in rating folders
for folder in ROOT.iterdir():

    if not folder.is_dir():
        continue

    if not folder.name.isdigit() and folder.name != "unrated":
        continue

    rating = int(folder.name) if folder.name.isdigit() else "Unrated"

    for file in folder.glob("*.cpp"):

        match = re.fullmatch(
            r"(\d+)([A-Z][A-Z0-9]*)-(.+)\.cpp",
            file.name
        )

        if not match:
            continue

        contest, index, name = match.groups()

        solutions.append({
            "id": contest + index,
            "name": name.replace("-", " "),
            "rating": rating,
            "url": f"https://codeforces.com/problemset/problem/{contest}/{index}",
            "path": quote(file.relative_to(ROOT).as_posix())
        })

# Sort solutions by difficulty and problem ID
solutions.sort(key=lambda s: (
    s["rating"] if isinstance(s["rating"], int) else float("inf"),
    s["id"]
))

# Calculate statistics
total = len(solutions)
ratings = Counter(s["rating"] for s in solutions)

# Generate progress section
progress = [
    "## 📊 Progress",
    "",
    "| Information | Details |",
    "|---|---|",
    f"| Problems solved | **{total}** |",
    "| Language | C++ |",
    "| Platform | Codeforces |",
    "| Started | December 2026 |",
    "| Main goal | SBC 2027 |",
    "",
    "### Difficulty Distribution",
    "",
    "| Rating | Solved | Distribution |",
    "|---:|---:|---|"
]

for rating, count in ratings.items():
    bar = "█" * max(1, round(count / total * 20))
    progress.append(f"| {rating} | {count} | {bar} |")

# Generate solutions section
table = [
    "## 📂 Solutions",
    "",
    "| Problem | Rating | Solution | Status |",
    "|---|---:|---|---|"
]

for s in solutions:
    table.append(
        f"| [{s['id']} - {s['name']}]({s['url']}) "
        f"| {s['rating']} "
        f"| [C++]({s['path']}) "
        f"| ✅ AC |"
    )

# Replace only the generated README sections
def replace_section(text, heading, content):

    pattern = rf"^## {re.escape(heading)}\n.*?(?=^## |\Z)"

    result, count = re.subn(
        pattern,
        lambda _: "\n".join(content) + "\n\n",
        text,
        flags=re.MULTILINE | re.DOTALL
    )

    if count != 1:
        raise ValueError(f"README section not found: {heading}")

    return result

readme = README.read_text(encoding="utf-8")

readme = replace_section(readme, "📊 Progress", progress)
readme = replace_section(readme, "📂 Solutions", table)

README.write_text(readme, encoding="utf-8")

print(f"README updated successfully! {total} problems solved.")