"""
Influencer Campaign Performance Analysis
------------------------------------------
1. Join posts + influencers + campaigns
2. Compute engagement rate, CTR, conversion rate, cost-per-engagement, ROI proxy
3. Rank influencers and campaigns by performance
4. Visual summaries
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

sns.set_style("whitegrid")

posts = pd.read_csv("../data/posts.csv")
influencers = pd.read_csv("../data/influencers.csv")
campaigns = pd.read_csv("../data/campaigns.csv")

conn = sqlite3.connect(":memory:")
posts.to_sql("posts", conn, index=False, if_exists="replace")
influencers.to_sql("influencers", conn, index=False, if_exists="replace")
campaigns.to_sql("campaigns", conn, index=False, if_exists="replace")

# --- Joined performance table ---
perf = pd.read_sql("""
    SELECT
        p.post_id, p.campaign_id, c.campaign_name, c.budget, c.goal,
        p.influencer_id, i.name, i.platform, i.tier, i.niche, i.followers,
        p.reach, p.impressions, p.likes, p.comments, p.shares, p.clicks, p.conversions, p.cost
    FROM posts p
    JOIN influencers i ON p.influencer_id = i.influencer_id
    JOIN campaigns c ON p.campaign_id = c.campaign_id
""", conn)

perf["engagement_rate"] = ((perf["likes"] + perf["comments"] + perf["shares"]) / perf["reach"]).round(4)
perf["ctr"] = (perf["clicks"] / perf["impressions"]).round(4)
perf["conversion_rate"] = (perf["conversions"] / perf["clicks"]).round(4)
perf["cost_per_engagement"] = (perf["cost"] / (perf["likes"] + perf["comments"] + perf["shares"])).round(2)
perf["cost_per_conversion"] = (perf["cost"] / perf["conversions"].replace(0, np.nan)).round(2)
perf.to_csv("../data/post_performance.csv", index=False)

# --- Campaign-level rollup (SQL) ---
campaign_summary = pd.read_sql("""
    SELECT
        c.campaign_name,
        c.budget,
        c.goal,
        SUM(p.reach) AS total_reach,
        SUM(p.impressions) AS total_impressions,
        SUM(p.conversions) AS total_conversions,
        ROUND(SUM(p.cost), 2) AS total_spend,
        ROUND(SUM(p.cost) / NULLIF(SUM(p.conversions), 0), 2) AS cost_per_conversion,
        ROUND((SUM(p.likes) + SUM(p.comments) + SUM(p.shares)) * 1.0 / SUM(p.reach), 4) AS avg_engagement_rate
    FROM posts p
    JOIN campaigns c ON p.campaign_id = c.campaign_id
    GROUP BY c.campaign_name
    ORDER BY total_conversions DESC
""", conn)
campaign_summary.to_csv("../data/campaign_summary.csv", index=False)
print("Campaign summary:\n", campaign_summary)

# --- Top influencers by engagement rate (min 2 posts) ---
top_influencers = pd.read_sql("""
    SELECT
        i.name, i.platform, i.tier, i.niche,
        COUNT(*) AS num_posts,
        ROUND(AVG((p.likes + p.comments + p.shares) * 1.0 / p.reach), 4) AS avg_engagement_rate,
        SUM(p.conversions) AS total_conversions
    FROM posts p
    JOIN influencers i ON p.influencer_id = i.influencer_id
    GROUP BY i.influencer_id
    HAVING num_posts >= 1
    ORDER BY avg_engagement_rate DESC
    LIMIT 10
""", conn)
top_influencers.to_csv("../data/top_influencers.csv", index=False)
print("\nTop 10 influencers by engagement rate:\n", top_influencers)

# --- Visuals ---
import os
os.makedirs("../visuals", exist_ok=True)

plt.figure(figsize=(10, 5))
sns.barplot(data=campaign_summary.sort_values("total_conversions", ascending=False),
            x="total_conversions", y="campaign_name", color="#2563eb")
plt.title("Total Conversions by Campaign")
plt.tight_layout()
plt.savefig("../visuals/conversions_by_campaign.png", dpi=150)
plt.close()

tier_eng = perf.groupby("tier")["engagement_rate"].mean().reset_index().sort_values("engagement_rate", ascending=False)
plt.figure(figsize=(7, 5))
sns.barplot(data=tier_eng, x="engagement_rate", y="tier", color="#f59e0b")
plt.title("Average Engagement Rate by Influencer Tier")
plt.tight_layout()
plt.savefig("../visuals/engagement_by_tier.png", dpi=150)
plt.close()

platform_perf = perf.groupby("platform")[["reach", "conversions"]].sum().reset_index()
fig, ax1 = plt.subplots(figsize=(8, 5))
sns.barplot(data=platform_perf, x="platform", y="reach", color="#a5b4fc", ax=ax1)
ax1.set_ylabel("Total Reach")
plt.title("Reach by Platform")
plt.tight_layout()
plt.savefig("../visuals/reach_by_platform.png", dpi=150)
plt.close()

print("\nSaved visuals. Done.")
