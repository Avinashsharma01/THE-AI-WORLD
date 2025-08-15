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
commits_by_author = defaultdict(list)

# ====== FETCH COMMITS ======
print("Fetching commits...")
page = 1
while True:
    url = f"https://api.github.com/repos/{REPO}/commits"
    params = {"since": start_iso, "until": end_iso, "per_page": 100, "page": page}
    res = requests.get(url, headers=HEADERS, params=params)
    data = res.json()
    if not data or "message" in data:
        break
    for commit in data:
        author = commit.get("commit", {}).get("author", {}).get("name", "Unknown")
        msg = commit["commit"]["message"]
        date = commit["commit"]["author"]["date"]
        commits_by_author[author].append({"message": msg, "date": date})
    page += 1

# ====== WRITE MARKDOWN ======
print("Writing commits_report.md...")
with open("commits_report.md", "w", encoding="utf-8") as md:
    for author, commits in commits_by_author.items():
        md.write(f"## 👤 Contributor: {author}\n\n")
        md.write(f"### 📦 Commits ({len(commits)} total):\n")
        for i, commit in enumerate(commits, 1):
            date = commit["date"].replace("T", " ").replace("Z", "")
            md.write(f"{i}. [{date}] {commit['message']}\n")
        md.write("\n---\n")

# ====== WRITE CSV ======
print("Writing commits_report.csv...")
with open("commits_report.csv", "w", newline='', encoding='utf-8') as csvfile:
    fieldnames = ["Contributor", "Commit Message", "Commit Time"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for author, commits in commits_by_author.items():
        for commit in commits:
            writer.writerow({
                "Contributor": author,
                "Commit Message": commit["message"],
                "Commit Time": commit["date"]
            })

print("✅ Commits report generated: commits_report.md and commits_report.csv")




