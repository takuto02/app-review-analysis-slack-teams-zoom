# App Review Analysis: Slack, Microsoft Teams, and Zoom

Analysis of 9,000 recent Google Play reviews for three collaboration apps. The goal was to find each app's main complaint, then design an A/B test for one fix.

## Key findings

Each app's top complaint is different. Shares are of low-rated (1 to 3 star) reviews:

| Theme | Microsoft Teams | Slack | Zoom |
|---|---|---|---|
| Notifications | 5.0% | **13.0%** | 0.8% |
| Login/account | **13.8%** | 8.7% | 4.6% |
| Audio/video | 6.1% | 2.5% | **11.1%** |
| Performance | **11.7%** | 11.5% | 9.2% |

- **Slack:** Notifications are the top complaint, with missed alerts and settings that don't work as expected.
- **Teams:** Login problems are the top complaint, including sign-in loops and account errors.
- **Zoom:** Audio and video problems are the top complaint, including muted microphones and cameras that won't start.

## A/B test design (Slack notifications)

The test asks whether a daily notification summary increases the share of messages answered within one hour.

- **Primary metric:** Share of messages answered within one hour
- **Guardrail:** Share of users who turn notifications off
- **Sample size:** About 6,510 users per group (20% baseline, 2-point lift, alpha 0.05, power 0.80)
- **Decision rule:** Ship only if the primary metric improves with a 95% confidence interval that excludes zero, and the guardrail doesn't significantly worsen

The A/B test is designed and simulated, not run on real users. The simulation confirms the analysis pipeline works. It doesn't show that the summary helps Slack users.

## Repository contents

- `scrape_reviews.py`: Collects the newest 3,000 English (US) reviews per app with `google-play-scraper`
- `themes.py`: Tags low-rated reviews by theme and prints the share table
- `ab_test_notifications.py`: Calculates the sample size, simulates the test, and applies the decision rule
- `results/theme_shares.md`: The findings table

## Setup

```
pip install -r requirements.txt
python scrape_reviews.py
python themes.py
python ab_test_notifications.py
```

The scraper saves `play_store_reviews.csv` in the working directory. The raw reviews aren't included in this repo, so run the scraper to regenerate them.

## Method

1. Scrape the newest reviews for each app.
2. Keep only 1 to 3 star reviews, since complaints appear there.
3. Tag reviews by theme with whole-word keyword patterns.
4. Spot-check about 20 matches per theme by reading them. Most were correct, but keyword matching is approximate.

## Limitations

- Reviews are self-selected and skew toward extreme experiences.
- The data covers only the Google Play store, not iOS or desktop users.
- Keyword patterns are approximate and were checked by hand on samples only.
- The A/B test is simulated. It hasn't been run on real Slack users.
