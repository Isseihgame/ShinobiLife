"""
Trends module — stay current without chasing every wave.

Aggregates from real sources. The agent should know what's trending
so it can filter signal from noise for you.

Sources to scrape/monitor:
- TikTok (looksmaxing, skincare, men's fashion hashtags)
- Reddit (r/malefashionadvice, r/SkincareAddiction, r/fitness)
- YouTube (men's grooming, style channels)
- Instagram (style inspo accounts)
"""

import json
from datetime import datetime, timedelta
from pathlib import Path

TRENDS_CACHE = Path(__file__).parent.parent / "trends_cache.json"

# Curated source lists — the agent monitors these
SOURCES = {
    "tiktok": {
        "hashtags": [
            "looksmaxing", "glowup", "mensgrooming", "skincareformen",
            "mensfashion", "cleanlook", "gymtok", "bulkingseason",
            "skincareroutine", "cologne", "hairstyle", "jawline",
            "mewing", "looksmax", "aesthetics", "selfimprovement",
        ],
        "trusted_creators": [
            # These get updated as the agent learns preferences
        ],
        "note": "TikTok moves fast. Filter for substance over hype.",
    },
    "reddit": {
        "subreddits": [
            "r/malefashionadvice",
            "r/SkincareAddiction",
            "r/Fitness",
            "r/malegrooming",
            "r/fragrance",
            "r/malehairadvice",
        ],
        "note": "Reddit is best for deep dives and product reviews. Sort by top/month.",
    },
    "youtube": {
        "channels": [
            # Style & grooming
            "Tim Dessaint", "Alex Costa", "Robin James",
            # Skincare
            "Doctorly", "Dr. Dray", "James Welsh",
            # Fitness aesthetics
            "Jeff Nippard", "Renaissance Periodization", "Jeremy Ethier",
            # Fragrance
            "Jeremy Fragrance", "Demi Rawling",
        ],
        "note": "YouTube for in-depth tutorials and product comparisons.",
    },
    "instagram": {
        "hashtags": ["mensstreetfashion", "minimalstyle", "cleanfits"],
        "note": "Instagram for visual inspo. Save outfits you like to build a style board.",
    },
}

# Trend categories the agent tracks
TREND_CATEGORIES = [
    "skincare_ingredients",   # What actives are trending (e.g., peptides, bakuchiol)
    "hairstyles",             # Current popular cuts and styles
    "fashion_aesthetics",     # Clean boy, old money, quiet luxury, streetwear, etc.
    "fragrance",              # Trending scents and houses
    "fitness_methods",        # Training trends (hybrid, zone 2, etc.)
    "grooming_products",      # New products getting buzz
    "color_palettes",         # Seasonal color trends
    "controversial",          # Trends to be skeptical of (bonesmashing, etc.)
]


class TrendTracker:
    """Tracks and filters appearance trends from multiple sources."""

    def __init__(self):
        self.cache = self._load_cache()

    def get_current_trends(self, category: str = None) -> list[dict]:
        """Get currently tracked trends, optionally filtered by category."""
        trends = self.cache.get("trends", [])
        if category:
            trends = [t for t in trends if t.get("category") == category]
        return sorted(trends, key=lambda t: t.get("relevance", 0), reverse=True)

    def add_trend(self, trend: dict) -> None:
        """Add a new trend to the tracker."""
        trend.setdefault("added", datetime.now().isoformat())
        trend.setdefault("relevance", 5)  # 1-10
        trend.setdefault("verdict", "evaluating")  # legit / hype / harmful / evaluating
        if "trends" not in self.cache:
            self.cache["trends"] = []
        self.cache["trends"].append(trend)
        self._save_cache()

    def rate_trend(self, trend_name: str, verdict: str, notes: str = "") -> None:
        """Rate a trend: legit, hype, harmful, or evaluating."""
        for trend in self.cache.get("trends", []):
            if trend.get("name") == trend_name:
                trend["verdict"] = verdict
                trend["notes"] = notes
                break
        self._save_cache()

    def get_sources(self, platform: str = None) -> dict:
        """Get recommended sources to follow."""
        if platform:
            return SOURCES.get(platform, {})
        return SOURCES

    def get_skeptical_list(self) -> list[dict]:
        """Trends the agent flags as hype or harmful."""
        return [
            {
                "trend": "bonesmashing",
                "verdict": "harmful",
                "note": "Hitting your face does not reshape bone. It causes bruising and potential fractures.",
            },
            {
                "trend": "sunscreen is bad",
                "verdict": "harmful",
                "note": "UV damage is the #1 cause of premature skin aging. Wear SPF. Period.",
            },
            {
                "trend": "extreme mewing",
                "verdict": "hype",
                "note": "Proper tongue posture is good. Obsessing over jaw gains from mewing is not evidence-based.",
            },
            {
                "trend": "raw eggs for skin",
                "verdict": "hype",
                "note": "Salmonella risk. Just eat them cooked and use actual skincare products.",
            },
            {
                "trend": "ice baths for face gains",
                "verdict": "evaluating",
                "note": "Cold exposure has some inflammation benefits. Face-specific claims are exaggerated.",
            },
        ]

    def _load_cache(self) -> dict:
        if TRENDS_CACHE.exists():
            with open(TRENDS_CACHE) as f:
                return json.load(f)
        return {"trends": [], "last_updated": None}

    def _save_cache(self) -> None:
        self.cache["last_updated"] = datetime.now().isoformat()
        with open(TRENDS_CACHE, "w") as f:
            json.dump(self.cache, f, indent=2)


# Pre-loaded current trends (Spring 2026)
CURRENT_TRENDS = [
    {
        "name": "Quiet Luxury 2.0",
        "category": "fashion_aesthetics",
        "relevance": 9,
        "verdict": "legit",
        "note": "Evolved from 2024. Less logo, more texture and fabric quality. Knits, linen, muted tones.",
    },
    {
        "name": "Peptide skincare",
        "category": "skincare_ingredients",
        "relevance": 8,
        "verdict": "legit",
        "note": "Copper peptides and matrixyl gaining traction. Real collagen-boosting evidence.",
    },
    {
        "name": "Hybrid training",
        "category": "fitness_methods",
        "relevance": 8,
        "verdict": "legit",
        "note": "Strength + cardio in same program. Zone 2 cardio + lifting. Best of both worlds.",
    },
    {
        "name": "Textured crop / messy fringe",
        "category": "hairstyles",
        "relevance": 7,
        "verdict": "legit",
        "note": "Low maintenance, works with most face shapes. Use sea salt spray or clay.",
    },
    {
        "name": "Clean boy aesthetic",
        "category": "fashion_aesthetics",
        "relevance": 7,
        "verdict": "legit",
        "note": "Minimal, well-fitted basics. White tee + good jeans + clean sneakers. Grooming on point.",
    },
    {
        "name": "Retinoid sandwiching",
        "category": "skincare_ingredients",
        "relevance": 7,
        "verdict": "legit",
        "note": "Moisturizer → retinoid → moisturizer. Reduces irritation while keeping efficacy. Good for beginners.",
    },
    {
        "name": "Gorpcore / technical outdoorwear",
        "category": "fashion_aesthetics",
        "relevance": 6,
        "verdict": "evaluating",
        "note": "Arc'teryx, Salomon, trail runners as fashion. Functional but trending toward played out.",
    },
    {
        "name": "Mastic gum for jawline",
        "category": "controversial",
        "relevance": 5,
        "verdict": "evaluating",
        "note": "Some evidence for masseter hypertrophy. Marginal gains at best. Won't reshape bone.",
    },
]
