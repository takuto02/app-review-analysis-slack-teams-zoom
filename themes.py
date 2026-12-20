import pandas as pd

df = pd.read_csv("C:/Users/STRIX/Desktop/play_store_reviews.csv")
df["content"] = df["content"].fillna("").str.lower()

# Complaints show up in low-rated reviews, so keep only 1-3 star reviews.
# This removes most generic 5-star praise that mentions "feature" or "video".
df = df[df["score"] <= 3]

# Whole-word patterns. The lag pattern skips "no lag".
themes = {
    "notifications": r"\bnotif\w*|\balerts?\b|\bping\b|\bnotify\b",
    "audio/video": r"\baudio\b|\bvideo\b|\bsound\b|\bmic(?:rophone)?s?\b|\bcamera\b|\becho\b",
    "crashes/performance": r"\bcrash\w*|\bfreez\w*|\bslow\b|(?<!no )\blag\w*|\bbugs?\b|\bglitch\w*",
    "login/account": r"\blog(?:in|ging)?\s?in\b|\bsign(?:ing)?\s?in\b|\bpassword\b|\baccount\b",
}

# 1) Share of low-rated reviews per app that mention each theme
rows = []
for app, group in df.groupby("app"):
    for theme, pattern in themes.items():
        count = group["content"].str.contains(pattern, regex=True).sum()
        rows.append({"app": app, "theme": theme,
                     "reviews": len(group),
                     "share": round(count / len(group) * 100, 1)})

result = pd.DataFrame(rows)
print(result.pivot(index="theme", columns="app", values="share"))
print(result.drop_duplicates("app")[["app", "reviews"]].to_string(index=False))

# 2) Sample check: 20 matching reviews per theme for Teams and Slack
for app in ["Zoom"]:
    group = df[df["app"] == app]
    for theme, pattern in themes.items():
        matches = group[group["content"].str.contains(pattern, regex=True)]
        print(f"\n===== {app} | {theme} | {len(matches)} matches =====")
        for text in matches["content"].head(20):
            print("-", text[:150])