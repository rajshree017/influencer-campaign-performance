-- =====================================================================
-- Influencer Campaign Performance Analysis - SQL Queries
-- Tables: posts, influencers, campaigns
-- =====================================================================

-- 1. Campaign-level performance rollup (join + aggregation)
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
ORDER BY total_conversions DESC;

-- 2. Top 10 influencers by engagement rate
SELECT
    i.name, i.platform, i.tier, i.niche,
    COUNT(*) AS num_posts,
    ROUND(AVG((p.likes + p.comments + p.shares) * 1.0 / p.reach), 4) AS avg_engagement_rate,
    SUM(p.conversions) AS total_conversions
FROM posts p
JOIN influencers i ON p.influencer_id = i.influencer_id
GROUP BY i.influencer_id
ORDER BY avg_engagement_rate DESC
LIMIT 10;

-- 3. Subquery: campaigns performing above the average cost-per-conversion
SELECT campaign_name, cost_per_conversion FROM (
    SELECT
        c.campaign_name,
        SUM(p.cost) / NULLIF(SUM(p.conversions), 0) AS cost_per_conversion
    FROM posts p
    JOIN campaigns c ON p.campaign_id = c.campaign_id
    GROUP BY c.campaign_name
)
WHERE cost_per_conversion < (
    SELECT AVG(cpc) FROM (
        SELECT SUM(p.cost) / NULLIF(SUM(p.conversions), 0) AS cpc
        FROM posts p
        JOIN campaigns c ON p.campaign_id = c.campaign_id
        GROUP BY c.campaign_name
    )
)
ORDER BY cost_per_conversion;

-- 4. Engagement rate by influencer tier
SELECT
    i.tier,
    ROUND(AVG((p.likes + p.comments + p.shares) * 1.0 / p.reach), 4) AS avg_engagement_rate,
    COUNT(*) AS num_posts
FROM posts p
JOIN influencers i ON p.influencer_id = i.influencer_id
GROUP BY i.tier
ORDER BY avg_engagement_rate DESC;

-- 5. Reach and conversions by platform
SELECT
    i.platform,
    SUM(p.reach) AS total_reach,
    SUM(p.conversions) AS total_conversions
FROM posts p
JOIN influencers i ON p.influencer_id = i.influencer_id
GROUP BY i.platform
ORDER BY total_reach DESC;
