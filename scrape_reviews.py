from google_play_scraper import reviews, Sort
import pandas as pd

# Play Store package names (verify each on its Play Store URL, the ?id= value)
APPS = {
    "Microsoft Teams": "com.microsoft.teams",
    "Zoom": "us.zoom.videomeetings",
    "Slack": "com.Slack",
}

REVIEWS_PER_APP = 3000  # the scraper returns in batches, so this may run a few minutes

frames = []
for name, app_id in APPS.items():
    result, _ = reviews(
        app_id,
        lang="en",
        country="us",
        sort=Sort.NEWEST,
        count=REVIEWS_PER_APP,
    )
    df = pd.DataFrame(result)
    df["app"] = name
    frames.append(df)
    print(f"{name}: {len(df)} reviews")

all_reviews = pd.concat(frames, ignore_index=True)

# Keep the columns that matter for analysis
cols = ["app", "userName", "score", "thumbsUpCount", "at",
        "content", "reviewCreatedVersion", "repliedAt", "replyContent"]
all_reviews = all_reviews[cols]
all_reviews.to_csv("play_store_reviews.csv", index=False)

print(f"Saved {len(all_reviews)} reviews to play_store_reviews.csv")

import pandas as pd
df = pd.read_csv("C:/Users/STRIX/Desktop/play_store_reviews.csv")
print(df.groupby("app")["score"].agg(["count", "mean"]))
print(df["at"].min(), df["at"].max())
