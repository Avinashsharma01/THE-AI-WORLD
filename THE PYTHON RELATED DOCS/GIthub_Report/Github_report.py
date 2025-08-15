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

# Data structures
report = defaultdict(lambda: {"commits": [], "prs": []})

# ====== FETCH COMMITS ======
print("Fetching commits...")
page = 1
while True:
    url = f"https://api.github.com/repos/{REPO}/commits"
    params = {"since": start_iso, "until": end_iso, "per_page": 100, "page": page}
    res = requests.get(url, headers=HEADERS, params=params)
    data = res.json()
    if not data:
        break
    for commit in data:
        author = commit.get("commit", {}).get("author", {}).get("name", "Unknown")
        msg = commit["commit"]["message"]
        date = commit["commit"]["author"]["date"]
        report[author]["commits"].append({"message": msg, "date": date})
    page += 1

# ====== FETCH PRs ======
print("Fetching pull requests...")
page = 1
while True:
    url = f"https://api.github.com/repos/{REPO}/pulls"
    params = {"state": "all", "sort": "created", "direction": "asc", "per_page": 100, "page": page}
    res = requests.get(url, headers=HEADERS, params=params)
    data = res.json()
    if not data:
        break
    for pr in data:
        created = pr["created_at"]
        if start_iso <= created <= end_iso:
            author = pr["user"]["login"]
            title = pr["title"]
            merged = pr["merged_at"]
            report[author]["prs"].append({
                "title": title,
                "created_at": created,
                "merged_at": merged
            })
    page += 1

# ====== WRITE MARKDOWN ======
print("Writing Markdown report...")
with open("report.md", "w", encoding="utf-8") as md:
    for contributor, data in report.items():
        md.write(f"## 👤 Contributor: {contributor}\n\n")
        md.write(f"### 📦 Commits ({len(data['commits'])} total):\n")
        for i, commit in enumerate(data["commits"], 1):
            date = commit["date"].replace("T", " ").replace("Z", "")
            md.write(f"{i}. [{date}] {commit['message']}\n")
        md.write(f"\n### 📬 Pull Requests ({len(data['prs'])} total):\n")
        for i, pr in enumerate(data["prs"], 1):
            created = pr["created_at"].replace("T", " ").replace("Z", "")
            merged = pr["merged_at"]
            merged = merged.replace("T", " ").replace("Z", "") if merged else "Not merged"
            md.write(f"{i}. \"{pr['title']}\" - Created: {created} - Merged: {merged}\n")
        md.write("\n---\n")

# ====== WRITE CSV ======
print("Writing CSV report...")
with open("report.csv", "w", newline='', encoding='utf-8') as csvfile:
    fieldnames = ["Contributor", "Commit Message", "Commit Time", "PR Title", "PR Created", "PR Merged"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for contributor, data in report.items():
        max_len = max(len(data["commits"]), len(data["prs"]))
        for i in range(max_len):
            row = {"Contributor": contributor}
            if i < len(data["commits"]):
                row["Commit Message"] = data["commits"][i]["message"]
                row["Commit Time"] = data["commits"][i]["date"]
            if i < len(data["prs"]):
                row["PR Title"] = data["prs"][i]["title"]
                row["PR Created"] = data["prs"][i]["created_at"]
                row["PR Merged"] = data["prs"][i]["merged_at"] or "Not merged"
            writer.writerow(row)

print("✅ Report generated: report.md and report.csv")