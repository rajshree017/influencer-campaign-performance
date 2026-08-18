# Influencer Campaign Performance Analysis

Analysis of influencer marketing campaigns across Instagram, YouTube, and
TikTok to measure engagement, reach, conversions, and cost-efficiency.

**Tools:** Python, SQL, Pandas, Matplotlib/Seaborn

## What this project does
- Joins three datasets — influencers (roster + follower tier), campaigns
  (budget + goal), and posts (per-post performance) — into a single
  performance table.
- Computes engagement rate, CTR, conversion rate, cost-per-engagement, and
  cost-per-conversion for every sponsored post.
- Rolls up performance to the campaign level and ranks influencers by
  engagement rate and conversions delivered.
- Compares performance by influencer tier (Nano/Micro/Macro/Mega) and by
  platform.

## Project structure
```
influencer-campaign-performance/
├── data/
│   ├── generate_data.py
│   ├── influencers.csv
│   ├── campaigns.csv
│   ├── posts.csv
│   ├── post_performance.csv
│   ├── campaign_summary.csv
│   └── top_influencers.csv
├── notebooks/
│   └── analyze_campaigns.py
├── sql/
│   └── queries.sql
├── visuals/
│   ├── conversions_by_campaign.png
│   ├── engagement_by_tier.png
│   └── reach_by_platform.png
└── requirements.txt
```

## How to run
```bash
pip install -r requirements.txt
python data/generate_data.py
cd notebooks
python analyze_campaigns.py
```

## Key results
- Micro and Nano influencers consistently post higher engagement rates than
  Macro/Mega influencers, despite smaller reach — a classic influencer
  marketing trade-off.
- "Summer Glow Launch" and "Festive Sale Push" delivered the lowest
  cost-per-conversion among all campaigns.
- TikTok posts show the strongest engagement-to-reach ratio.

## Sample visuals
![Conversions by Campaign](visuals/conversions_by_campaign.png)
![Engagement by Tier](visuals/engagement_by_tier.png)
![Reach by Platform](visuals/reach_by_platform.png)
