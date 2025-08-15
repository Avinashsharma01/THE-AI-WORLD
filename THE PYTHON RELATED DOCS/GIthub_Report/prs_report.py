import requests
import csv
from datetime import datetime
from collections import defaultdict

# ====== CONFIG ======
REPO = input("Enter repo name (e.g. 'org/repo'): ")
TOKEN = input("Enter your GitHub Personal Access Token: ")
START_DATE = input("Enter start date (YYYY-MM-DD): ")
END_DATE = input("Enter end date (YYYY-MM-DD): ")

HEADERS = {"Authorization": f"token {TOKEN}"}

# Helper function
def iso(dt):
    return datetime.strptime(dt, "%Y-%m-%d").isoformat() + "Z"

start_iso = iso(START_DATE)
end_iso = iso(END_DATE)

# Data structure
prs_by_author = defaultdict(list)

# ====== FETCH PULL REQUESTS ======
print("Fetching pull requests...")
page = 1
while True:
    url = f"https://api.github.com/repos/{REPO}/pulls"
    params = {"state": "all", "sort": "created", "direction": "asc", "per_page": 100, "page": page}
    res = requests.get(url, headers=HEADERS, params=params)
    data = res.json()
    if not data or "message" in data:
        break
    for pr in data:
        created = pr["created_at"]
        if start_iso <= created <= end_iso:
            author = pr["user"]["login"]
            title = pr["title"]
            merged = pr["merged_at"]
            prs_by_author[author].append({
                "title": title,
                "created_at": created,
                "merged_at": merged
            })
    page += 1

# ====== WRITE MARKDOWN ======
print("Writing prs_report.md...")
with open("prs_report.md", "w", encoding="utf-8") as md:
    for author, prs in prs_by_author.items():
        md.write(f"## 👤 Contributor: {author}\n\n")
        md.write(f"### 📬 Pull Requests ({len(prs)} total):\n")
        for i, pr in enumerate(prs, 1):
            created = pr["created_at"].replace("T", " ").replace("Z", "")
            merged = pr["merged_at"]
            merged = merged.replace("T", " ").replace("Z", "") if merged else "Not merged"
            md.write(f"{i}. \"{pr['title']}\" - Created: {created} - Merged: {merged}\n")
        md.write("\n---\n")

# ====== WRITE CSV ======
print("Writing prs_report.csv...")
with open("prs_report.csv", "w", newline='', encoding='utf-8') as csvfile:
    fieldnames = ["Contributor", "PR Title", "PR Created", "PR Merged"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for author, prs in prs_by_author.items():
        for pr in prs:
            writer.writerow({
                "Contributor": author,
                "PR Title": pr["title"],
                "PR Created": pr["created_at"],
                "PR Merged": pr["merged_at"] or "Not merged"
            })

print("✅ PRs report generated: prs_report.md and prs_report.csv")
