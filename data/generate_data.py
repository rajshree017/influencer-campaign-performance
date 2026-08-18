"""
Generates synthetic influencer marketing campaign data:
- influencers.csv : influencer roster with follower tier/platform
- campaigns.csv    : campaign metadata
- posts.csv        : individual sponsored posts with performance metrics
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(21)

platforms = ["Instagram", "YouTube", "TikTok"]
tiers = ["Nano (1K-10K)", "Micro (10K-100K)", "Macro (100K-1M)", "Mega (1M+)"]
niches = ["Beauty", "Fitness", "Tech", "Fashion", "Food", "Travel"]

N_INFLUENCERS = 60
influencers = []
for i in range(1, N_INFLUENCERS + 1):
    tier = np.random.choice(tiers, p=[0.35, 0.35, 0.2, 0.1])
    followers = {
        "Nano (1K-10K)": np.random.randint(1000, 10000),
        "Micro (10K-100K)": np.random.randint(10000, 100000),
        "Macro (100K-1M)": np.random.randint(100000, 1000000),
        "Mega (1M+)": np.random.randint(1000000, 5000000),
    }[tier]
    influencers.append({
        "influencer_id": f"INF{i:03d}",
        "name": f"Creator_{i}",
        "platform": np.random.choice(platforms, p=[0.5, 0.25, 0.25]),
        "niche": np.random.choice(niches),
        "tier": tier,
        "followers": followers,
        "avg_engagement_rate": round(np.random.uniform(0.01, 0.09), 4),
    })
inf_df = pd.DataFrame(influencers)
inf_df.to_csv("/home/claude/influencer-campaign-performance/data/influencers.csv", index=False)

N_CAMPAIGNS = 8
campaign_names = ["Summer Glow Launch", "Festive Sale Push", "New App Launch",
                   "Wellness Week", "Back to College", "Winter Collection",
                   "Monsoon Essentials", "Year-End Blowout"]
budgets = np.random.randint(150000, 1500000, N_CAMPAIGNS)
start = datetime(2025, 1, 1)
campaigns = []
for i in range(N_CAMPAIGNS):
    c_start = start + timedelta(days=int(np.random.randint(0, 300)))
    campaigns.append({
        "campaign_id": f"CMP{i+1:03d}",
        "campaign_name": campaign_names[i],
        "start_date": c_start.strftime("%Y-%m-%d"),
        "end_date": (c_start + timedelta(days=int(np.random.randint(10, 30)))).strftime("%Y-%m-%d"),
        "budget": int(budgets[i]),
        "goal": np.random.choice(["Awareness", "Conversions", "Engagement"]),
    })
camp_df = pd.DataFrame(campaigns)
camp_df.to_csv("/home/claude/influencer-campaign-performance/data/campaigns.csv", index=False)

# Posts: each campaign features a subset of influencers with 1-2 posts each
rows = []
post_id = 1
for _, camp in camp_df.iterrows():
    featured = inf_df.sample(np.random.randint(8, 20))
    for _, inf in featured.iterrows():
        for _ in range(np.random.choice([1, 1, 2])):
            reach = int(inf["followers"] * np.random.uniform(0.15, 0.6))
            impressions = int(reach * np.random.uniform(1.1, 1.8))
            eng_rate = max(0.005, np.random.normal(inf["avg_engagement_rate"], 0.01))
            likes = int(reach * eng_rate * np.random.uniform(0.7, 0.9))
            comments = int(likes * np.random.uniform(0.02, 0.08))
            shares = int(likes * np.random.uniform(0.01, 0.05))
            clicks = int(impressions * np.random.uniform(0.005, 0.03))
            conversions = int(clicks * np.random.uniform(0.02, 0.12))
            cost = round(camp["budget"] / featured.shape[0] * np.random.uniform(0.7, 1.3), 2)

            rows.append({
                "post_id": f"POST{post_id:05d}",
                "campaign_id": camp["campaign_id"],
                "influencer_id": inf["influencer_id"],
                "post_date": (pd.to_datetime(camp["start_date"]) +
                              timedelta(days=int(np.random.randint(0, 10)))).strftime("%Y-%m-%d"),
                "reach": reach,
                "impressions": impressions,
                "likes": likes,
                "comments": comments,
                "shares": shares,
                "clicks": clicks,
                "conversions": conversions,
                "cost": cost,
            })
            post_id += 1

posts_df = pd.DataFrame(rows)
posts_df.to_csv("/home/claude/influencer-campaign-performance/data/posts.csv", index=False)

print(f"influencers: {len(inf_df)}, campaigns: {len(camp_df)}, posts: {len(posts_df)}")
